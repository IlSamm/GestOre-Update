"""Local project store (G1-02 / G1-03 / G1-05, schede W01 e N12).

Layout on disk (one folder per project, portable as a .morphix ZIP):
    <root>/<uuid>/project.json          last committed manifest (schema v1)
    <root>/<uuid>/assets/<sha256>       immutable original bytes, content addressed
    <root>/<uuid>/revisions/<n>.json    journal: every committed revision
    <root>/<uuid>/autosave.json         uncommitted draft (written atomically)
Rules: originals are never rewritten; revision increments only on a successful
commit with the expected base revision; writes are temp + fsync + re-read hash
+ os.replace; a failed write leaves the last valid commit untouched.
"""
from __future__ import annotations

import hashlib, io, json, os, re, shutil, tempfile, time, uuid, zipfile
from pathlib import Path

SCHEMA_PATH = Path(__file__).resolve().parents[2] / 'docs/specifiche_esecutive/project.schema.json'
SCHEMA_VERSION = 1
MAX_ASSET = 50_000_000
MAX_ARCHIVE_UNCOMPRESSED = 1_000_000_000
MAX_ARCHIVE_FILES = 5_000
ID_RE = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$')
SHA_RE = re.compile(r'^[a-f0-9]{64}$')
ALLOWED_MIME = {'image/png', 'image/jpeg', 'image/webp', 'image/bmp', 'image/tiff', 'image/avif', 'image/svg+xml',
                'model/stl', 'model/3mf', 'application/octet-stream'}


class ProjectError(ValueError):
    pass


class RevisionConflict(ProjectError):
    pass


# ---------------------------------------------------------------- schema ----
def _schema():
    return json.loads(SCHEMA_PATH.read_text(encoding='utf-8'))


def schema_errors(doc, schema=None):
    """Minimal JSON Schema subset validator for project.schema.json
    (type, const, enum, required, properties, additionalProperties, items,
    minItems, maxItems, minLength, minimum, pattern, $ref). Returns messages."""
    root = schema or _schema(); errors = []
    types = {'object': dict, 'array': list, 'string': str, 'integer': int, 'number': (int, float), 'boolean': bool, 'null': type(None)}

    def ok_type(v, t):
        if t in ('integer', 'number') and isinstance(v, bool):
            return False
        return isinstance(v, types[t])

    def walk(v, s, path):
        if '$ref' in s:
            s = root['$defs'][s['$ref'].split('/')[-1]]
        t = s.get('type')
        if t and not any(ok_type(v, x) for x in (t if isinstance(t, list) else [t])):
            errors.append(f'{path}: tipo {type(v).__name__} non ammesso'); return
        if 'const' in s and v != s['const']: errors.append(f'{path}: valore {v!r} diverso da {s["const"]!r}')
        if 'enum' in s and v not in s['enum']: errors.append(f'{path}: valore fuori elenco')
        if isinstance(v, str):
            if len(v) < s.get('minLength', 0): errors.append(f'{path}: stringa troppo corta')
            if 'pattern' in s and not re.search(s['pattern'], v): errors.append(f'{path}: formato non valido')
        if isinstance(v, (int, float)) and not isinstance(v, bool) and 'minimum' in s and v < s['minimum']:
            errors.append(f'{path}: minore di {s["minimum"]}')
        if isinstance(v, list):
            if len(v) < s.get('minItems', 0) or len(v) > s.get('maxItems', 1 << 30): errors.append(f'{path}: numero elementi non valido')
            for i, x in enumerate(v):
                if 'items' in s: walk(x, s['items'], f'{path}[{i}]')
        if isinstance(v, dict):
            for k in s.get('required', []):
                if k not in v: errors.append(f'{path}.{k}: obbligatorio')
            props = s.get('properties', {})
            for k, x in v.items():
                if k in props: walk(x, props[k], f'{path}.{k}')
                elif s.get('additionalProperties') is False: errors.append(f'{path}.{k}: proprietà non ammessa')
    walk(doc, root, '$')
    return errors


def new_document(name):
    name = _name(name)
    return {'schemaVersion': SCHEMA_VERSION, 'id': str(uuid.uuid4()), 'name': name, 'units': 'mm', 'revision': 0,
            'assets': [], 'materials': [], 'operations': [], 'parts': [], 'joints': [], 'printerProfile': None}


def _name(name):
    if not isinstance(name, str) or not name.strip() or len(name) > 200 or any(ord(c) < 32 for c in name):
        raise ProjectError('Nome progetto non valido (1–200 caratteri, nessun carattere di controllo).')
    return name.strip()


def check_document(doc):
    errs = schema_errors(doc)
    if errs:
        raise ProjectError('Progetto non conforme allo schema: ' + '; '.join(errs[:5]))
    if not ID_RE.match(doc['id']):
        raise ProjectError('ID progetto non è un UUID.')
    ids = [x['id'] for k in ('assets', 'materials', 'operations', 'parts', 'joints') for x in doc[k]]
    if len(ids) != len(set(ids)):
        raise ProjectError('ID duplicati nel progetto.')
    known = set(ids)
    for op in doc['operations']:
        if any(i not in known for i in op['inputIds']):
            raise ProjectError(f'Operazione {op["id"]}: riferimento mancante.')
    for a in doc['assets']:
        if not re.fullmatch(r'assets/[a-f0-9]{64}', a['originalPath']) or a['originalPath'] != 'assets/' + a['sha256']:
            raise ProjectError(f'Asset {a["id"]}: percorso non ammesso.')
    return doc


# ------------------------------------------------------------ atomic IO -----
def atomic_write(path: Path, data: bytes):
    """Write temp file in the same directory, fsync, re-read hash, replace."""
    path.parent.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256(data).hexdigest()
    fd, tmp = tempfile.mkstemp(prefix='.tmp-', dir=path.parent)
    try:
        with os.fdopen(fd, 'wb') as f:
            f.write(data); f.flush(); os.fsync(f.fileno())
        if hashlib.sha256(Path(tmp).read_bytes()).hexdigest() != digest:
            raise ProjectError('Verifica hash dopo scrittura fallita.')
        os.replace(tmp, path)
    except BaseException:
        try: os.unlink(tmp)
        except OSError: pass
        raise
    return digest


def _dumps(doc):
    return json.dumps(doc, ensure_ascii=False, sort_keys=True, indent=1).encode('utf-8')


# ---------------------------------------------------------------- store -----
class ProjectStore:
    def __init__(self, root):
        self.root = Path(root).resolve(); self.root.mkdir(parents=True, exist_ok=True)

    def _dir(self, pid):
        if not isinstance(pid, str) or not ID_RE.match(pid):
            raise ProjectError('ID progetto non valido.')
        d = (self.root / pid).resolve()
        if d.parent != self.root:
            raise ProjectError('Percorso progetto non ammesso.')
        return d

    # -- lifecycle
    def create(self, name):
        doc = new_document(name); d = self._dir(doc['id'])
        (d / 'assets').mkdir(parents=True); (d / 'revisions').mkdir()
        self._commit_files(d, doc)
        return doc

    def list(self):
        out = []
        for d in sorted(self.root.iterdir()):
            if d.is_dir() and ID_RE.match(d.name) and (d / 'project.json').exists():
                try:
                    doc = json.loads((d / 'project.json').read_text(encoding='utf-8'))
                    out.append({'id': doc['id'], 'name': doc['name'], 'revision': doc['revision'],
                                'modified': (d / 'project.json').stat().st_mtime, 'hasDraft': (d / 'autosave.json').exists()})
                except (OSError, ValueError, KeyError):
                    out.append({'id': d.name, 'name': '(danneggiato)', 'revision': None, 'damaged': True})
        return sorted(out, key=lambda x: -(x.get('modified') or 0))

    def open(self, pid):
        """Open last committed revision; if the manifest is damaged, recover the
        newest journal revision that validates. Reports recovery explicitly."""
        d = self._dir(pid)
        if not d.exists():
            raise ProjectError('Progetto inesistente.')
        state = {'recovered': False, 'draft': None}
        try:
            doc = check_document(json.loads((d / 'project.json').read_text(encoding='utf-8')))
        except (OSError, ValueError) as first:
            doc = None
            for rev in sorted(self._revisions(d), reverse=True):
                try:
                    doc = check_document(json.loads((d / 'revisions' / f'{rev}.json').read_text(encoding='utf-8'))); break
                except (OSError, ValueError):
                    continue
            if doc is None:
                raise ProjectError(f'Progetto illeggibile e nessuna revisione valida: {first}')
            state['recovered'] = True; state['recoveredRevision'] = doc['revision']
        draft = d / 'autosave.json'
        if draft.exists():
            try:
                dd = json.loads(draft.read_text(encoding='utf-8'))
                if dd.get('baseRevision') == doc['revision']:
                    state['draft'] = {'savedAt': dd.get('savedAt'), 'baseRevision': dd['baseRevision']}
            except (OSError, ValueError):
                state['draft'] = {'damaged': True}
        return doc, state

    def _revisions(self, d):
        return [int(p.stem) for p in (d / 'revisions').glob('*.json') if p.stem.isdigit()]

    def _commit_files(self, d, doc):
        data = _dumps(doc)
        atomic_write(d / 'revisions' / f'{doc["revision"]}.json', data)
        atomic_write(d / 'project.json', data)

    def commit(self, doc, expected_revision):
        """Commit a full document. Fails with RevisionConflict when stale."""
        if isinstance(expected_revision, bool) or not isinstance(expected_revision, int):
            raise ProjectError('Revisione attesa non valida.')
        d = self._dir(doc.get('id'))
        current, _ = self.open(doc['id'])
        if current['revision'] != expected_revision:
            raise RevisionConflict(f'Revisione obsoleta: attesa {expected_revision}, corrente {current["revision"]}.')
        new = json.loads(json.dumps(doc)); new['revision'] = expected_revision + 1
        new['name'] = _name(new.get('name'))
        check_document(new)
        for a in new['assets']:
            p = d / a['originalPath']
            if not p.exists():
                raise ProjectError(f'Asset mancante: {a["id"]}.')
        self._commit_files(d, new)
        try: (d / 'autosave.json').unlink()
        except FileNotFoundError: pass
        return new

    def autosave(self, doc, base_revision):
        """Store an uncommitted draft; never touches the committed manifest."""
        d = self._dir(doc.get('id'))
        if not (d / 'project.json').exists():
            raise ProjectError('Progetto inesistente.')
        payload = {'baseRevision': base_revision, 'savedAt': time.time(), 'document': doc}
        atomic_write(d / 'autosave.json', json.dumps(payload, ensure_ascii=False).encode('utf-8'))
        return payload['savedAt']

    def read_draft(self, pid):
        d = self._dir(pid)
        return json.loads((d / 'autosave.json').read_text(encoding='utf-8'))['document']

    def discard_draft(self, pid):
        try: (self._dir(pid) / 'autosave.json').unlink()
        except FileNotFoundError: pass

    def rename(self, pid, name, expected_revision):
        doc, _ = self.open(pid); doc['name'] = _name(name)
        return self.commit(doc, expected_revision)

    def duplicate(self, pid, name=None):
        doc, _ = self.open(pid); src = self._dir(pid)
        copy = json.loads(json.dumps(doc)); copy['id'] = str(uuid.uuid4()); copy['revision'] = 0
        copy['name'] = _name(name or f'{doc["name"]} (copia)')
        d = self._dir(copy['id']); (d / 'revisions').mkdir(parents=True)
        shutil.copytree(src / 'assets', d / 'assets')
        self._commit_files(d, copy)
        return copy

    def revert(self, pid, revision, expected_revision):
        """Create a new revision whose content equals an older one (history kept)."""
        d = self._dir(pid)
        old = check_document(json.loads((d / 'revisions' / f'{int(revision)}.json').read_text(encoding='utf-8')))
        return self.commit(old, expected_revision)

    def history(self, pid):
        return sorted(self._revisions(self._dir(pid)))

    # -- assets
    def add_asset(self, pid, data: bytes, mime, width=1, height=1, asset_id=None):
        """Store original bytes immutably (content addressed). Returns asset
        record; the caller adds it to the document and commits."""
        if not isinstance(data, (bytes, bytearray)) or not 0 < len(data) <= MAX_ASSET:
            raise ProjectError('Asset vuoto o oltre 50 MB.')
        if mime not in ALLOWED_MIME:
            raise ProjectError('Tipo di asset non ammesso.')
        digest = hashlib.sha256(data).hexdigest(); p = self._dir(pid) / 'assets' / digest
        if p.exists():
            if hashlib.sha256(p.read_bytes()).hexdigest() != digest:
                raise ProjectError('Asset esistente alterato: eseguire Project Doctor.')
        else:
            atomic_write(p, bytes(data))
            try: os.chmod(p, 0o444)
            except OSError: pass
        return {'id': asset_id or str(uuid.uuid4()), 'sha256': digest, 'mime': mime, 'size': len(data),
                'width': int(width), 'height': int(height), 'originalPath': 'assets/' + digest}

    def asset_bytes(self, pid, sha):
        if not SHA_RE.match(sha or ''):
            raise ProjectError('Hash asset non valido.')
        data = (self._dir(pid) / 'assets' / sha).read_bytes()
        if hashlib.sha256(data).hexdigest() != sha:
            raise ProjectError('Asset alterato su disco.')
        return data

    # -- portable archive
    def export_archive(self, pid):
        doc, _ = self.open(pid); d = self._dir(pid); out = io.BytesIO()
        with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('project.json', _dumps(doc))
            for a in doc['assets']:
                z.writestr(a['originalPath'], self.asset_bytes(pid, a['sha256']))
        return out.getvalue()

    def import_archive(self, data: bytes):
        """Import a .morphix ZIP as a NEW project (new UUID). Validates entry
        names, sizes, hashes and schema before writing anything."""
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
        except zipfile.BadZipFile as e:
            raise ProjectError('Archivio non valido.') from e
        with z:
            infos = z.infolist()
            if len(infos) > MAX_ARCHIVE_FILES or sum(i.file_size for i in infos) > MAX_ARCHIVE_UNCOMPRESSED:
                raise ProjectError('Archivio troppo grande.')
            names = {i.filename for i in infos}
            for n in names:
                if n != 'project.json' and not re.fullmatch(r'assets/[a-f0-9]{64}', n):
                    raise ProjectError(f'Voce non ammessa nell’archivio: {n[:80]}')
            if 'project.json' not in names:
                raise ProjectError('project.json mancante.')
            doc = migrate(json.loads(z.read('project.json').decode('utf-8')))
            blobs = {}
            for a in doc['assets']:
                if a['originalPath'] not in names:
                    raise ProjectError(f'Asset mancante nell’archivio: {a["id"]}')
                raw = z.read(a['originalPath'])
                if hashlib.sha256(raw).hexdigest() != a['sha256'] or len(raw) != a['size']:
                    raise ProjectError(f'Hash asset non corrispondente: {a["id"]}')
                blobs[a['sha256']] = raw
        check_document(doc)
        doc['id'] = str(uuid.uuid4()); doc['revision'] = 0
        d = self._dir(doc['id']); (d / 'revisions').mkdir(parents=True); (d / 'assets').mkdir()
        for sha, raw in blobs.items():
            atomic_write(d / 'assets' / sha, raw)
        self._commit_files(d, doc)
        return doc

    # -- Project Doctor (N12)
    def doctor(self, pid):
        """Read-only integrity report. Never mutates the project."""
        d = self._dir(pid); issues = []
        try:
            raw = json.loads((d / 'project.json').read_text(encoding='utf-8'))
        except (OSError, ValueError) as e:
            issues.append({'severity': 'CRITICAL', 'code': 'MANIFEST_UNREADABLE', 'message': str(e)[:200]}); raw = None
        if raw is not None:
            if raw.get('schemaVersion') != SCHEMA_VERSION:
                issues.append({'severity': 'CRITICAL', 'code': 'UNKNOWN_VERSION', 'message': f'Versione schema {raw.get("schemaVersion")!r}'})
            for e in schema_errors(raw)[:20]:
                issues.append({'severity': 'CRITICAL', 'code': 'SCHEMA', 'message': e})
            for a in raw.get('assets', []) if isinstance(raw.get('assets'), list) else []:
                path = str(a.get('originalPath', ''))
                if not re.fullmatch(r'assets/[a-f0-9]{64}', path):
                    issues.append({'severity': 'CRITICAL', 'code': 'PATH_TRAVERSAL', 'message': f'Percorso non ammesso: {path[:80]}'}); continue
                p = d / path
                if not p.exists():
                    issues.append({'severity': 'CRITICAL', 'code': 'ASSET_MISSING', 'message': a.get('id')})
                elif hashlib.sha256(p.read_bytes()).hexdigest() != a.get('sha256'):
                    issues.append({'severity': 'CRITICAL', 'code': 'ASSET_ALTERED', 'message': a.get('id')})
        revs = self._revisions(d)
        valid = []
        for r in revs:
            try: check_document(json.loads((d / 'revisions' / f'{r}.json').read_text(encoding='utf-8'))); valid.append(r)
            except (OSError, ValueError): issues.append({'severity': 'WARNING', 'code': 'REVISION_DAMAGED', 'message': str(r)})
        return {'ok': not any(i['severity'] == 'CRITICAL' for i in issues), 'issues': issues,
                'revisions': sorted(revs), 'validRevisions': sorted(valid), 'lastValidRevision': max(valid) if valid else None}


# ------------------------------------------------------------- migration ----
def migrate(raw):
    """Return a schema-v1 document from v1 or the legacy V8 browser format
    ({version: 8, project: {...}}). Always works on a copy; unknown versions
    are rejected rather than guessed."""
    if not isinstance(raw, dict):
        raise ProjectError('Documento progetto non valido.')
    raw = json.loads(json.dumps(raw))
    if raw.get('schemaVersion') == SCHEMA_VERSION:
        return raw
    if raw.get('version') == 8 and isinstance(raw.get('project'), dict):
        p = raw['project']; doc = new_document(str(p.get('name') or 'Progetto importato V8')[:200])
        doc['operations'].append({'id': str(uuid.uuid4()), 'type': f'studio.{p.get("mode", "image")}', 'inputIds': [],
                                  'params': {k: v for k, v in p.items() if k not in ('assets', 'name')}, 'version': 1})
        doc['_legacyAssets'] = p.get('assets', [])  # embedded data URLs, extracted by the caller
        return doc
    raise ProjectError(f'Versione progetto non supportata: {raw.get("schemaVersion", raw.get("version"))!r}')
