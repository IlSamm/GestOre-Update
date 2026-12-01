# Archivio storico di INIZIA_QUI fino a V13

Non usare come guida corrente; conservato per tracciabilità.

## Novità V8 (prototipo conservato)
Avvia `avvia.py` per il nuovo Personal Workshop (cinque generatori, immagini multiple, export su revisione). Leggi prima `docs/IMPLEMENTAZIONE_V8.md` per funzionalità, verifiche e limiti reali. Il PDF master V7 è conservato. Il vecchio Image Lab è accessibile da `legacy.html`.

## 1. Ordine di lettura e lavoro
1. Leggere questo file.
2. Aprire `PIANO_OPERATIVO.md`: tutti i gate G0–G10 e relativi criteri di uscita.
3. Aprire `docs/MORPHIX_Specifica_Master.pdf`: specifiche dettagliate, formule, test, tracciabilità, editor e risultati G0.2. Prime 38 pagine: specifiche esecutive V7 e indice; seguono integralmente le 160 pagine V6/G0.2.
4. Leggere `docs/specifiche_esecutive/SPECIFICHE_V7.md` e le tabelle operative (BACKLOG, TASK_ELEMENTARI, MATRICE_TEST, CATALOGO_COMANDI). Leggere `AGENTS.md` prima di aprire il progetto in Codex.
5. Eseguire i test. Consultare `docs/VERIFICA_PACCHETTO.txt` per i risultati della consegna.
6. Lavorare esclusivamente sul primo ticket aperto nel piano. Non confondere i prototipi con la versione finale.

## 2. Installazione locale
Estrarre lo ZIP in una cartella e aprire il terminale nella cartella MORPHIX. Richiede Python 3.11+; l'installazione delle dipendenze richiede Internet, l'uso dei prototipi no. Non è un installer nativo.

### macOS / Linux
```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python verifica.py
.venv/bin/python avvia.py
```

### Windows PowerShell
```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe verifica.py
.\.venv\Scripts\python.exe avvia.py
```

Aprire http://127.0.0.1:8000 (Personal Workshop V8). Per cambiare porta: aggiungere `--port 8001`. Terminare con Ctrl+C. Per il vecchio Clicker: aggiungere `--legacy-clicker --port 8001` al comando avvia.py; non pubblicare in rete. Se mancano dipendenze, installarle nel medesimo ambiente virtuale. Non sono state collaudate le installazioni su macOS/Windows: i comandi sono istruzioni, non una certificazione.

## 3. Prova pratica iniziale
1. Nell'Image Lab caricare `app/web/example.png`, impostare le dimensioni e generare.
2. Modificare i colori, rigenerare ed esportare STL e 3MF.
3. Aprire in Bambu Studio, controllare dimensioni, componenti, colori, errori e slicing. Non procedere alla stampa in presenza di errori.
4. Aprire i campioni in `samples/stl/`, iniziare da quadrato, foro, cerchi. Misurare con calibro dopo stampa. Annotare stampante, ugello, materiale, profilo, orientamento, misure, foto e risultato.
5. Non approvare meccanismi Clicker o Flexi senza misurazione dei componenti e prove dedicate. Il campione legacy non è un meccanismo certificato.

## 4. Struttura
- `app/`: Personal Workshop V8+V9, Image Lab storico, server, geometria, UI sperimentale e test.
- `legacy_clicker/`: Clicker 0.1 isolato (sorgente storico con motore precedente, non usare come base attiva).
- `docs/`: specifica master, screenshot di riferimento (ispirazione, non da copiare), log della verifica.
- `samples/`: STL, esempio 3MF legacy; altri esempi in `app/examples/`.
- `PIANO_OPERATIVO.md`: sequenza dei lavori, criteri e stato.
- `verifica.py`: riesegue suite e test API, controlla i 14 STL.
- `avvia.py`: avvio locale del prototipo selezionato.
- `MANIFEST.sha256`: elenco impronte dei file della consegna; non include sé stesso.

## 5. Stato effettivo
La fonte corrente è `docs/development/STATO_REALE.md`. Il Personal Workshop V8+ supporta fino a 20 immagini e cinque generatori sperimentali. Il vecchio Image Lab a 256 px è conservato separatamente nell'app. Nessun gate è stato approvato: mancano kernel definitivo, SVG/HEIC, vettori precisi, CAD avanzato, collaudi GPU, Bambu Studio, AMS e stampa fisica. Le prove V9 sono in `docs/development/VERIFICA_V9.txt`. Non confondere configurazione ECC valida localmente con plugin effettivamente attivo.

## 6. Consegne future
Un unico ZIP cumulativo aggiornato, con gli stessi percorsi principali. Prima di sostituirlo conservare i progetti personali e, se utile, la precedente versione locale. Non distribuire correzioni e rapporti come consegne scollegate. Aggiornare la specifica master e il piano, i test, i campioni e il manifest.

## Revisione V7 — Specifiche esecutive
La revisione storica V7 contiene 198 pagine (38 nuove + 160 precedenti), conservate nel master V11. Le schede V7 sono disponibili anche in `docs/specifiche_esecutive/SPECIFICHE_V7.md`. `BACKLOG.csv` collega i 60 ticket G0–G10 ai test; `TASK_ELEMENTARI.csv` contiene 165 passaggi; `CATALOGO_COMANDI.csv` documenta 79 comandi; `MATRICE_TEST.csv` contiene 33 protocolli ancora da eseguire. Il JSON Schema è un contratto proposto, non l’API attiva. G0.2 è la base storica; il sorgente attivo include V8 e V9. Nessun gate è stato chiuso. In caso di conflitto V7 prevale, poi G0.2/V6 e fonti precedenti. Tutti i nuovi PASS richiedono evidenza.

## V10 — Idee e perfezionamenti
Il registro `docs/development/IDEAS.csv` contiene 15 proposte iniziali con priorità, riferimenti ai ticket e criteri di accettazione proposti. `docs/development/INNOVATION.md` disciplina come Claude/Codex possono suggerire e registrare ulteriori idee. Storicamente erano proposte; in V11 le 15 idee sono incluse nel piano come requisiti pianificati. Il codice applicativo e le 198 pagine originarie sono conservati.

## V11 — Estensioni integrate
Nella V11 il master aveva 214 pagine (198 storiche + 16 nuove). Le schede N01–N15 sono in `docs/specifiche_esecutive/SPECIFICHE_V7.md`, collegate a 15 nuovi ticket e test. Totali: 75 ticket, 240 passaggi, 48 protocolli e 79 comandi baseline. `python scripts/ticket_context.py ID` recupera anche le dipendenze delle estensioni. G0-01 resta attivo. Nessuna nuova funzione implementata in V11.


## V12 — Consegna a Claude/Codex
Tutte le proposte della V11 e della successiva revisione sono nel piano: 113 ticket, 430 passaggi, 86 protocolli e 109 comandi. Non devi avviare MORPHIX per consegnarlo. Dall’ambiente agente: `python scripts/audit_project.py --run-tests` (dopo dipendenze in ambiente virtuale), poi leggere il report locale e `python scripts/ticket_context.py`. Il report non modifica backlog o checkpoint. Nuovo backend sperimentale `app/forma/print_layout.py` per piatto rettangolare e disposizione AABB; non collegato alla UI o slicer. Verificare prima di completare il relativo gate.

## V13 — Consegna corrente
268 pagine, 127 ticket, 500 passaggi, 100 protocolli e 123 comandi. Specifiche R01–R14 e registro canonico `docs/specifiche_esecutive/PROCEDURAL_ENGINE.md`. Nuovo backend heightfield sperimentale, nessuna nuova UI. Eseguire audit, poi G0-01; tutte le estensioni richiedono collaudo. Non serve avviare l’app per consegnare a Claude/Codex.
