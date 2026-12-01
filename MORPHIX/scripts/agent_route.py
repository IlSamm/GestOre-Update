#!/usr/bin/env python3
"""Read-only domain routing. No agent execution or network access."""
import argparse
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def route(ticket=None):
    data=json.loads((ROOT/'docs/development/AGENT_ROUTING.json').read_text(encoding='utf-8'))
    if ticket is None:
        ticket=json.loads((ROOT/'docs/development/STATE.json').read_text(encoding='utf-8'))['activeTicket']
    item=data['tickets'][ticket]
    names=dict.fromkeys(item['planning']+item['review'])
    return {'ticket':ticket,**item,'definitions':{n:data['agents'][n] for n in names},'runtime':'NOT_CHECKED: verificare disponibilita nel client; routing non equivale a delega.'}

def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('ticket',nargs='?'); args=p.parse_args()
    try: result=route(args.ticket)
    except KeyError: p.error('Ticket sconosciuto: '+str(args.ticket))
    print(json.dumps(result,ensure_ascii=False,indent=2))

if __name__=='__main__': main()
