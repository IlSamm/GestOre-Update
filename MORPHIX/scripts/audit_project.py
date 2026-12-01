#!/usr/bin/env python3
"""Non-destructive first-session audit. Never approves gates or modifies source.
Use --run-tests to execute the existing offline test suites and loopback API smoke.
Reports are local, with explicit NOT_RUN for unavailable external evidence.
"""
import argparse, csv, hashlib, importlib.metadata, json, os, platform, shutil, subprocess, sys, time
from pathlib import Path
from build_registry import build as build_registry
ROOT=Path(__file__).resolve().parents[1]
DATA=ROOT/'docs/specifiche_esecutive'
OUT=ROOT/'docs/development/local_audit'

def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))

def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def manifest_check():
    entries=[]
    for line in (ROOT/'MANIFEST.sha256').read_text(encoding='utf-8').splitlines():
        expected, rel=line.split(maxsplit=1); rel=rel.strip().removeprefix('*'); p=(ROOT/rel).resolve()
        if not p.is_relative_to(ROOT): raise ValueError('Manifest: path esterno')
        actual=sha(p) if p.is_file() else None
        entries.append({'path':rel,'state':'MATCH' if actual==expected else 'CHANGED_OR_MISSING'})
    return {'entries':len(entries),'changed':[x['path'] for x in entries if x['state']!='MATCH'], 'note':'Differenze attese dopo modifiche locali; verificare diff, non rigenerare manifest per nascondere difetti.'}

def run(name,cmd,enabled,timeout):
    if not enabled: return {'name':name,'status':'NOT_RUN','reason':'Usare --run-tests'}
    if not cmd[0]: return {'name':name,'status':'BLOCKED','reason':'Eseguibile assente'}
    start=time.monotonic()
    try:
        r=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True,errors='replace',timeout=timeout)
        log=OUT/(name+'.log');log.write_text(r.stdout+'\n--- stderr ---\n'+r.stderr,encoding='utf-8')
        return {'name':name,'status':'PASS' if r.returncode==0 else 'FAIL','returncode':r.returncode,'seconds':round(time.monotonic()-start,3),'log':str(log.relative_to(ROOT)),'log_sha256':sha(log)}
    except (OSError,subprocess.TimeoutExpired) as e: return {'name':name,'status':'BLOCKED','reason':type(e).__name__}

def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--run-tests',action='store_true'); args=ap.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    backlog=rows(DATA/'BACKLOG.csv'); ext=rows(ROOT/'docs/development/IDEAS_IMPLEMENTATION.csv'); tests={r['test']:r for r in rows(DATA/'MATRICE_TEST.csv')}
    state=json.loads((ROOT/'docs/development/STATE.json').read_text(encoding='utf-8')); gate_set=set(state['approvedGates']); deps={r['ticket']:r['prerequisiti'].split('/') for r in ext}; completed={'CHIUSO','COMPLETATO','VALIDATO'}
    byid={r['ticket']:r for r in backlog}
    registry=build_registry()
    features={f['id']:f for f in registry['features']}
    inventory=[]
    for r in backlog:
        protocol=tests[r['test']]; gate=int(r['gate'][1:]); blocked=[f'G{i}' for i in range(gate) if f'G{i}' not in gate_set]+[d for d in deps.get(r['ticket'],[]) if byid[d]['stato'] not in completed]
        # Documented status isn't proof. Baseline tests are not assigned to individual protocols.
        candidate=features[r['spec']]['evidence']
        gaps=['Protocollo individuale non eseguito',candidate['limit']]
        if any(x['lookup']!='FOUND' for x in candidate['source']+candidate['test_lookup']): gaps.append('Riferimento sorgente/test mancante: correggere la mappa e ispezionare.')
        inventory.append({'candidate_evidence':candidate,'gaps':gaps,'is_active':r['ticket']==state['activeTicket'],'id':r['ticket'],'spec':r['spec'],'test':r['test'],'recorded_status':r['stato'],'recorded_protocol_status':protocol['stato'],'blocking_prerequisites':blocked,'audit_protocol_result':'NOT_RUN','next':'REVIEW_EVIDENCE' if r['stato'] in completed else ('BLOCKED_PREREQUISITES' if blocked else 'VERIFY_OR_IMPLEMENT')})
    packages={}
    for n in ['Pillow','Shapely','numpy','trimesh','manifold3d','jsonschema']:
        try: packages[n]=importlib.metadata.version(n)
        except importlib.metadata.PackageNotFoundError: packages[n]='NOT_INSTALLED'
    results=[run('organization',[sys.executable,'scripts/test_organization.py'],args.run_tests,60),run('development',[sys.executable,'scripts/verify_development.py'],args.run_tests,90),run('application',[sys.executable,'verifica.py'],args.run_tests,180),run('frontend_syntax',[shutil.which('node'),'--check','app/web/app.js'],args.run_tests,30)]
    report={'version':2,'registry_counts':registry['counts'],'environment':{'platform':platform.platform(),'machine':platform.machine(),'python':platform.python_version(),'packages':packages},'manifest':manifest_check(),'checks':results,'checkpoint_ticket':state['activeTicket'],'approved_gates':state['approvedGates'],'inventory':inventory,'external_evidence':{k:'NOT_RUN' for k in ['Claude Code/ECC runtime','macOS and Windows compatibility','GPU benchmark','Bambu Studio/AMS','physical print and measurements']},'policy':'No PASS at ticket level from a general suite. Review code and execute the dedicated protocol for each ticket. No gate or backlog is mutated.'}
    dest=OUT/'REPORT.json'; tmp=dest.with_suffix('.tmp'); tmp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8'); tmp.replace(dest)
    print(f"AUDIT {len(inventory)} ticket; checkpoint {state['activeTicket']}; {len(report['manifest']['changed'])} differenze manifest")
    for r in results:print(r['status'],r['name'])
    print('Report:',dest.relative_to(ROOT));print('Nessun gate approvato dall’audit. Protocolli individuali e prove esterne non eseguiti.')
    return 1 if any(r['status'] in ('FAIL','BLOCKED') for r in results) else 0
if __name__=='__main__':raise SystemExit(main())
