"""API integration: jobs (W02 states), export gate, project store endpoints (W01)."""
import base64, io, json, os, tempfile, threading, time, unittest, zipfile
import urllib.request, urllib.error

TMP = tempfile.mkdtemp(); os.environ['MORPHIX_HOME'] = TMP; os.environ['MORPHIX_QUIET'] = '1'
import server  # noqa: E402  (reads MORPHIX_HOME at import)


class API(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.httpd = server.ThreadingHTTPServer(('127.0.0.1', 0), server.Handler)
        cls.url = f'http://127.0.0.1:{cls.httpd.server_address[1]}'
        threading.Thread(target=cls.httpd.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.httpd.shutdown()

    def call(self, path, data=None, headers=None):
        req = urllib.request.Request(self.url + path, data=None if data is None else json.dumps(data).encode(),
                                     headers={'Content-Type': 'application/json', **(headers or {})})
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                raw = r.read(); return r.status, (json.loads(raw) if r.headers.get('Content-Type') == 'application/json' else raw)
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read())

    def wait(self, jid):
        for _ in range(1200):
            code, job = self.call(f'/api/jobs/{jid}')
            if job['state'] in ('succeeded', 'failed', 'cancelled'):
                return job
            time.sleep(.05)
        self.fail('job timeout')

    def test_catalog(self):
        code, cat = self.call('/api/recipes'); self.assertEqual(code, 200)
        self.assertIn('gear.spur', [c['id'] for c in cat])

    def test_job_success_and_export(self):
        code, job = self.call('/api/jobs', {'recipe': 'gear.spur', 'params': {'teeth': 14}}); self.assertEqual(code, 202)
        job = self.wait(job['id']); self.assertEqual(job['state'], 'succeeded', job.get('error'))
        self.assertEqual([p['name'] for p in job['phases']], ['geometria+QA', 'export'])
        self.assertTrue(all('ms' in p for p in job['phases'])); res = job['result']; self.assertTrue(res['approved'])
        code, data = self.call('/api/export', {'id': res['id'], 'format': '3mf'}); self.assertEqual(code, 200)
        with zipfile.ZipFile(io.BytesIO(data)) as z: self.assertIsNone(z.testzip())
        code, data = self.call('/api/export', {'id': res['id'], 'format': 'stl'}); self.assertEqual(len(data), 84 + 50 * int.from_bytes(data[80:84], 'little'))

    def test_plate(self):
        code, printers = self.call('/api/printers'); self.assertIn('bambu-a1-mini', [x['id'] for x in printers])
        code, job = self.call('/api/jobs', {'recipe': 'box.lid', 'params': {}}); job = self.wait(job['id'])
        code, plate = self.call('/api/plate', {'id': job['result']['id'], 'printer': 'bambu-a1-mini'}); self.assertEqual(code, 200, plate)
        self.assertEqual(plate['format'], '3mf'); self.assertEqual(len(plate['report']['plates'][0]), 2)
        code, data = self.call('/api/export', {'id': plate['id'], 'format': 'plate'}); self.assertEqual(code, 200)
        from forma.export_qa import read_export
        rep = read_export(data); lo, hi = rep['bounds']
        self.assertGreaterEqual(min(lo[:2]), 5 - 1e-6); self.assertLessEqual(max(hi[:2]), 175 + 1e-6); self.assertAlmostEqual(lo[2], 0, places=6)
        self.assertEqual(self.call('/api/plate', {'id': job['result']['id'], 'printer': 'nope'})[0], 400)
        self.assertEqual(self.call('/api/plate', {'id': 'missing', 'printer': 'bambu-a1'})[0], 400)

    def test_job_validation_and_cancel(self):
        self.assertEqual(self.call('/api/jobs', {'recipe': 'gear.spur', 'params': {'teeth': 3}})[0], 400)
        self.assertEqual(self.call('/api/jobs', {'recipe': 'x'})[0], 400)
        code, job = self.call('/api/jobs', {'recipe': 'vase.twist', 'params': {}})
        code, c = self.call(f'/api/jobs/{job["id"]}/cancel', {}); self.assertIn(c['state'], ('cancelling', 'succeeded'))
        self.assertIn(self.wait(job['id'])['state'], ('cancelled', 'succeeded'))
        self.assertEqual(self.call('/api/jobs/' + '0' * 32)[0], 404)

    def test_export_gate_blocks_unapproved(self):
        token = server.cache_put({'approved': False}); code, err = self.call('/api/export', {'id': token, 'format': 'stl'})
        self.assertEqual(code, 400); self.assertIn('bloccato', err['error'])

    def test_security_headers(self):
        self.assertEqual(self.call('/api/recipes', headers={'Host': 'evil.example'})[0], 400)
        self.assertEqual(self.call('/api/projects', {'name': 'x'}, headers={'Origin': 'http://evil.example'})[0], 400)

    def test_projects_roundtrip_conflict_doctor_archive(self):
        code, doc = self.call('/api/projects', {'name': 'API'}); self.assertEqual(code, 201)
        pid = doc['id']; png = base64.b64encode(open(os.path.join(os.path.dirname(server.__file__), 'web', 'example.png'), 'rb').read()).decode()
        code, asset = self.call(f'/api/projects/{pid}/assets', {'data': png, 'mime': 'image/png', 'width': 10, 'height': 10}); self.assertEqual(code, 201)
        doc['assets'].append(asset)
        code, doc1 = self.call(f'/api/projects/{pid}/commit', {'document': doc, 'expectedRevision': 0}); self.assertEqual(doc1['revision'], 1)
        code, err = self.call(f'/api/projects/{pid}/commit', {'document': doc, 'expectedRevision': 0}); self.assertEqual(code, 409)
        self.assertEqual(self.call(f'/api/projects/{pid}/autosave', {'document': doc1, 'baseRevision': 1})[0], 200)
        code, opened = self.call(f'/api/projects/{pid}'); self.assertEqual(opened['state']['draft']['baseRevision'], 1)
        code, rep = self.call(f'/api/projects/{pid}/doctor'); self.assertTrue(rep['ok'])
        code, arc = self.call(f'/api/projects/{pid}/archive'); self.assertEqual(code, 200)
        code, imp = self.call('/api/projects/import', {'data': base64.b64encode(arc).decode()}); self.assertEqual(code, 201)
        self.assertNotEqual(imp['id'], pid)
        self.assertEqual(self.call('/api/projects/../../etc')[0], 404)
        self.assertEqual(self.call(f'/api/projects/{pid}/commit', {'document': {'id': 'other'}, 'expectedRevision': 1})[0], 400)


if __name__ == '__main__':
    unittest.main()
