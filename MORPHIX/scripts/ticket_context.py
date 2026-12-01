#!/usr/bin/env python3
"""Return a compact, read-only context for a single MORPHIX ticket."""
import argparse
import csv
import json
import re
from pathlib import Path
from build_registry import build as build_registry
from agent_route import route

ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'docs/specifiche_esecutive'

def rows(name):
    with (DATA/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('ticket',nargs='?')
    args=ap.parse_args()
    state=json.loads((ROOT/'docs/development/STATE.json').read_text(encoding='utf-8'))
    wanted=args.ticket or state['activeTicket']
    match=next((r for r in rows('BACKLOG.csv') if r['ticket']==wanted),None)
    if match is None:
        ap.error('Ticket sconosciuto: '+wanted)
    spec=match['spec']
    text=(DATA/'SPECIFICHE_V7.md').read_text(encoding='utf-8')
    section=re.search(r'^### '+re.escape(spec)+r'\b[^\n]*\n.*?(?=^### |\Z)',text,re.M|re.S)
    if section is None:
        raise RuntimeError('Scheda specifica non trovata: '+spec)
    result={'ticket':match,'checkpoint_attivo':state if wanted==state['activeTicket'] else None,'passaggi':[r for r in rows('TASK_ELEMENTARI.csv') if r['specifica']==spec],'test':[r for r in rows('MATRICE_TEST.csv') if r['test']==match['test']],'scheda':section.group().strip()}
    with (ROOT/'docs/development/IDEAS_IMPLEMENTATION.csv').open(encoding='utf-8-sig',newline='') as handle:
        result['estensione'] = next((r for r in csv.DictReader(handle) if r['ticket']==wanted), None)
    result['candidate_evidence']=next(f['evidence'] for f in build_registry()['features'] if f['id']==spec)
    result['specialist_routing']=route(wanted)
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__':main()
