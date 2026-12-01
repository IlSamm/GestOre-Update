"""MORPHIX local server. Binds 127.0.0.1 only; JSON API, same-origin checks.

Existing endpoints (V8) are unchanged: /api/build, /api/stl, /api/3mf,
/api/studio, /api/export. Added:
  GET  /api/recipes                      procedural catalog (typed params)
  GET  /api/printers                     printer profiles (build volumes)
  POST /api/plate {id, printer}          arrange a job result on the bed -> 3MF
  POST /api/jobs {recipe, params}        start a cancellable generation job
  GET  /api/jobs/<id>                    state, phase timings, result when done
  POST /api/jobs/<id>/cancel             request cancellation
  GET  /api/projects                     list local projects
  POST /api/projects {name}              create
  GET  /api/projects/<id>                open (with recovery/draft state)
  POST /api/projects/<id>/commit         {document, expectedRevision}
  POST /api/projects/<id>/autosave       {document, baseRevision}
  POST /api/projects/<id>/assets         {data: base64, mime, width, height}
  GET  /api/projects/<id>/assets/<sha>   original asset bytes (hash verified)
  GET  /api/projects/<id>/draft          uncommitted autosave draft
  GET  /api/projects/<id>/doctor         Project Doctor report (read only)
  GET  /api/projects/<id>/archive        portable .morphix archive
  POST /api/projects/import              {data: base64 .morphix}
Projects live in $MORPHIX_HOME/projects (default ~/.morphix/projects).
"""
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import argparse, base64, binascii, json, os, re, threading, time, uuid
from collections import OrderedDict
from forma.image_lab import build_image, export_3mf, stl, DesignError
from forma import studio, recipes, print_layout
from forma.project import ProjectStore, ProjectError, RevisionConflict

ROOT = Path(__file__).resolve().parent
CACHE = OrderedDict(); LOCK = threading.Lock(); WORK = threading.BoundedSemaphore(2)
JOBS = OrderedDict(); JOB_LOCK = threading.Lock(); MAX_JOBS = 32
STORE = ProjectStore(Path(os.environ.get('MORPHIX_HOME', Path.home() / '.morphix')) / 'projects')
UUID = r'[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}'


def cache_put(output):
    token = uuid.uuid4().hex
    with LOCK:
        CACHE[token] = output
        while len(CACHE) > 8:
            CACHE.popitem(last=False)
    return token


class Cancelled(Exception):
    pass


def run_job(job):
    """Phases: geometry+QA -> export bytes. Cancellation is honoured between
    phases (kernel operations themselves are not interruptible)."""
    def phase(name):
        if job['cancel']:
            raise Cancelled()
        job['phase'] = name; job['phases'].append({'name': name, 'start': time.perf_counter()})

    def end():
        ph = job['phases'][-1]; ph['ms'] = round(1000 * (time.perf_counter() - ph.pop('start')), 1)
    try:
        if not WORK.acquire(timeout=120):
            raise DesignError('Motore occupato.')
        try:
            if job['cancel']:
                raise Cancelled()
            job['state'] = 'running'
            phase('geometria+QA'); res = recipes.run(job['recipe'], job['params']); end()
            phase('export'); meshes = res['meshes']; output = {'approved': res['approved'], 'meshes': meshes}
            if res['approved']:
                output.update({'stl': stl(meshes), '3mf': export_3mf(meshes), 'parts': studio.parts_zip(meshes)})
            token = cache_put(output); end()
            if job['cancel']:
                raise Cancelled()
            job['result'] = dict(id=token, meshes=[m.data() for m in meshes], palette=[], stats=res['stats'], checks=res['checks'],
                                 parts=res['parts'], approved=res['approved'], warnings=res['warnings'],
                                 inputHash=res['inputHash'], recipe=res['recipe'], version=res['version'], params=res['params'])
            job['state'] = 'succeeded'
        finally:
            WORK.release()
    except Cancelled:
        job['state'] = 'cancelled'
    except (DesignError, ValueError, TypeError) as e:
        job['state'] = 'failed'; job['error'] = str(e)
    except Exception as e:  # never leak internals to the client
        job['state'] = 'failed'; job['error'] = 'Errore interno nella geometria.'; print('job error', repr(e), flush=True)
    finally:
        job['phase'] = None; job['finished'] = time.time()


def public(job):
    return {k: job[k] for k in ('id', 'state', 'phase', 'phases', 'error', 'result', 'recipe') if k in job}


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=str(ROOT / 'web'), **k)

    def log_message(self, fmt, *args):
        if os.environ.get('MORPHIX_QUIET') != '1':
            super().log_message(fmt, *args)

    def send(self, code, data, kind):
        self.send_response(code); self.send_header('Content-Type', kind); self.send_header('Content-Length', str(len(data)))
        self.send_header('Cache-Control', 'no-store'); self.send_header('X-Content-Type-Options', 'nosniff'); self.end_headers(); self.wfile.write(data)

    def json(self, obj, code=200):
        return self.send(code, json.dumps(obj, ensure_ascii=False).encode(), 'application/json')

    def guard(self):
        if self.headers.get('Origin') not in (None, f'http://{self.headers.get("Host")}'):
            raise DesignError('Origine non autorizzata.')
        host = (self.headers.get('Host') or '').rsplit(':', 1)[0]
        if host not in ('127.0.0.1', 'localhost'):
            raise DesignError('Host non autorizzato.')  # DNS-rebinding guard

    def body(self):
        if self.headers.get('Content-Type', '').split(';')[0] != 'application/json':
            raise DesignError('Richiesta JSON obbligatoria.')
        n = int(self.headers.get('Content-Length', '0'))
        if not 0 < n <= 80_000_000:
            raise DesignError('Richiesta troppo grande (80 MB).')
        p = json.loads(self.rfile.read(n))
        if not isinstance(p, dict):
            raise DesignError('Oggetto JSON obbligatorio.')
        return p

    # ------------------------------------------------------------- GET ----
    def do_GET(self):
        if not self.path.startswith('/api/'):
            return super().do_GET()
        try:
            self.guard()
            if self.path == '/api/recipes':
                return self.json(recipes.catalog())
            if self.path == '/api/printers':
                return self.json(print_layout.printers())
            m = re.fullmatch(r'/api/jobs/([0-9a-f]{32})', self.path)
            if m:
                with JOB_LOCK:
                    job = JOBS.get(m.group(1))
                return self.json(public(job)) if job else self.json({'error': 'Job inesistente.'}, 404)
            if self.path == '/api/projects':
                return self.json(STORE.list())
            m = re.fullmatch(rf'/api/projects/({UUID})/assets/([a-f0-9]{{64}})', self.path)
            if m:
                return self.send(200, STORE.asset_bytes(*m.groups()), 'application/octet-stream')
            m = re.fullmatch(rf'/api/projects/({UUID})(/doctor|/archive|/draft)?', self.path)
            if m:
                pid, sub = m.groups()
                if sub == '/draft':
                    return self.json(STORE.read_draft(pid))
                if sub == '/doctor':
                    return self.json(STORE.doctor(pid))
                if sub == '/archive':
                    return self.send(200, STORE.export_archive(pid), 'application/zip')
                doc, state = STORE.open(pid)
                return self.json({'document': doc, 'state': state})
            return self.json({'error': 'Percorso API inesistente.'}, 404)
        except (ProjectError, DesignError, ValueError) as e:
            return self.json({'error': str(e)}, 400)
        except OSError as e:
            self.log_error('%s', e); return self.json({'error': 'Errore di archiviazione locale.'}, 500)

    # ------------------------------------------------------------ POST ----
    def do_POST(self):
        try:
            self.guard()
            p = self.body()
            if self.path in ('/api/build', '/api/stl', '/api/3mf', '/api/studio', '/api/export'):
                return self.legacy(p)
            if self.path == '/api/jobs':
                rid = p.get('recipe'); params = p.get('params', {})
                if rid not in recipes.REGISTRY:
                    raise DesignError('Generatore inesistente.')
                recipes.canonical_params(recipes.REGISTRY[rid], params)  # fail fast on bad input
                job = {'id': uuid.uuid4().hex, 'recipe': rid, 'params': params, 'state': 'queued', 'phase': None,
                       'phases': [], 'cancel': False, 'created': time.time()}
                with JOB_LOCK:
                    JOBS[job['id']] = job
                    for old in [k for k, j in JOBS.items() if j['state'] not in ('queued', 'running', 'cancelling')][:max(0, len(JOBS) - MAX_JOBS)]:
                        JOBS.pop(old)
                threading.Thread(target=run_job, args=(job,), daemon=True).start()
                return self.json(public(job), 202)
            m = re.fullmatch(r'/api/jobs/([0-9a-f]{32})/cancel', self.path)
            if m:
                with JOB_LOCK:
                    job = JOBS.get(m.group(1))
                if not job:
                    return self.json({'error': 'Job inesistente.'}, 404)
                if job['state'] in ('queued', 'running'):
                    job['cancel'] = True; job['state'] = 'cancelling'
                return self.json(public(job))
            if self.path == '/api/plate':
                return self.plate(p)
            if self.path == '/api/projects':
                return self.json(STORE.create(p.get('name', 'Progetto senza titolo')), 201)
            if self.path == '/api/projects/import':
                return self.json(STORE.import_archive(self.b64(p.get('data'))), 201)
            m = re.fullmatch(rf'/api/projects/({UUID})/(commit|autosave|assets)', self.path)
            if m:
                pid, action = m.groups()
                if action == 'assets':
                    return self.json(STORE.add_asset(pid, self.b64(p.get('data')), p.get('mime'), p.get('width', 1), p.get('height', 1)), 201)
                doc = p.get('document')
                if not isinstance(doc, dict) or doc.get('id') != pid:
                    raise ProjectError('Documento non corrispondente al progetto.')
                if action == 'commit':
                    return self.json(STORE.commit(doc, p.get('expectedRevision')))
                return self.json({'savedAt': STORE.autosave(doc, p.get('baseRevision'))})
            return self.json({'error': 'Percorso API inesistente.'}, 404)
        except RevisionConflict as e:
            return self.json({'error': str(e), 'conflict': True}, 409)
        except (ProjectError, DesignError, ValueError, TypeError, AttributeError, KeyError) as e:
            return self.json({'error': str(e)}, 400)
        except OSError as e:
            self.log_error('%s', e); return self.json({'error': 'Errore di archiviazione locale: progetto precedente conservato.'}, 500)
        except Exception as e:
            self.log_error('%s', e); return self.json({'error': 'Errore interno nella geometria.'}, 500)

    def plate(self, p):
        with LOCK:
            obj = CACHE.get(p.get('id'))
        if obj is None or not obj.get('meshes'):
            raise DesignError('Modello non disponibile: rigenera prima di disporre il piatto.')
        if obj.get('approved') is False:
            raise DesignError('Piatto bloccato: i controlli geometrici obbligatori non sono superati.')
        plates, report = print_layout.plate_meshes(obj['meshes'], p.get('printer'))
        if not plates:
            raise DesignError('Nessuna parte entra nel volume di stampa del profilo scelto.')
        files = [export_3mf(pl) for pl in plates]  # re-validated and re-read by export_3mf
        if len(files) == 1:
            data, kind = files[0], '3mf'
        else:
            import io, zipfile
            buf = io.BytesIO()
            with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
                for i, f in enumerate(files):
                    z.writestr(f'piatto_{i + 1}.3mf', f)
            data, kind = buf.getvalue(), 'zip'
        token = cache_put({'approved': True, 'plate': data})
        return self.json(dict(id=token, format=kind, report=report))

    @staticmethod
    def b64(data):
        if not isinstance(data, str):
            raise ProjectError('Dati base64 mancanti.')
        try:
            return base64.b64decode(data.split(',')[-1], validate=True)
        except (binascii.Error, ValueError) as e:
            raise ProjectError('Base64 non valido.') from e

    def legacy(self, p):
        if self.path == '/api/export':
            with LOCK:
                obj = CACHE.get(p.get('id'))
            if obj is None:
                raise DesignError('Anteprima scaduta. Rigenera il progetto.')
            if obj.get('approved') is False:
                raise DesignError('Export bloccato: i controlli geometrici obbligatori non sono superati.')
            data = obj.get(p.get('format'))
            if not isinstance(data, bytes):
                raise DesignError('Formato non disponibile.')
            return self.send(200, data, 'application/octet-stream')
        if not WORK.acquire(blocking=False):
            return self.send(503, b'{"error":"Motore occupato. Riprova."}', 'application/json')
        try:
            if self.path == '/api/studio':
                meshes, mono, palette, stats = studio.build(p)
                token = cache_put({'stl': stl([mono]), '3mf': export_3mf(meshes), 'parts': studio.parts_zip(meshes)})
                return self.json(dict(id=token, meshes=[m.data() for m in meshes], palette=palette, stats=stats))
            meshes, mono, palette, stats = build_image(p)
            if self.path == '/api/build':
                return self.json(dict(meshes=[m.data() for m in meshes], palette=palette, stats=stats))
            if self.path == '/api/stl':
                return self.send(200, stl([mono]), 'application/octet-stream')
            return self.send(200, export_3mf(meshes), 'application/octet-stream')
        finally:
            WORK.release()


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--port', type=int, default=8000); a = ap.parse_args()
    print(f'http://127.0.0.1:{a.port}', flush=True)
    ThreadingHTTPServer(('127.0.0.1', a.port), Handler).serve_forever()
