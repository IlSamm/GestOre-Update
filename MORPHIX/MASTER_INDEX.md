# MORPHIX V16 — Indice principale

> **Consegna documentale V16:** leggere prima `MANDATO_SVILUPPO.md`. I comandi, le deleghe e i collaudi descritti di seguito sono istruzioni per l’agente ricevente quando autorizzato allo sviluppo, non azioni da eseguire durante la preparazione di questa consegna. Nessuna nuova prova o modifica funzionale V16; stati canonici e risultati storici conservati.

**Entrata unica:** [INIZIA_QUI](INIZIA_QUI.md). Uso personale, locale. Il software è ancora un prototipo; nessun gate approvato. Non occorre avviare l'app per consegnarla a un agente.

## Fonti autorevoli (non duplicare)
| Informazione | Fonte | Regola |
|---|---|---|
| Processo e limiti | [AGENTS](AGENTS.md), [Master Development System](docs/development/MASTER_DEVELOPMENT_SYSTEM.md) | Claude importa AGENTS via [CLAUDE](CLAUDE.md) |
| Ticket attivo | [STATE.json](docs/development/STATE.json) | Checkpoint, non percentuale di completamento |
| Ordine e stati dichiarati | [BACKLOG](docs/specifiche_esecutive/BACKLOG.csv), [piano](PIANO_OPERATIVO.md) | Un ticket alla volta; gate approvati esplicitamente |
| Requisiti | [Schede K/W/I/V/G/E/U/M/X/Q/N/P/R](docs/specifiche_esecutive/SPECIFICHE_V7.md), [PDF cumulativo](docs/MORPHIX_Specifica_Master.pdf) | Chiarimenti approvati più recenti prevalgono solo sulle parti interessate; conflitti da registrare |
| Dettagli | [Passaggi](docs/specifiche_esecutive/TASK_ELEMENTARI.csv), [protocolli](docs/specifiche_esecutive/MATRICE_TEST.csv), [comandi](docs/specifiche_esecutive/CATALOGO_COMANDI.csv), [prerequisiti estensioni](docs/development/IDEAS_IMPLEMENTATION.csv) | Le suite generali non sostituiscono i protocolli |
| Stato osservato | [STATO_REALE](docs/development/STATO_REALE.md), [mappa](docs/development/IMPLEMENTATION_MAP.md), [problemi](docs/development/KNOWN_ISSUES.md) | Codice e prove correnti prevalgono su descrizioni storiche |
| Architettura e UI | [Architettura](docs/ARCHITECTURE.md), [Design system](docs/DESIGN_SYSTEM.md), [motore procedurale](docs/specifiche_esecutive/PROCEDURAL_ENGINE.md) | Target, non implementazione certificata |
| Decisioni e release | [Decisioni](docs/development/DECISIONS.md), [release](docs/development/RELEASE_CHECKLIST.md), [dipendenze](docs/development/DEPENDENCIES.md) | Decisioni aperte non sono approvate |
| Idee | [Registro](docs/development/IDEAS.csv), [processo](docs/development/INNOVATION.md) | Proposte nuove richiedono approvazione |

## Navigazione rapida
- [Dashboard offline](DEVELOPMENT_PROGRESS.html): ricerca per ID, testo, gate, stato e mappatura; snapshot generato dalle fonti, non un secondo backlog.
- [Registro funzionalità](docs/development/FEATURE_REGISTRY.json): tutte le 100 schede, 127 ticket e 123 comandi; 500 passaggi e 100 protocolli collegati.
- [Log consegna V14](docs/development/VERIFICA_V14.txt), [cronologia](docs/development/SESSION_LOG.md), [file modificati](docs/development/FILE_MODIFICATI.md).
- `python scripts/ticket_context.py G0-01` — contesto del ticket; omettere ID per il checkpoint.
- `python scripts/build_registry.py --check` — verifica che registro e dashboard coincidano con le fonti; senza flag rigenera.
- `python scripts/audit_project.py --run-tests` — audit locale con prove generali, candidati codice/test, lacune e prerequisiti; report in `docs/development/local_audit/`.

## PDF cumulativo (268 pagine, immutato V14)
| Pagine | Materiale |
|---|---|
| 1–38 | Specifiche esecutive V7 |
| 39–198 | Materiale V6/G0.2 e antecedente |
| 199–214 | N01–N15, V11 |
| 215–253 | P01–P38, V12 |
| 254–268 | R01–R14, V13 |

Per lo sviluppo quotidiano partire dalle schede Markdown, non leggere il PDF intero. Per il prototipo consultare [README app](app/README.md) e [V8](docs/IMPLEMENTAZIONE_V8.md); per il materiale storico [legacy Clicker](legacy_clicker/README.md). Campioni in `samples/`. I log precedenti rimangono storici.

## V15 — Routing specialistico
- [Sistema specialisti](docs/development/SPECIALIZED_AGENTS.md), [routing dei 127 ticket](docs/development/AGENT_ROUTING.json), [revisore geometrico](.claude/agents/morphix-geometry-auditor.md), [skill](.claude/skills/morphix-specialists/SKILL.md).
- `python scripts/agent_route.py G10-36` (o senza ID per ticket attivo). Registro di pianificazione/review, non evidenza di esecuzione.
- [Verifiche V15](docs/development/VERIFICA_V15.txt).

## V16 — Consegna documentale
- [Mandato di sviluppo](MANDATO_SVILUPPO.md): missione, ordine di lettura, specialisti, ciclo, contratti e condizioni di rilascio.
- [Messaggio iniziale](MESSAGGIO_PER_CLAUDE.md): istruzione pronta per il ricevente.
- [Guida di consegna dei 127 ticket](docs/development/GUIDA_TICKET_V16.md): snapshot V15 derivato, non un secondo registro canonico.
- [Modello rapporto](docs/development/MODELLO_RAPPORTO_TICKET.md): da compilare durante il lavoro, non evidenza di test.
- [Nota di consegna V16](docs/development/VERIFICA_V16.txt): nessuna suite eseguita. I risultati e lo stato precedenti rimangono storici.
