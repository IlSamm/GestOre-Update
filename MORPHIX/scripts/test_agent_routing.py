#!/usr/bin/env python3
import csv
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path
from agent_route import route, ROOT

class AgentRouting(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((ROOT/'docs/development/AGENT_ROUTING.json').read_text(encoding='utf-8'))
        with (ROOT/'docs/specifiche_esecutive/BACKLOG.csv').open(encoding='utf-8-sig',newline='') as f:
            cls.rows={r['ticket']:r for r in csv.DictReader(f)}
    def test_ticket_coverage(self):
        self.assertEqual(set(self.data['tickets']),set(self.rows))
        for t,r in self.rows.items():
            result=route(t)
            self.assertEqual((result['spec'],result['test']),(r['spec'],r['test']))
            self.assertTrue(result['planning'])
            self.assertIn('morphix-3d-quality-assurance',result['review'])
            self.assertEqual(len(result['review']),len(set(result['review'])))
            self.assertTrue(set(result['planning'])<=set(result['review']))
            self.assertEqual(set(result['definitions']),set(result['review']))
    def test_definitions(self):
        defs=self.data['agents']
        self.assertGreaterEqual(len(defs),16)
        self.assertEqual(set(defs),{p.stem for p in (ROOT/'.claude/agents').glob('*.md')})
        for n,x in defs.items():
            self.assertEqual(x['definition'],f'.claude/agents/{n}.md')
            front=(ROOT/x['definition']).read_text(encoding='utf-8').split('---',2)[1]
            self.assertRegex(front,rf'(?m)^name: {re.escape(n)}$')
            self.assertRegex(front,r'(?m)^description: .+$')
            self.assertRegex(front,r'(?m)^tools: Read, Grep, Glob$')
    def test_domains(self):
        checks={'G0-03':'computational-geometry-engineer','G7-12':'cad-engineer','G7-16':'mesh-repair-specialist','G7-20':'performance-engineer','G6-05':'bambu-integration-specialist','G8-05':'mechanical-engineer','G9-07':'procedural-generation-specialist','G10-37':'3d-printing-specialist','G10-42':'3d-file-format-specialist','G10-20':'image-to-3d-specialist'}
        for t,n in checks.items(): self.assertIn('morphix-'+n,route(t)['review'],t)
    def test_default_and_invalid(self):
        state=json.loads((ROOT/'docs/development/STATE.json').read_text(encoding='utf-8'))
        self.assertEqual(route()['ticket'],state['activeTicket'])
        with self.assertRaises(KeyError): route('INVALID')
        p=subprocess.run([sys.executable,str(ROOT/'scripts/agent_route.py'),'INVALID'],capture_output=True,text=True)
        self.assertNotEqual(p.returncode,0)
    def test_context_integration(self):
        p=subprocess.run([sys.executable,str(ROOT/'scripts/ticket_context.py'),'G10-36'],capture_output=True,text=True,check=True,timeout=30)
        self.assertEqual(json.loads(p.stdout)['specialist_routing'],route('G10-36'))
    def test_all_roles_used(self):
        used={n for t in self.data['tickets'].values() for n in t['review']}
        self.assertEqual(used,set(self.data['agents']))
    def test_no_fake_runtime(self):
        self.assertTrue(route()['runtime'].startswith('NOT_CHECKED'))
        self.assertIn('ecc@ecc',json.loads((ROOT/'.claude/settings.json').read_text(encoding='utf-8'))['enabledPlugins'])
        for p in ('AGENTS.md','CLAUDE.md','INIZIA_QUI.md','MASTER_INDEX.md'):
            self.assertIn('SPECIALIZED_AGENTS.md',(ROOT/p).read_text(encoding='utf-8'))

if __name__=='__main__': unittest.main(verbosity=2)
