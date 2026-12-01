# V9 — inventario delle modifiche

Tutti i 94 file di partenza sono ancora presenti; PDF master identico byte per byte. Nessun file eliminato. Il manifest viene rigenerato. Le modifiche al codice attivo sono circoscritte a QA 3MF, validazione input e revisioni UI.

## File aggiornati
- `AGENTS.md`
- `INIZIA_QUI.md`
- `PIANO_OPERATIVO.md`
- `app/AGENTS.md`
- `app/README.md`
- `app/forma/image_lab.py`
- `app/forma/studio.py`
- `app/web/app.js`
- `app/web/index.html`
- `docs/IMPLEMENTAZIONE_V8.md`
- `docs/specifiche_esecutive/BACKLOG.csv`
- `legacy_clicker/AGENTS.md`
- `MANIFEST.sha256`

## File aggiunti
- `.claude/agents/morphix-geometry-auditor.md`
- `.claude/hooks/session-start.cjs`
- `.claude/rules/editor.md`
- `.claude/rules/geometry.md`
- `.claude/settings.json`
- `.claude/skills/morphix-checkpoint/SKILL.md`
- `.claude/skills/morphix-next/SKILL.md`
- `.claude/skills/morphix-verify/SKILL.md`
- `.github/workflows/verification.yml`
- `.gitignore`
- `CLAUDE.md`
- `app/forma/export_qa.py`
- `app/tests/test_export_qa.py`
- `docs/development/MASTER_DEVELOPMENT_SYSTEM.md`
- `docs/development/SESSION_LOG.md`
- `docs/development/STATE.json`
- `docs/development/STATO_REALE.md`
- `docs/development/TEST_BROWSER_V9.py`
- `docs/development/VERIFICA_V9.txt`
- `scripts/ticket_context.py`
- `scripts/verify_development.py`
- `docs/development/FILE_MODIFICATI.md`

## Limiti
ECC nativo dichiarato in configurazione progetto; nessuna copia del plugin incorporata, nessuna installazione globale. Test locale della configurazione e hook eseguito; test nel client Claude Code ancora necessario. Consultare STATO_REALE.md e VERIFICA_V9.txt.

## V10 — Registro idee e integrazione
Nuovi: `docs/development/IDEAS.csv`, `docs/development/INNOVATION.md`, `.claude/skills/morphix-ideas/SKILL.md`, `docs/development/VERIFICA_V10.txt`. Aggiornati: AGENTS.md, CLAUDE.md, INIZIA_QUI.md, PIANO_OPERATIVO.md, skill morphix-next, MASTER_DEVELOPMENT_SYSTEM.md, STATO_REALE.md, SESSION_LOG.md, FILE_MODIFICATI.md, scripts/verify_development.py, MANIFEST.sha256. Nessun codice applicativo modificato e nessun file precedente eliminato.

## V11
Nuovi: `IDEAS_IMPLEMENTATION.csv`, `VERIFICA_V11.txt`. Aggiornati: PDF master (appendice), SPECIFICHE_V7.md, BACKLOG.csv, TASK_ELEMENTARI.csv, MATRICE_TEST.csv, STATISTICHE.json, IDEAS.csv, INNOVATION.md, PIANO_OPERATIVO.md, INIZIA_QUI.md, AGENTS.md, MASTER_DEVELOPMENT_SYSTEM.md, STATO_REALE.md, SESSION_LOG.md, ticket_context.py, verify_development.py, MANIFEST.sha256. Nessuna modifica a `app/`, `legacy_clicker/`, campioni o configurazione ECC.


## V12
Nuovi: `app/forma/print_layout.py`, `app/tests/test_print_layout.py`, `scripts/audit_project.py`, `.claude/skills/morphix-audit/SKILL.md`, `docs/development/VERIFICA_V12.txt`. Aggiornati: AGENTS, CLAUDE, INIZIA_QUI, PIANO_OPERATIVO, tutte le tabelle operative, SPECIFICHE_V7, master PDF, IDEAS, IDEAS_IMPLEMENTATION, INNOVATION, MASTER_DEVELOPMENT_SYSTEM, STATO_REALE, STATE, SESSION_LOG, skill morphix-next, verify_development e manifest. Nessun file precedente eliminato. Configurazione ECC nativa invariata.

## V13
Nuovi: app/forma/procedural.py, app/tests/test_procedural.py, docs/specifiche_esecutive/PROCEDURAL_ENGINE.md, docs/development/VERIFICA_V13.txt. Aggiornati: PDF master, registri CSV/JSON, PIANO_OPERATIVO.md, INIZIA_QUI.md, AGENTS.md, CLAUDE.md, documenti sviluppo, STATE.json e manifest. Nessun nuovo controllo UI.

## V14
Nuovi: MASTER_INDEX.md, DEVELOPMENT_PROGRESS.html, docs/ARCHITECTURE.md, docs/DESIGN_SYSTEM.md, docs/development/{CONSEGNE_V8_V13.md,FEATURE_REGISTRY.json,IMPLEMENTATION_EVIDENCE.json,IMPLEMENTATION_MAP.md,DECISIONS.md,KNOWN_ISSUES.md,RELEASE_CHECKLIST.md,DEPENDENCIES.md,DEPENDENCIES.observed.json,VERIFICA_V14.txt}, scripts/build_registry.py, scripts/test_organization.py. Aggiornati: INIZIA_QUI, AGENTS, CLAUDE, PIANO_OPERATIVO, STATE, STATO_REALE, MASTER_DEVELOPMENT_SYSTEM, SESSION_LOG, FILE_MODIFICATI, skill audit, scripts/audit_project.py, ticket_context.py, verify_development.py, CI e manifest. Nessun file precedente eliminato; app, legacy, campioni e PDF immutati.

## V15
Aggiunti 15 `.claude/agents/morphix-*.md`, skill morphix-specialists, SPECIALIZED_AGENTS.md, AGENT_ROUTING.json, scripts/agent_route.py, scripts/test_agent_routing.py, VERIFICA_V15.txt. Aggiornati AGENTS, CLAUDE, INIZIA_QUI, MASTER_INDEX, tre skill, Master Development System, STATO_REALE, DECISIONS, STATE, SESSION_LOG, FILE_MODIFICATI, ticket_context, verify_development, manifest. Sorgenti app/legacy, campioni, PDF, backlog e configurazione ECC invariati.

## V16
Aggiunti: MANDATO_SVILUPPO.md, MESSAGGIO_PER_CLAUDE.md, docs/development/GUIDA_TICKET_V16.md, MODELLO_RAPPORTO_TICKET.md e VERIFICA_V16.txt. Aggiornati: INIZIA_QUI.md, AGENTS.md, CLAUDE.md, MASTER_INDEX.md, PIANO_OPERATIVO.md, MASTER_DEVELOPMENT_SYSTEM.md, STATO_REALE.md, SESSION_LOG.md, FILE_MODIFICATI.md e MANIFEST.sha256. Nessun file eliminato. Codice, test, configurazione ECC, subagent, registri, PDF e campioni conservati. Nessuna suite eseguita.
