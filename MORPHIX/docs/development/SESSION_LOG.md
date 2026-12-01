# MORPHIX — Registro persistente

## V9 — Preparazione progetto ed ECC
- Modifica: regole condivise consolidate, nuovo CLAUDE.md, configurazione plugin nativa ECC, hook di ripresa in sola lettura, tre skill di progetto, revisore geometrico, verifica della tracciabilità. Correzioni del codice V8+ conservate e testate.
- Risultati locali: leggere `VERIFICA_V9.txt`. Nessun gate approvato. Il repository estratto non conteneva configurazioni Claude preesistenti; nessuna modifica a impostazioni globali.
- Limiti: download ECC/Claude Code non disponibile nell'ambiente, runtime non collaudato; test GPU, slicer, stampa fisica e piattaforme esterne NOT_RUN. Prompt master esterno non presente integralmente.
- Prossimo ticket: G0-01, poi G0-02; non aprire altri generatori prima dell'approvazione G0.

## Modello di checkpoint successivo
Data/versione | ticket | file modificati | comandi e ambiente | esiti e log | revisione e criticità | blocchi | prossimo passo | approvazione (se esplicita).

## V10 — Innovazione continua
- Aggiunti 15 suggerimenti IDEA-001–IDEA-015, regole di valutazione e skill morphix-ideas. Nessuna proposta approvata automaticamente; nessuna modifica al codice app o al ticket attivo.
- Evidenza: `VERIFICA_V10.txt`. Stato e prossimo passo G0-01 invariati; limiti ECC, GPU, slicer e prove fisiche invariati.

## V11 — Inclusione delle idee ChatGPT
- Richiesta utente: aggiungere anche le 15 proposte precedenti. Pianificate con schede, test e dipendenze; nessuna implementazione dichiarata.
- Ticket attivo G0-01 invariato. Verifiche documentali e di configurazione in `VERIFICA_V11.txt`.


## V12 — Estensioni e audit
Richiesta utente: integrare tutte le proposte e far verificare a Claude il progetto. Aggiunti P01–P38, audit e skill, backend piatto rettangolare AABB con test; nessun gate chiuso. Prossimo ticket G0-01; leggere VERIFICA_V12.txt.

## V13
Aggiunte 14 specifiche, mapping dei generatori, contratto procedurale e primitive terrain_solid con test. Nessun gate chiuso; riprendere G0-01 dopo audit.

## V14
Revisione organizzativa richiesta dall’utente. Indice, fonti canoniche, architettura target, registro derivato, mappa codice/test, decisioni, limiti, release checklist, design system non definitivo, snapshot dipendenze e dashboard offline. Audit più dettagliato; nessun avanzamento funzionale o gate approvato. G0-01 invariato. Evidenza: VERIFICA_V14.txt.

## V15 — Specialisti 3D
Aggiunti 15 ruoli read-only, routing 127 ticket, skill e CLI. Integrate istruzioni ECC/Claude e comuni. Nessun ticket di prodotto chiuso. Esiti e limiti in VERIFICA_V15.txt.

## V16 — Preparazione documentale
Richiesta utente: scrivere dettagliatamente tutto ciò che il ricevente deve fare, senza eseguire i test o gli agenti durante la preparazione. Aggiunti mandato, guida di consegna derivata, modello di rapporto e messaggio iniziale; aggiornati i punti di ingresso e le istruzioni. Nessun ticket, stato o risultato modificato; G0-01 invariato. Vedere VERIFICA_V16.txt.

## V17 — Sviluppo effettivo (2026-12-01, Claude Code cloud, Linux x86_64, Python 3.13.18)
ECC 2.2.3 verificato attivo come plugin di organizzazione (72 agenti, 328 skill, hook GateGuard/StrategicCompact operativi); `ecc@ecc` a scope progetto non duplicato perché la radice della sessione è il repository GestOre-Update. Specialisti locali invocati tramite subagent con la loro definizione (PLAN computational-geometry-engineer, REVIEW geometry-auditor) ed ECC `python-reviewer`: tutti i finding (F1–F7, prestazioni, falsi negativi) corretti con test di regressione.
Implementato: `forma/kernel.py`, estensione K02 di `geometry_qa.py`, `forma/golden.py`, `forma/project.py`, `forma/recipes.py`, server con job/progetti, `web/workspace.js`; benchmark, corpus, CI multi-OS. Difetti reali trovati e corretti: perdita di volume della sfera (0,33%), tangenze tra vertici accettate, soglia di sovrapposizione assoluta, pinzature del giroide su piani di simmetria, isole flottanti, gioco del coperchio misurato sul piano sbagliato. Esiti dettagliati in VERIFICA_V17.txt. Nessun gate chiuso.
