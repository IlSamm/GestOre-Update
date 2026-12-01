#!/usr/bin/env python3
"""Build deterministic read-only registry and offline dashboard from canonical sources."""
import argparse, ast, csv, html, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'docs/specifiche_esecutive'; DEV=ROOT/'docs/development'
def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def inspect_source(ref):
    path=(ROOT/ref['path']).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():return 'MISSING'
    if ref['symbol'] and path.suffix=='.py':
        tree=ast.parse(path.read_text(encoding='utf-8'))
        if not any(isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef)) and n.name==ref['symbol'] for n in tree.body):return 'SYMBOL_MISSING'
    return 'FOUND'
def build():
    tickets=rows(D/'BACKLOG.csv'); tasks=rows(D/'TASK_ELEMENTARI.csv'); tests=rows(D/'MATRICE_TEST.csv'); commands=rows(D/'CATALOGO_COMANDI.csv')
    state=json.loads((DEV/'STATE.json').read_text(encoding='utf-8')); m=json.loads((DEV/'IMPLEMENTATION_EVIDENCE.json').read_text(encoding='utf-8'))['features']
    titles=dict(re.findall(r'^### (\w+) — (.+)$',(D/'SPECIFICHE_V7.md').read_text(encoding='utf-8'),re.M))
    ex={r['ticket']:r['prerequisiti'].split('/') for r in rows(DEV/'IDEAS_IMPLEMENTATION.csv')}
    testmap={r['test']:r for r in tests}; ids={r['ticket'] for r in tickets}; specs={r['specifica'] for r in tests}
    if set(titles)!=specs or not set(m)<=specs:raise ValueError('Spec mapping mismatch')
    features=[]
    for s,title in titles.items():
        ts=[r for r in tickets if r['spec']==s]
        if not ts:raise ValueError('No ticket '+s)
        ev=m.get(s,{'kind':'DA_ISPEZIONARE','source':[],'tests':[],'limit':'Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.'})
        evidence={**ev,'source':[dict(r,lookup=inspect_source(r)) for r in ev['source']], 'test_lookup':[{ 'path':p,'lookup':inspect_source({'path':p,'symbol':None})} for p in ev['tests']]}
        features.append({'id':s,'title':title,'tickets':[r['ticket'] for r in ts],'steps':[r['id'] for r in tasks if r['specifica']==s],'protocols':[r['test'] for r in tests if r['specifica']==s],'evidence':evidence})
    # Preserve full canonical commands; no guessed ticket mapping for legacy commands.
    return {'schemaVersion':1,'source':'generated from canonical CSV, specification headings, checkpoint and conservative evidence map','checkpoint':state,'features':features,'tickets':[dict(r,explicit_prerequisites=ex.get(r['ticket'],[]),previous_gates=[f'G{i}' for i in range(int(r['gate'][1:]))],protocol_status=testmap[r['test']]['stato']) for r in tickets],'commands':commands,'counts':{'features':len(features),'tickets':len(tickets),'steps':len(tasks),'protocols':len(tests),'commands':len(commands)}}
def dashboard(data):
    raw=json.dumps(data,ensure_ascii=False).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026')
    return '''<!doctype html><html lang="it"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>MORPHIX · Avanzamento</title><style>
:root{color-scheme:dark;--bg:#111318;--panel:#1a1d23;--line:#343942;--text:#f0f2f5;--muted:#a8b0be;--accent:#c3d9ee}*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:15px/1.5 system-ui,sans-serif}main{max-width:1280px;margin:auto;padding:28px}header{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}h1{font-size:24px;letter-spacing:.08em;margin:0}h2{font-size:18px}a{color:var(--accent)}p,.muted{color:var(--muted)}.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px;margin:22px 0}.stat,details{border:1px solid var(--line);background:var(--panel);border-radius:8px;padding:15px}.stat strong{display:block;font-size:26px}label{display:block;font-size:13px;color:var(--muted)}.filters{display:flex;gap:12px;flex-wrap:wrap;margin:20px 0}input,select{border:1px solid var(--line);background:var(--panel);color:var(--text);padding:10px;border-radius:6px;font:inherit;max-width:100%}input{min-width:230px}summary{cursor:pointer}details{margin:8px 0}details p{margin:8px 0}code{overflow-wrap:anywhere} .tag{font-size:12px;color:var(--accent);margin-left:8px} :focus-visible{outline:2px solid #d1e6ff;outline-offset:3px} @media(max-width:600px){main{padding:16px}input{min-width:0;width:100%}.filters>*{flex:1 1 100%}}
</style><main><header><div><h1>MORPHIX</h1><p>Registro di sviluppo · snapshot locale</p></div><a href="MASTER_INDEX.md">Indice principale</a></header><p>Stato dichiarato, non avanzamento funzionale misurato. Nessun PASS assegnato da questa pagina. Rigenerare con <code>python scripts/build_registry.py</code>.</p><div id="stats" class="stats"></div><div id="checkpoint"></div><div class="filters"><label>Ricerca<input id="q" type="search" placeholder="ID, titolo, descrizione, file"></label><label>Gate<select id="gate"><option value="">Tutti</option></select></label><label>Stato ticket<select id="status"><option value="">Tutti</option></select></label><label>Evidenza<select id="evidence"><option value="">Tutte</option><option>PARZIALE</option><option>LEGACY</option><option>DA_ISPEZIONARE</option></select></label></div><p id="count" aria-live="polite"></p><div id="list"></div><p><a href="docs/development/FEATURE_REGISTRY.json">Registro completo JSON e comandi</a> · <a href="docs/development/KNOWN_ISSUES.md">Limiti noti</a></p></main><script type="application/json" id="data">'''+raw+'''</script><script>
const d=JSON.parse(document.getElementById('data').textContent), $=id=>document.getElementById(id), f=new Map(d.features.map(x=>[x.id,x])); const closed=new Set(['CHIUSO','COMPLETATO','VALIDATO']); const esc=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
$('stats').innerHTML=[['Ticket',d.counts.tickets],['Schede',d.counts.features],['Passaggi',d.counts.steps],['Protocolli',d.counts.protocols],['Comandi',d.counts.commands],['Chiusi dichiarati',d.tickets.filter(x=>closed.has(x.stato)).length]].map(([k,v])=>`<div class="stat"><strong>${v}</strong>${esc(k)}</div>`).join('');$('checkpoint').textContent=`Checkpoint: ${d.checkpoint.activeTicket} · ${d.checkpoint.status} · Gate approvati: ${d.checkpoint.approvedGates.length}/11. ${d.checkpoint.nextAction}`;
for(const [id,k] of [['gate','gate'],['status','stato']])for(const v of new Set(d.tickets.map(x=>x[k]))){const o=document.createElement('option');o.textContent=v;o.value=v;$(id).append(o)}
function render(){const q=$('q').value.trim().toLowerCase(), g=$('gate').value,s=$('status').value,e=$('evidence').value;const a=d.tickets.filter(t=>{const x=f.get(t.spec);return (!g||g===t.gate)&&(!s||s===t.stato)&&(!e||e===x.evidence.kind)&&(!q||JSON.stringify([t,x]).toLowerCase().includes(q))});$('count').textContent=`${a.length} / ${d.tickets.length} ticket`; $('list').innerHTML=a.map(t=>{const x=f.get(t.spec),v=x.evidence;return `<details><summary><strong>${esc(t.ticket)}</strong> · ${esc(x.title)} <span class="tag">${esc(t.stato)} · ${esc(v.kind)}</span></summary><p>${esc(t.descrizione)}</p><p>Scheda ${esc(t.spec)} · protocollo ${esc(t.test)} (${esc(t.protocol_status)}) · ${x.steps.length} passaggi</p><p>Gate precedenti: ${esc(t.previous_gates.join(', ')||'nessuno')} · prerequisiti espliciti: ${esc(t.explicit_prerequisites.join(', ')||'vedi piano')}</p><p>${esc(v.limit)}</p><p>Codice candidato: ${v.source.map(r=>`<code>${esc(r.path)}${r.symbol?':'+esc(r.symbol):''} [${esc(r.lookup)}]</code>`).join(' · ')||'da ispezionare'}</p><p>Test candidati: ${esc(v.tests.join(', ')||'da definire/verificare')}</p><p>Evidenza dichiarata: ${esc(t.evidenza)}</p></details>`}).join('')||'<p>Nessun risultato.</p>'}for(const id of ['q','gate','status','evidence'])$(id).addEventListener('input',render);render();</script></html>\n'''
def main():
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');a=p.parse_args();d=build()
    outputs={DEV/'FEATURE_REGISTRY.json':json.dumps(d,ensure_ascii=False,indent=2)+'\n',ROOT/'DEVELOPMENT_PROGRESS.html':dashboard(d)}
    for path,content in outputs.items():
        if a.check:
            if not path.is_file() or path.read_text(encoding='utf-8')!=content:raise SystemExit('STALE '+str(path.relative_to(ROOT)))
        else:path.write_text(content,encoding='utf-8')
    print('PASS registry/dashboard',d['counts'])
if __name__=='__main__':main()
