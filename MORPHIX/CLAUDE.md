# MORPHIX — Claude Code

@AGENTS.md


> **Consegna documentale V16:** leggere prima `MANDATO_SVILUPPO.md`. I comandi, le deleghe e i collaudi descritti di seguito sono istruzioni per l’agente ricevente quando autorizzato allo sviluppo, non azioni da eseguire durante la preparazione di questa consegna. Nessuna nuova prova o modifica funzionale V16; stati canonici e risultati storici conservati.

## ECC nel progetto
La configurazione condivisa è `.claude/settings.json`, con il plugin ufficiale `ecc@ecc` a scope progetto. Claude Code gestisce il caricamento nativo: non copiare gli hook, gli agenti o le skill di ECC in altre directory. Prima del primo lavoro verificare che il plugin sia effettivamente caricato e che gli strumenti richiesti siano visibili. Non simulare deleghe. Se non disponibile, dichiarare BLOCCATO per l'integrazione runtime; il workflow locale resta utilizzabile.

Leggere il checkpoint `docs/development/STATE.json` all'inizio (anche dopo compattazione). Il hook SessionStart lo rende disponibile automaticamente quando supportato; in assenza del hook leggerlo direttamente. Per ogni modifica seguire `/morphix-next`, `/morphix-verify`, `/morphix-checkpoint` secondo pertinenza. Le skill di progetto integrano ECC, non lo sostituiscono. Il dettaglio di routing, prove e attivazione è in `docs/development/MASTER_DEVELOPMENT_SYSTEM.md`.

Delegare ad ECC solo il necessario: `ecc:architect` per decisioni kernel/contratti, `ecc:planner` per piano complesso, `ecc:tdd-guide` e `ecc:tdd-workflow` per regressioni, `ecc:code-reviewer` o `ecc:python-reviewer` per revisione, `ecc:security-reviewer` per import/file/API, `ecc:verification-loop` per verifica finale. Usare `ecc:strategic-compact` quando il contesto cresce. Verificare nomi esposti dalla versione installata, non assumere agenti disponibili. L'agente locale `morphix-geometry-auditor` è specializzato nel QA dei solidi, non è un agente ECC.

Prima di /compact, della consegna o di una pausa, registrare checkpoint breve con evidenze, file toccati e prossimo ticket; non chiudere gate automaticamente. Non rileggere l'intero PDF a ogni sessione: consultare soltanto schede e pagine del ticket. Nessuna credenziale, foto privata, transcript o dati personali nel checkpoint. Nessuna installazione globale, push, pubblicazione o migrazione distruttiva non autorizzata.

## Proposte di miglioramento
Durante pianificazione e revisione applicare la regola di innovazione in AGENTS.md. Usare `/morphix-ideas` quando è pertinente elaborare o registrare proposte; ricorrere al planner/architect ECC solo se effettivamente disponibile e utile. Non caricare l'intero registro a ogni sessione. Le proposte non modificano automaticamente la roadmap approvata.


## Prima sessione V12
Usare `/morphix-audit` prima di `/morphix-next`. Se skill non esposta, eseguire direttamente `python scripts/audit_project.py --run-tests`. Leggere solo il report e la scheda del ticket attivo. Non usare il report come prova di collaudo individuale. Ripetere audit dopo cambi ambiente; checkpoint sintetico e nessun avanzamento automatico.

## V13 — Generatori
Seguire AGENTS.md e `docs/specifiche_esecutive/PROCEDURAL_ENGINE.md`. Usare architect/planner ECC, se disponibili, per valutare il contratto condiviso; usare test e review per singolo ticket. Controllare il codice già esistente e documentare le integrazioni, senza riscrivere moduli funzionanti.

## V14 — Navigazione e ripresa
Usare MASTER_INDEX.md, audit e ticket_context; leggere soltanto le schede pertinenti. Prima di ogni implementazione confrontare candidati della mappa e protocollo; nessun PASS per presenza file/simbolo. Aggiornare fonti canoniche, decisioni/limiti, poi rigenerare registry e dashboard. Per la UI rispettare DESIGN_SYSTEM.md: layout e palette non ancora approvati. ECC runtime rimane da verificare.

## V15 — Specialisti di dominio
Verificare runtime tramite /agents e /plugin o strumenti equivalenti; usare `/morphix-specialists` per il routing obbligatorio di AGENTS.md. I file `.claude/agents/morphix-*.md` definiscono 16 specialisti locali, non agenti ECC; invocarli solo se esposti. ECC gestisce la qualità software, i ruoli locali quella di dominio. Non simulare agenti o test fisici. Consultare il catalogo effettivo e fonti ufficiali prima di reinventare algoritmi o strumenti, secondo SPECIALIZED_AGENTS.md.
