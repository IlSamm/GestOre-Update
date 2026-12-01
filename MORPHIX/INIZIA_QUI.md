# MORPHIX V16 — Inizia qui

> **Consegna documentale V16:** leggere prima `MANDATO_SVILUPPO.md`. I comandi, le deleghe e i collaudi descritti di seguito sono istruzioni per l’agente ricevente quando autorizzato allo sviluppo, non azioni da eseguire durante la preparazione di questa consegna. Nessuna nuova prova o modifica funzionale V16; stati canonici e risultati storici conservati.

**Unico progetto cumulativo, uso personale, software in sviluppo.** Nessun gate approvato. Non serve avviare l’app per consegnarla a Claude Code/Codex. Il master PDF di 268 pagine è conservato senza modifiche.

## Prima sessione dell’agente
1. Aprire la radice MORPHIX, leggere [AGENTS.md](AGENTS.md) e, per Claude, [CLAUDE.md](CLAUDE.md).
2. Consultare [MASTER_INDEX.md](MASTER_INDEX.md) e il checkpoint [STATE.json](docs/development/STATE.json). Ticket attivo G0-01.
3. Verificare dipendenze in ambiente virtuale, fiducia nella cartella e runtime ECC se disponibile. Eseguire `python scripts/audit_project.py --run-tests` e leggere `docs/development/local_audit/REPORT.json`.
4. Eseguire `python scripts/ticket_context.py` e verificare i candidati sorgente/test. Leggere soltanto la scheda pertinente; confronto tra requisito e codice reale, non riscrivere ciò che funziona.
5. Procedere in ordine secondo [PIANO_OPERATIVO.md](PIANO_OPERATIVO.md), test mirati, revisione e checkpoint; nessuna chiusura automatica. Rigenerare il registro con `python scripts/build_registry.py` dopo modifiche canoniche.

## Consultazione
Aprire [DEVELOPMENT_PROGRESS.html](DEVELOPMENT_PROGRESS.html) direttamente nel browser (offline) per ricerca e filtri. È uno snapshot generato, non un editor di stato. Fonti di verità e tutti i collegamenti sono nell’indice principale. [Stato reale](docs/development/STATO_REALE.md), [limiti](docs/development/KNOWN_ISSUES.md), [architettura target](docs/ARCHITECTURE.md), [design system](docs/DESIGN_SYSTEM.md). La grafica finale non è approvata. Le 100 schede non equivalgono a 100 funzioni operative.

## Avvio facoltativo dei prototipi
Python 3.11+; installazione dipendenze richiede rete e ambiente isolato. macOS/Linux:
```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python verifica.py
.venv/bin/python avvia.py
```
Windows PowerShell:
```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe verifica.py
.\.venv\Scripts\python.exe avvia.py
```
Aprire http://127.0.0.1:8000, non esporre il server in rete. `--port 8001` cambia porta; `--legacy-clicker --port 8001` avvia il prototipo storico separato. I comandi non certificano compatibilità Mac/Windows. Prove pratiche e istruzioni storiche: [archivio V8–V13](docs/development/CONSEGNE_V8_V13.md).

## V15 — Specialisti 3D
Prima del lavoro verificare il catalogo effettivo di Claude/Codex ed ECC. Leggere [sistema specialisti](docs/development/SPECIALIZED_AGENTS.md); usare `python scripts/agent_route.py` e `/morphix-specialists` per pianificazione e revisione del ticket. Le definizioni locali sono già incluse; la loro invocazione effettiva deve essere provata nel client. Non installare agenti esterni senza autorizzazione.

## V16 — Prima di consegnare l'archivio
Non avviare nulla: l'utente deve solo consegnare il progetto all'agente ricevente. Leggere [Mandato](MANDATO_SVILUPPO.md), [messaggio iniziale](MESSAGGIO_PER_CLAUDE.md), [guida dettagliata dei ticket](docs/development/GUIDA_TICKET_V16.md) e [modello rapporto](docs/development/MODELLO_RAPPORTO_TICKET.md). I comandi delle sezioni precedenti restano disponibili esclusivamente per il ricevente durante lo sviluppo autorizzato.
