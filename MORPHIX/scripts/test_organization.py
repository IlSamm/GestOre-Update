#!/usr/bin/env python3
import json, re, subprocess, sys, tempfile, unittest, shutil
from pathlib import Path
from build_registry import ROOT, DEV, build, dashboard, inspect_source
class Organization(unittest.TestCase):
    @classmethod
    def setUpClass(cls):cls.data=build()
    def test_complete_coverage(self):
        d=self.data; self.assertEqual(d['counts'],{'features':len(d['features']),'tickets':len(d['tickets']),'steps':sum(len(x['steps']) for x in d['features']),'protocols':sum(len(x['protocols']) for x in d['features']),'commands':len(d['commands'])});self.assertEqual({t['ticket'] for t in d['tickets']},{t for f in d['features'] for t in f['tickets']})
    def test_evidence(self):
        for f in self.data['features']:
            e=f['evidence']; self.assertIn(e['kind'],{'PARZIALE','LEGACY','DA_ISPEZIONARE'}); self.assertTrue(e['limit']); self.assertTrue(all(r['lookup']=='FOUND' for r in e['source']+e['test_lookup']))
        self.assertEqual(inspect_source({'path':'app/forma/procedural.py','symbol':'absent_symbol'}),'SYMBOL_MISSING');self.assertEqual(inspect_source({'path':'../outside','symbol':None}),'MISSING')
    def test_dependency_order(self):
        order={r['ticket']:i for i,r in enumerate(self.data['tickets'])}; self.assertTrue(all(order[x]<order[r['ticket']] for r in self.data['tickets'] for x in r['explicit_prerequisites']))
    def test_generated(self):
        self.assertEqual(json.loads((DEV/'FEATURE_REGISTRY.json').read_text(encoding='utf-8')),self.data); self.assertEqual((ROOT/'DEVELOPMENT_PROGRESS.html').read_text(encoding='utf-8'),dashboard(self.data))
    def test_dashboard_data_and_syntax(self):
        page=dashboard(self.data); embedded=re.search(r'<script type="application/json" id="data">(.*?)</script>',page,re.S).group(1);self.assertEqual(json.loads(embedded),self.data)
        script=re.search(r'<script>(.*?)</script>',page,re.S).group(1)
        if not shutil.which('node'):self.skipTest('Node unavailable')
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'dashboard.js';p.write_text(script,encoding='utf-8');subprocess.run(['node','--check',str(p)],check=True)
    def test_index_links(self):
        for p in [ROOT/'MASTER_INDEX.md',ROOT/'INIZIA_QUI.md']:
            for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):self.assertTrue((p.parent/link).is_file(),link)
    def test_ticket_context(self):
        for t in ['G0-01','G10-39','G10-12']:
            r=json.loads(subprocess.check_output([sys.executable,str(ROOT/'scripts/ticket_context.py'),t],text=True));self.assertEqual(r['ticket']['ticket'],t);self.assertIn('candidate_evidence',r)
if __name__=='__main__':unittest.main(verbosity=2)
