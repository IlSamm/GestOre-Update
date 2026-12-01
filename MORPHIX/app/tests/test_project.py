"""T-W01 (local project, revisions, recovery) and T-N12 (Project Doctor)."""
import hashlib, io, json, os, tempfile, unittest, zipfile
from pathlib import Path
from unittest import mock

from forma import project as P
from forma.project import ProjectStore, ProjectError, RevisionConflict, schema_errors, migrate, new_document

PNG = bytes.fromhex('89504e470d0a1a0a0000000d4948445200000001000000010806000000'
                    '1f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082')


def blob(i):
    return PNG + i.to_bytes(4, 'big')  # 5 distinct originals


class TW01Project(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.store = ProjectStore(self.tmp.name)

    def tearDown(self):
        for root, dirs, files in os.walk(self.tmp.name):
            for f in files: os.chmod(os.path.join(root, f), 0o644)
        self.tmp.cleanup()

    def make(self):
        doc = self.store.create('Prova W01'); pid = doc['id']
        hashes = []
        for i in range(5):
            a = self.store.add_asset(pid, blob(i), 'image/png'); doc['assets'].append(a); hashes.append(a['sha256'])
        doc = self.store.commit(doc, 0)                         # rev 1
        doc['materials'].append({'id': 'm1', 'name': 'PLA nero', 'displayColor': '#111111', 'slotHint': 1})
        doc = self.store.commit(doc, 1)                         # rev 2
        doc['operations'].append({'id': 'op1', 'type': 'kernel.box', 'inputIds': [], 'params': {'x': 10}, 'version': 1})
        doc = self.store.commit(doc, 2)                         # rev 3
        return pid, doc, hashes

    def test_example_document_valid(self):
        ex = json.loads((P.SCHEMA_PATH.parent / 'project.example.json').read_text(encoding='utf-8'))
        self.assertEqual(schema_errors(ex), [])
        self.assertTrue(schema_errors({**ex, 'units': 'inch'}))
        self.assertTrue(schema_errors({**ex, 'extra': 1}))

    def test_five_assets_three_revisions_reopen(self):
        pid, doc, hashes = self.make()
        again, state = self.store.open(pid)
        self.assertEqual(again, doc); self.assertEqual(again['revision'], 3); self.assertFalse(state['recovered'])
        self.assertEqual(self.store.history(pid), [0, 1, 2, 3])
        for h in hashes: self.assertEqual(hashlib.sha256(self.store.asset_bytes(pid, h)).hexdigest(), h)

    def test_stale_revision_rejected(self):
        pid, doc, _ = self.make()
        with self.assertRaises(RevisionConflict): self.store.commit(doc, 2)
        self.assertEqual(self.store.open(pid)[0]['revision'], 3)

    def test_interrupted_write_keeps_last_commit(self):
        pid, doc, _ = self.make(); before = (Path(self.tmp.name) / pid / 'project.json').read_bytes()
        doc['name'] = 'Nuovo nome'
        with mock.patch.object(P.os, 'replace', side_effect=OSError('interrotto')):
            with self.assertRaises(OSError): self.store.commit(doc, 3)
        self.assertEqual((Path(self.tmp.name) / pid / 'project.json').read_bytes(), before)
        self.assertEqual(self.store.open(pid)[0]['revision'], 3)
        self.assertFalse([p for p in (Path(self.tmp.name) / pid).rglob('.tmp-*')])  # no temp debris

    def test_disk_full_keeps_last_commit(self):
        pid, doc, _ = self.make()
        with mock.patch.object(P.os, 'fsync', side_effect=OSError(28, 'No space left on device')):
            with self.assertRaises(OSError): self.store.commit(doc, 3)
        self.assertEqual(self.store.open(pid)[0]['revision'], 3)

    def test_crash_corrupted_manifest_recovers_last_revision(self):
        pid, doc, hashes = self.make()
        (Path(self.tmp.name) / pid / 'project.json').write_bytes(b'{"schemaVersion": 1, "trunc')
        rec, state = self.store.open(pid)
        self.assertTrue(state['recovered']); self.assertEqual(rec['revision'], 3); self.assertEqual(rec, doc)
        for h in hashes: self.store.asset_bytes(pid, h)  # originals unchanged

    def test_wrong_hash_detected(self):
        pid, doc, hashes = self.make(); p = Path(self.tmp.name) / pid / 'assets' / hashes[0]
        os.chmod(p, 0o644); p.write_bytes(b'altered')
        with self.assertRaises(ProjectError): self.store.asset_bytes(pid, hashes[0])
        with self.assertRaises(ProjectError): self.store.export_archive(pid)

    def test_path_traversal_rejected(self):
        pid, doc, _ = self.make()
        bad = json.loads(json.dumps(doc)); bad['assets'][0]['originalPath'] = '../../etc/passwd'
        with self.assertRaises(ProjectError): self.store.commit(bad, 3)
        for evil in ('../x', '..', '/abs', 'a/b'):
            with self.assertRaises(ProjectError): self.store.open(evil)
        z = io.BytesIO()
        with zipfile.ZipFile(z, 'w') as f:
            f.writestr('project.json', json.dumps(doc)); f.writestr('../evil.txt', 'x')
        with self.assertRaises(ProjectError): self.store.import_archive(z.getvalue())

    def test_archive_roundtrip_and_tamper(self):
        pid, doc, hashes = self.make(); data = self.store.export_archive(pid)
        imported = self.store.import_archive(data)
        self.assertNotEqual(imported['id'], pid); self.assertEqual(imported['assets'], doc['assets'])
        for h in hashes: self.store.asset_bytes(imported['id'], h)
        z = io.BytesIO()
        with zipfile.ZipFile(io.BytesIO(data)) as src, zipfile.ZipFile(z, 'w') as dst:
            for n in src.namelist(): dst.writestr(n, b'tampered' if n == 'assets/' + hashes[1] else src.read(n))
        with self.assertRaises(ProjectError): self.store.import_archive(z.getvalue())

    def test_autosave_draft_and_discard(self):
        pid, doc, _ = self.make(); draft = dict(doc, name='Bozza')
        self.store.autosave(draft, 3)
        rec, state = self.store.open(pid)
        self.assertEqual(rec['name'], 'Prova W01'); self.assertEqual(state['draft']['baseRevision'], 3)
        self.assertEqual(self.store.read_draft(pid)['name'], 'Bozza')
        committed = self.store.commit(self.store.read_draft(pid), 3)
        self.assertEqual(committed['name'], 'Bozza'); self.assertIsNone(self.store.open(pid)[1]['draft'])

    def test_rename_duplicate_revert(self):
        pid, doc, _ = self.make()
        r = self.store.rename(pid, 'Rinominato', 3); self.assertEqual((r['name'], r['revision']), ('Rinominato', 4))
        with self.assertRaises(ProjectError): self.store.rename(pid, '', 4)
        copy = self.store.duplicate(pid); self.assertEqual(copy['revision'], 0); self.assertEqual(len(copy['assets']), 5)
        back = self.store.revert(pid, 1, 4); self.assertEqual(back['revision'], 5); self.assertEqual(back['materials'], [])
        self.assertEqual(len(self.store.list()), 2)

    def test_asset_validation(self):
        pid = self.store.create('a')['id']
        with self.assertRaises(ProjectError): self.store.add_asset(pid, b'', 'image/png')
        with self.assertRaises(ProjectError): self.store.add_asset(pid, b'x', 'text/html')
        a = self.store.add_asset(pid, PNG, 'image/png'); b = self.store.add_asset(pid, PNG, 'image/png')
        self.assertEqual(a['sha256'], b['sha256'])  # content addressed, stored once

    def test_migrate_v8_and_unknown(self):
        v8 = {'version': 8, 'project': {'name': 'Vecchio', 'mode': 'tray', 'size': 60, 'assets': []}}
        doc = migrate(v8); doc.pop('_legacyAssets')
        self.assertEqual(schema_errors(doc), []); self.assertEqual(doc['operations'][0]['type'], 'studio.tray')
        self.assertEqual(v8['project']['mode'], 'tray')  # source untouched
        for bad in ({'version': 7}, {'schemaVersion': 99}, [], 'x'):
            with self.assertRaises(ProjectError): migrate(bad)


class TN12Doctor(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.store = ProjectStore(self.tmp.name)
        doc = self.store.create('Doctor'); self.pid = doc['id']
        a = self.store.add_asset(self.pid, PNG, 'image/png'); doc['assets'].append(a); self.doc = self.store.commit(doc, 0)
        self.dir = Path(self.tmp.name) / self.pid; self.sha = a['sha256']

    def tearDown(self):
        for root, dirs, files in os.walk(self.tmp.name):
            for f in files: os.chmod(os.path.join(root, f), 0o644)
        self.tmp.cleanup()

    def codes(self):
        return {i['code'] for i in self.store.doctor(self.pid)['issues']}

    def test_healthy(self):
        r = self.store.doctor(self.pid); self.assertTrue(r['ok']); self.assertEqual(r['lastValidRevision'], 1)

    def test_missing_altered_traversal_version(self):
        p = self.dir / 'assets' / self.sha; os.chmod(p, 0o644); original = p.read_bytes()
        p.write_bytes(b'x'); self.assertIn('ASSET_ALTERED', self.codes())
        p.unlink(); self.assertIn('ASSET_MISSING', self.codes())
        p.write_bytes(original)
        m = json.loads((self.dir / 'project.json').read_text()); m['assets'][0]['originalPath'] = '../../x'
        (self.dir / 'project.json').write_text(json.dumps(m)); self.assertIn('PATH_TRAVERSAL', self.codes())
        m['assets'][0]['originalPath'] = 'assets/' + self.sha; m['schemaVersion'] = 7
        (self.dir / 'project.json').write_text(json.dumps(m)); self.assertIn('UNKNOWN_VERSION', self.codes())
        # backup (journal) still opens fully and originals are intact
        rec, state = self.store.open(self.pid)
        self.assertTrue(state['recovered']); self.assertEqual(rec, self.doc)
        self.assertEqual(hashlib.sha256(self.store.asset_bytes(self.pid, self.sha)).hexdigest(), self.sha)


if __name__ == '__main__':
    unittest.main()
