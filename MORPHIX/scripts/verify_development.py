#!/usr/bin/env python3
"""Offline verification of MORPHIX's project-level development config, not Claude runtime."""
import csv
import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs' / 'specifiche_esecutive'


def check(condition, label):
    if not condition:
        raise RuntimeError(label)
    print('PASS', label)


def rows(name):
    with (DOCS / name).open(encoding='utf-8-sig', newline='') as handle:
        return list(csv.DictReader(handle))


def main():
    backlog, tasks, tests, commands = [rows(n) for n in ('BACKLOG.csv', 'TASK_ELEMENTARI.csv', 'MATRICE_TEST.csv', 'CATALOGO_COMANDI.csv')]
    tickets = {r['ticket']: r for r in backlog}
    specs = {r['specifica'] for r in tests}
    test_ids = {r['test'] for r in tests}
    check(len(backlog) == len(tickets) and len(tickets) >= 60, f'{len(backlog)} ticket univoci (baseline 60)')
    check(len(tasks) == len({r['id'] for r in tasks}) and len(tasks) >= 165, f'{len(tasks)} passaggi univoci (baseline 165)')
    check(len(tests) == len(test_ids) and len(tests) >= 33 and len(commands) == len({r['id'] for r in commands}) and len(commands) >= 79, f'{len(tests)} protocolli e {len(commands)} comandi univoci')
    task_ids = {r['id'] for r in tasks}
    test_by_id = {r['test']: r for r in tests}
    check(all(r['spec'] in specs and r['test'] in test_ids and test_by_id[r['test']]['specifica'] == r['spec'] and r['gate'] in test_by_id[r['test']]['gate'].split('/') for r in backlog), 'Tracciabilità ticket -> specifica -> test')
    check(all(r['specifica'] in specs and (r['dipendenza_locale'] in task_ids or r['dipendenza_locale'] == 'Gate e prerequisiti nel piano') for r in tasks), 'Dipendenze elementari risolte')
    with (ROOT/'docs/development/IDEAS.csv').open(encoding='utf-8-sig', newline='') as handle:
        ideas = list(csv.DictReader(handle))
    check(len(ideas) >= 15 and len(ideas) == len({i['id'] for i in ideas}) and all(re.fullmatch(r'IDEA-\d{3,}', i['id']) for i in ideas), 'Registro idee: ID univoci e baseline conservata')
    check(all(i['stato'] in {'PROPOSTA','IN_ANALISI','APPROVATA','RIFIUTATA','RINVIATA','INTEGRATA'} and i['priorita_proposta'] in {'ALTA','MEDIA','BASSA'} and all(i[k].strip() for k in ('titolo','descrizione','accettazione_proposta','origine')) and (i['ticket_correlati']=='DA_ASSEGNARE' or all(t in tickets for t in i['ticket_correlati'].split('/'))) for i in ideas), 'Registro idee: stati, contenuti e riferimenti validi')
    check((ROOT/'docs/development/INNOVATION.md').is_file() and 'INNOVATION.md' in (ROOT/'AGENTS.md').read_text(encoding='utf-8') and 'morphix-ideas' in (ROOT/'CLAUDE.md').read_text(encoding='utf-8'), 'Processo di innovazione integrato nelle istruzioni')
    with (ROOT/'docs/development/IDEAS_IMPLEMENTATION.csv').open(encoding='utf-8-sig',newline='') as handle:
        extensions = list(csv.DictReader(handle))
    check(len(extensions)>=53 and len({x['ticket'] for x in extensions})==len(extensions) and len({x['idea'] for x in extensions})==len(extensions) and {f'IDEA-{i:03}' for i in range(1,16)} <= {x['idea'] for x in extensions}, 'Estensioni V11, V12 e V13 distinte')
    idea_by_id = {i['id']:i for i in ideas}
    order = {r['ticket']:j for j,r in enumerate(backlog)}
    spec_text = (DOCS/'SPECIFICHE_V7.md').read_text(encoding='utf-8')
    check(all(x['idea'] in idea_by_id and idea_by_id[x['idea']]['stato'] in {'APPROVATA','INTEGRATA'} and x['ticket'] in tickets and tickets[x['ticket']]['spec']==x['specifica'] and tickets[x['ticket']]['test']==x['test'] and re.search(r'^### '+x['specifica']+r'\b',spec_text,re.M) and sum(t['specifica']==x['specifica'] for t in tasks)==5 and all(d in order and order[d]<order[x['ticket']] for d in x['prerequisiti'].split('/')) for x in extensions), 'Estensioni: ticket, scheda, test, 5 passaggi e prerequisiti in ordine')
    check(backlog[-1]['ticket']=='G10-12', 'Stabilizzazione dopo le estensioni')
    plan_ids = re.findall(r'^- \[ \] (G(?:10|[0-9])-\d{2})\b', (ROOT/'PIANO_OPERATIVO.md').read_text(encoding='utf-8'), re.M)
    check(plan_ids == list(tickets), 'Ordine piano/backlog identico')
    counts = json.loads((DOCS/'STATISTICHE.json').read_text(encoding='utf-8'))
    check(all(counts[k] == v for k,v in {'ticket':len(backlog),'passaggi':len(tasks),'test':len(tests),'comandi':len(commands),'schede':len(specs)}.items()), 'Statistiche coerenti con registri')
    state = json.loads((ROOT/'docs/development/STATE.json').read_text(encoding='utf-8'))
    check(state['schemaVersion'] == 1 and state['activeTicket'] in tickets and state['status'] in {'OPEN','IN_PROGRESS','BLOCKED','READY_FOR_REVIEW'}, 'Checkpoint coerente con ticket e stato')
    check(tickets[state['activeTicket']]['stato'] not in {'CHIUSO','COMPLETATO','VALIDATO'}, 'Ticket attivo non chiuso')
    check(all(isinstance(state[k], str) and 0 < len(state[k]) <= 2000 for k in ('lastResult','nextAction','blocker','evidence')), 'Checkpoint con campi limitati')
    gates = state['approvedGates']
    check(isinstance(gates, list) and gates == [f'G{i}' for i in range(len(gates))] and len(gates) <= 11, 'Gate approvati in ordine, non inferiti dal test')
    cfg = json.loads((ROOT/'.claude/settings.json').read_text(encoding='utf-8'))
    check(cfg['extraKnownMarketplaces']['ecc']['source'] == {'source':'github','repo':'affaan-m/ECC'} and cfg['enabledPlugins'] == {'ecc@ecc': True}, 'Marketplace ufficiale e identificatore plugin')
    check(cfg['env']['ECC_HOOK_PROFILE'] in {'minimal','standard','strict'} and 0 < int(cfg['env']['ECC_SESSION_START_MAX_CHARS']) <= 8000, 'Profilo e cap ECC')
    check('permissions' not in cfg and 'mcpServers' not in cfg, 'Nessuna auto-approvazione permessi o MCP aggiunto')
    check(set(cfg['hooks']) == {'SessionStart'} and len(cfg['hooks']['SessionStart']) == 1, 'Un hook locale, nessuna copia hook ECC')
    handler = cfg['hooks']['SessionStart'][0]['hooks'][0]
    check(handler['type'] == 'command' and handler['command'] == 'node "${CLAUDE_PROJECT_DIR}/.claude/hooks/session-start.cjs"' and handler['timeout'] <= 10, 'Riferimento hook valido')
    check('@AGENTS.md' in (ROOT/'CLAUDE.md').read_text(encoding='utf-8'), 'Claude importa le regole comuni')
    skill_paths = sorted((ROOT/'.claude/skills').glob('*/SKILL.md'))
    check({p.parent.name for p in skill_paths} >= {'morphix-next','morphix-verify','morphix-checkpoint','morphix-ideas','morphix-audit'} and all(re.search(r'^name: '+re.escape(p.parent.name)+r'$',p.read_text(encoding='utf-8'), re.M) and re.search(r'^description: .+',p.read_text(encoding='utf-8'),re.M) for p in skill_paths), 'Skill locali obbligatorie con frontmatter coerente')
    check('name: morphix-geometry-auditor\n' in (ROOT/'.claude/agents/morphix-geometry-auditor.md').read_text(encoding='utf-8'), 'Agente QA geometrico locale')
    for p in (ROOT/'.claude/rules').glob('*.md'):
        check(p.read_text(encoding='utf-8').startswith('---\npaths:\n'), f'Regola contestuale {p.name}')
    node = shutil.which('node')
    if not node:
        raise RuntimeError('BLOCCATO: Node non disponibile; hook non verificato')
    hook = ROOT/'.claude/hooks/session-start.cjs'
    subprocess.run([node,'--check',str(hook)],check=True)
    def invoke(path):
        out = subprocess.run([node,str(path)], input='{"hook_event_name":"SessionStart","source":"compact"}', text=True, capture_output=True, check=True, timeout=5)
        output = json.loads(out.stdout)['hookSpecificOutput']
        if output['hookEventName'] != 'SessionStart':
            raise RuntimeError('Hook event errato')
        return output['additionalContext']
    result = invoke(hook)
    check(state['activeTicket'] in result and len(result) < 1800, 'Hook checkpoint reale eseguito, contesto limitato')
    with tempfile.TemporaryDirectory(prefix='morphix test ') as d:
        root = Path(d)
        fake = root/'.claude/hooks/session-start.cjs'; fake.parent.mkdir(parents=True); shutil.copyfile(hook,fake)
        st = root/'docs/development/STATE.json'; st.parent.mkdir(parents=True)
        check('non valido' in invoke(fake), 'Hook fallback checkpoint assente')
        st.write_text('{broken'); check('non valido' in invoke(fake), 'Hook fallback JSON errato')
        st.write_text('x'*12001); check('non valido' in invoke(fake), 'Hook rifiuta checkpoint sovradimensionato')
        st.write_text(json.dumps({**state,'activeTicket':'INVALID'})); check('non valido' in invoke(fake), 'Hook rifiuta ID invalido')
        st.write_text(json.dumps(state)); check(state['activeTicket'] in invoke(fake), 'Hook eseguito da percorso con spazi')
    if shutil.which('claude'):
        print('INFO: CLI Claude rilevata; effettuare verifica runtime /plugin, /agents, /hooks, /doctor nel client autorizzato.')
    else:
        print('NOT_RUN: Claude Code non installato nel PATH; attivazione ECC e skill/agent runtime non provati.')
    subprocess.run([__import__('sys').executable, str(ROOT/'scripts/build_registry.py'), '--check'],check=True)
    subprocess.run([__import__('sys').executable, str(ROOT/'scripts/test_agent_routing.py')],check=True)
    print('VERIFICA CONFIGURAZIONE LOCALE COMPLETATA; non è un test del plugin installato.')


if __name__ == '__main__':
    main()
