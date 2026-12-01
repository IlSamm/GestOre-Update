# MORPHIX V16 — Guida dettagliata di consegna dei 127 ticket

**Solo documentazione.** Snapshot di orientamento ricavato dai registri V15; non sostituisce BACKLOG.csv, SPECIFICHE_V7.md, TASK_ELEMENTARI.csv, MATRICE_TEST.csv, PIANO_OPERATIVO.md e AGENT_ROUTING.json. Non eseguire nulla per il solo fatto di leggere la guida. Quando l’utente affida lo sviluppo a Claude/Codex, consultare il mandato e le fonti correnti. Le schede condivise coprono più ticket: il protocollo completo si applica alla scheda, non può essere dichiarato superato per ogni ticket senza prova. I candidati a codice/test non dimostrano implementazione. Nessun nuovo esito V16.

## Indice per gate

- G0 — 9 ticket: [G0-01](#g0-01), [G0-02](#g0-02), [G0-03](#g0-03), [G0-04](#g0-04), [G0-05](#g0-05), [G0-06](#g0-06), [G0-07](#g0-07), [G0-08](#g0-08), [G0-09](#g0-09)
- G1 — 7 ticket: [G1-01](#g1-01), [G1-02](#g1-02), [G1-03](#g1-03), [G1-04](#g1-04), [G1-05](#g1-05), [G1-06](#g1-06), [G1-07](#g1-07)
- G2 — 5 ticket: [G2-01](#g2-01), [G2-02](#g2-02), [G2-03](#g2-03), [G2-04](#g2-04), [G2-05](#g2-05)
- G3 — 4 ticket: [G3-01](#g3-01), [G3-02](#g3-02), [G3-03](#g3-03), [G3-04](#g3-04)
- G4 — 4 ticket: [G4-01](#g4-01), [G4-02](#g4-02), [G4-03](#g4-03), [G4-04](#g4-04)
- G5 — 5 ticket: [G5-01](#g5-01), [G5-02](#g5-02), [G5-03](#g5-03), [G5-04](#g5-04), [G5-05](#g5-05)
- G6 — 14 ticket: [G6-01](#g6-01), [G6-02](#g6-02), [G6-03](#g6-03), [G6-04](#g6-04), [G6-05](#g6-05), [G6-06](#g6-06), [G6-07](#g6-07), [G6-08](#g6-08), [G6-09](#g6-09), [G6-10](#g6-10), [G6-11](#g6-11), [G6-12](#g6-12), [G6-13](#g6-13), [G6-14](#g6-14)
- G7 — 23 ticket: [G7-01](#g7-01), [G7-02](#g7-02), [G7-03](#g7-03), [G7-04](#g7-04), [G7-05](#g7-05), [G7-06](#g7-06), [G7-07](#g7-07), [G7-08](#g7-08), [G7-09](#g7-09), [G7-10](#g7-10), [G7-11](#g7-11), [G7-12](#g7-12), [G7-13](#g7-13), [G7-14](#g7-14), [G7-15](#g7-15), [G7-16](#g7-16), [G7-17](#g7-17), [G7-18](#g7-18), [G7-19](#g7-19), [G7-20](#g7-20), [G7-21](#g7-21), [G7-22](#g7-22), [G7-23](#g7-23)
- G8 — 5 ticket: [G8-01](#g8-01), [G8-02](#g8-02), [G8-03](#g8-03), [G8-04](#g8-04), [G8-05](#g8-05)
- G9 — 7 ticket: [G9-01](#g9-01), [G9-02](#g9-02), [G9-03](#g9-03), [G9-04](#g9-04), [G9-05](#g9-05), [G9-06](#g9-06), [G9-07](#g9-07)
- G10 — 44 ticket: [G10-01](#g10-01), [G10-02](#g10-02), [G10-03](#g10-03), [G10-04](#g10-04), [G10-05](#g10-05), [G10-06](#g10-06), [G10-07](#g10-07), [G10-08](#g10-08), [G10-09](#g10-09), [G10-10](#g10-10), [G10-11](#g10-11), [G10-13](#g10-13), [G10-14](#g10-14), [G10-15](#g10-15), [G10-16](#g10-16), [G10-17](#g10-17), [G10-20](#g10-20), [G10-19](#g10-19), [G10-21](#g10-21), [G10-22](#g10-22), [G10-18](#g10-18), [G10-23](#g10-23), [G10-24](#g10-24), [G10-25](#g10-25), [G10-26](#g10-26), [G10-27](#g10-27), [G10-28](#g10-28), [G10-29](#g10-29), [G10-30](#g10-30), [G10-31](#g10-31), [G10-32](#g10-32), [G10-33](#g10-33), [G10-34](#g10-34), [G10-35](#g10-35), [G10-36](#g10-36), [G10-37](#g10-37), [G10-38](#g10-38), [G10-39](#g10-39), [G10-40](#g10-40), [G10-41](#g10-41), [G10-42](#g10-42), [G10-43](#g10-43), [G10-44](#g10-44), [G10-12](#g10-12)

## Istruzioni comuni per ogni voce

Prima del codice, leggere la scheda integrale in `docs/specifiche_esecutive/SPECIFICHE_V7.md`, il gate nel piano e i prerequisiti correnti. Individuare i passaggi pertinenti a questo ticket; quando più ticket condividono la scheda, coordinare il completamento del protocollo e non duplicare il lavoro. Il ricevente deve esaminare i candidati, identificare gap e sviluppare solo quanto necessario, consultare PLAN/REVIEW e compilare MODELLO_RAPPORTO_TICKET.md con prove reali. I nomi senza prefisso nelle note tecniche non sono installazioni garantite.

## G0-01

**Gate:** G0 · **Scheda:** K01 — Riproduzione e scelta del kernel (G0) · **Protocollo:** T-K01

**Obiettivo canonico:** Riprodurre suite G0.2 su Mac e PC con versioni annotate; congelare dipendenze compatibili.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** IN CORSO; Suite locale V9 rieseguita; Mac/Windows e lock multipiattaforma ancora da collaudare. docs/development/VERIFICA_V9.txt. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-performance-engineer.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `K01.01` — Eseguire verifica.py in ambiente pulito e registrare versioni e tempi. Dipendenza locale: Gate e prerequisiti nel piano.
- `K01.02` — Implementare adapter headless createPrimitive, extrude, boolean, transform, tessellate, validate senza dipendere dal renderer. Dipendenza locale: K01.01.
- `K01.03` — Confrontare risultati sui 12 profili e tre solidi analitici, ripetere a scale 0,1× e 10×. Dipendenza locale: K01.02.
- `K01.04` — Misurare 20 job per fixture e RAM di picco; scegliere kernel con ADR, non in base alla sola velocità. Dipendenza locale: K01.03.
- `K01.05` — Integrare adapter mantenendo i 26 test attuali; fallimento conserva il backend di riferimento e blocca G0. Dipendenza locale: K01.04.

**Prova richiesta dal protocollo T-K01:** Cubi 10 mm sovrapposti di 5 mm su X: unione 1500, differenza 500, intersezione 500 mm³; tolleranza max(0,01 mm³; 0,1%). Confrontare bounds ±0,05 mm; test trasformazioni e cavità.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili ed estrusioni; kernel generale e curve esatte non dimostrati.

Candidati sorgente da ispezionare: `app/forma/engine.py:layered`; `app/forma/engine.py:circle`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G0-02

**Gate:** G0 · **Scheda:** K01 — Riproduzione e scelta del kernel (G0) · **Protocollo:** T-K01

**Obiettivo canonico:** Spike Manifold: installare versione fissata, adattatore con interfaccia input/output in mm, provare cubi/sfere/estrusioni.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `K01.01` — Eseguire verifica.py in ambiente pulito e registrare versioni e tempi. Dipendenza locale: Gate e prerequisiti nel piano.
- `K01.02` — Implementare adapter headless createPrimitive, extrude, boolean, transform, tessellate, validate senza dipendere dal renderer. Dipendenza locale: K01.01.
- `K01.03` — Confrontare risultati sui 12 profili e tre solidi analitici, ripetere a scale 0,1× e 10×. Dipendenza locale: K01.02.
- `K01.04` — Misurare 20 job per fixture e RAM di picco; scegliere kernel con ADR, non in base alla sola velocità. Dipendenza locale: K01.03.
- `K01.05` — Integrare adapter mantenendo i 26 test attuali; fallimento conserva il backend di riferimento e blocca G0. Dipendenza locale: K01.04.

**Prova richiesta dal protocollo T-K01:** Cubi 10 mm sovrapposti di 5 mm su X: unione 1500, differenza 500, intersezione 500 mm³; tolleranza max(0,01 mm³; 0,1%). Confrontare bounds ±0,05 mm; test trasformazioni e cavità.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili ed estrusioni; kernel generale e curve esatte non dimostrati.

Candidati sorgente da ispezionare: `app/forma/engine.py:layered`; `app/forma/engine.py:circle`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G0-03

**Gate:** G0 · **Scheda:** K01 — Riproduzione e scelta del kernel (G0) · **Protocollo:** T-K01

**Obiettivo canonico:** CSG 3D: unione, sottrazione, intersezione, cavità, gusci multipli, trasformazioni e specchiatura; confronto volumi analitici.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `K01.01` — Eseguire verifica.py in ambiente pulito e registrare versioni e tempi. Dipendenza locale: Gate e prerequisiti nel piano.
- `K01.02` — Implementare adapter headless createPrimitive, extrude, boolean, transform, tessellate, validate senza dipendere dal renderer. Dipendenza locale: K01.01.
- `K01.03` — Confrontare risultati sui 12 profili e tre solidi analitici, ripetere a scale 0,1× e 10×. Dipendenza locale: K01.02.
- `K01.04` — Misurare 20 job per fixture e RAM di picco; scegliere kernel con ADR, non in base alla sola velocità. Dipendenza locale: K01.03.
- `K01.05` — Integrare adapter mantenendo i 26 test attuali; fallimento conserva il backend di riferimento e blocca G0. Dipendenza locale: K01.04.

**Prova richiesta dal protocollo T-K01:** Cubi 10 mm sovrapposti di 5 mm su X: unione 1500, differenza 500, intersezione 500 mm³; tolleranza max(0,01 mm³; 0,1%). Confrontare bounds ±0,05 mm; test trasformazioni e cavità.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili ed estrusioni; kernel generale e curve esatte non dimostrati.

Candidati sorgente da ispezionare: `app/forma/engine.py:layered`; `app/forma/engine.py:circle`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G0-04

**Gate:** G0 · **Scheda:** K02 — Validatore geometrico indipendente (G0) · **Protocollo:** T-K02

**Obiettivo canonico:** Validator: auto-intersezioni non adiacenti, gusci/cavità, contatti puntuali e per spigolo, triangoli degeneri, float32, coordinate estreme, orientamento, volume.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-geometry-auditor, morphix-mesh-repair-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `K02.01` — Verificare array, coordinate finite, indici e area triangoli > epsilon documentato. Dipendenza locale: Gate e prerequisiti nel piano.
- `K02.02` — Contare ogni spigolo orientato; verificare fan per vertice, componenti connesse e winding. Dipendenza locale: K02.01.
- `K02.03` — Costruire BVH; controllare coppie non adiacenti, inclusioni tra gusci e orientamento cavità; distinguere intersezione da contatto. Dipendenza locale: K02.02.
- `K02.04` — Controllare bounds, volume firmato, spessori critici e interpenetrazioni non ammesse; ripetere sui byte finali STL. Dipendenza locale: K02.03.
- `K02.05` — Emettere issue localizzate con misura e severità; bloccare approvazione se un controllo obbligatorio non è disponibile. Dipendenza locale: K02.04.

**Prova richiesta dal protocollo T-K02:** Fixture: tetraedro chiuso, faccia duplicata, triangolo collineare, vertice pinzato, guscio invertito, due cubi interpenetranti e STL troncato. Ciascun difetto critico deve essere rilevato, o test BLOCKED.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Validatore parziale; riparazione Mesh Doctor non dimostrata.

Candidati sorgente da ispezionare: `app/forma/geometry_qa.py:validate`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G0-05

**Gate:** G0 · **Scheda:** K01 — Riproduzione e scelta del kernel (G0) · **Protocollo:** T-K01

**Obiettivo canonico:** Benchmark comparativo con fixture e limiti di tempo/memoria; scegliere kernel con decisione documentata; preservare test G0.2.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-performance-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `K01.01` — Eseguire verifica.py in ambiente pulito e registrare versioni e tempi. Dipendenza locale: Gate e prerequisiti nel piano.
- `K01.02` — Implementare adapter headless createPrimitive, extrude, boolean, transform, tessellate, validate senza dipendere dal renderer. Dipendenza locale: K01.01.
- `K01.03` — Confrontare risultati sui 12 profili e tre solidi analitici, ripetere a scale 0,1× e 10×. Dipendenza locale: K01.02.
- `K01.04` — Misurare 20 job per fixture e RAM di picco; scegliere kernel con ADR, non in base alla sola velocità. Dipendenza locale: K01.03.
- `K01.05` — Integrare adapter mantenendo i 26 test attuali; fallimento conserva il backend di riferimento e blocca G0. Dipendenza locale: K01.04.

**Prova richiesta dal protocollo T-K01:** Cubi 10 mm sovrapposti di 5 mm su X: unione 1500, differenza 500, intersezione 500 mm³; tolleranza max(0,01 mm³; 0,1%). Confrontare bounds ±0,05 mm; test trasformazioni e cavità.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili ed estrusioni; kernel generale e curve esatte non dimostrati.

Candidati sorgente da ispezionare: `app/forma/engine.py:layered`; `app/forma/engine.py:circle`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G0-06

**Gate:** G0 · **Scheda:** K03 — Curve, CSG e riparazione conservativa (G0) · **Protocollo:** T-K03

**Obiettivo canonico:** Repository e CI, log, test automatici per ogni modifica; integrare adattatore e validatore.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-performance-engineer.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `K03.01` — Selezionare qualità standard/fine e stimare segmenti per deviazione cordale e volume; nessuna semplificazione preview nell’export. Dipendenza locale: Gate e prerequisiti nel piano.
- `K03.02` — Eseguire CSG dopo validazione operandi; classificare contatti degeneri prima di unire. Dipendenza locale: K03.01.
- `K03.03` — Per riparare, duplicare sorgente, saldare solo entro epsilon concordato, rimuovere duplicati e degeneri; proporre chiusura dei buchi con confronto esplicito. Dipendenza locale: K03.02.
- `K03.04` — Rivalidare; mostrare delta volume, bounds e topologia prima di confermare. Dipendenza locale: K03.03.
- `K03.05` — Se fillet, shell o CAD non supportati dal kernel, rifiutare con diagnostica e aprire spike dedicato. Dipendenza locale: K03.04.

**Prova richiesta dal protocollo T-K03:** Cerchi Ø5/30/100: deviazione cordale target 0,02 mm e errore volume ≤0,1%; punto tangente rifiutato come unione; foro intenzionale non chiuso dal repair.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili ed estrusioni; kernel generale e curve esatte non dimostrati.

Candidati sorgente da ispezionare: `app/forma/engine.py:layered`; `app/forma/engine.py:circle`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G0-07

**Gate:** G0 · **Scheda:** P31 — Riproducibilità e lock multipiattaforma (G0) · **Protocollo:** T-P31

**Obiettivo canonico:** Riproducibilità e lock multipiattaforma: IDEA-046; prerequisiti G0-01/G0-06.

**Prerequisiti espliciti registrati:** G0-01, G0-06.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-performance-engineer.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P31.01` — Inventariare dipendenze dirette/transitive e licenze. Dipendenza locale: Gate e prerequisiti nel piano.
- `P31.02` — Fissare versioni e hash per piattaforma dopo installazione pulita. Dipendenza locale: P31.01.
- `P31.03` — Eseguire suite su macOS arm64, Windows e Linux target. Dipendenza locale: P31.02.
- `P31.04` — Registrare lock, incompatibilità e istruzioni rollback. Dipendenza locale: P31.03.
- `P31.05` — Attivare CI senza credenziali o permessi aggiuntivi.. Dipendenza locale: P31.04.

**Prova richiesta dal protocollo T-P31:** Due ambienti puliti target riproducono suite e versioni, hash corrispondenti; mismatch bloccante esplicito.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Baseline locale e campioni, non lock multipiattaforma, corpus completo o property testing.

Candidati sorgente da ispezionare: `verifica.py:None`; `scripts/verify_development.py:None`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G0-08

**Gate:** G0 · **Scheda:** P32 — Golden Geometry Corpus (G0) · **Protocollo:** T-P32

**Obiettivo canonico:** Golden Geometry Corpus: IDEA-047; prerequisiti G0-04/G0-06.

**Prerequisiti espliciti registrati:** G0-04, G0-06.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-3d-quality-assurance, morphix-geometry-auditor.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P32.01` — Creare solidi analitici, fori, concavità, tangenti e casi degeneri. Dipendenza locale: Gate e prerequisiti nel piano.
- `P32.02` — Definire oracolo indipendente per quote, volume e topologia. Dipendenza locale: P32.01.
- `P32.03` — Conservare file e metadata immutabili con revisione. Dipendenza locale: P32.02.
- `P32.04` — Confrontare export e versione precedente con soglie esplicite. Dipendenza locale: P32.03.
- `P32.05` — Ampliare corpus per ogni regressione reale.. Dipendenza locale: P32.04.

**Prova richiesta dal protocollo T-P32:** Almeno 20 fixture con aspettative numeriche, campione corrotto rifiutato; hash e risultati riproducibili.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Baseline locale e campioni, non lock multipiattaforma, corpus completo o property testing.

Candidati sorgente da ispezionare: `verifica.py:None`; `scripts/verify_development.py:None`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G0-09

**Gate:** G0 · **Scheda:** P33 — Property Testing geometrico (G0) · **Protocollo:** T-P33

**Obiettivo canonico:** Property Testing geometrico: IDEA-048; prerequisiti G0-04/G0-06.

**Prerequisiti espliciti registrati:** G0-04, G0-06.
**Gate precedenti riportati nel registro:** nessuno. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-3d-quality-assurance, morphix-geometry-auditor.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P33.01` — Generare profili validi e degeneri con seed registrato. Dipendenza locale: Gate e prerequisiti nel piano.
- `P33.02` — Verificare proprietà volume, bounds, trasformazioni e round-trip. Dipendenza locale: P33.01.
- `P33.03` — Limitare tempo/memoria e riprodurre failure con fixture minimizzata. Dipendenza locale: P33.02.
- `P33.04` — Registrare differenze di kernel e classificare errori reali. Dipendenza locale: P33.03.
- `P33.05` — Integrare regressioni senza indebolire soglie.. Dipendenza locale: P33.04.

**Prova richiesta dal protocollo T-P33:** Almeno 100 semi per suite base, replay identico; casi non validi rifiutati, failure genera riproduzione.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Baseline locale e campioni, non lock multipiattaforma, corpus completo o property testing.

Candidati sorgente da ispezionare: `verifica.py:None`; `scripts/verify_development.py:None`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G1-01

**Gate:** G1 · **Scheda:** W02 — Workspace originale e macchina a stati (G1) · **Protocollo:** T-W02

**Obiettivo canonico:** Design system originale: viewport predominante, pannello contestuale, libreria visiva, modalità Crea/Precisione, contrasti, focus, scorciatoie, pannelli richiudibili.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-ux-specialist. **REVIEW:** morphix-3d-ux-specialist, morphix-3d-rendering-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `W02.01` — Top bar con progetto, Crea/Precisione, salvataggio e export; viewport dominante; dock contestuale; inspector e asset tray richiudibili. Dipendenza locale: Gate e prerequisiti nel piano.
- `W02.02` — Separare stato visuale da dominio; camera, griglia e vista esplosa non alterano il modello. Dipendenza locale: W02.01.
- `W02.03` — Stati progetto: vuoto, pronto, modificato, salva, salvato, errore, recupero; job: queued, running, cancelling, cancelled, succeeded, failed, stale. Dipendenza locale: W02.02.
- `W02.04` — Ogni feedback di job è misurato per fase; revision mismatch scarta risultato; mantenere ultima mesh valida con indicazione obsoleta. Dipendenza locale: W02.03.
- `W02.05` — Comandi reali o non disponibili esplicitamente; Esc annulla interazione, Ctrl/Cmd+Z undo, focus da tastiera. Dipendenza locale: W02.04.

**Prova richiesta dal protocollo T-W02:** 1280×720, 1440×900 e tablet; passare modalità preservando camera; modifiche rapide durante job; crash, undo e retry; niente clipping o comandi finti.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. UI e persistenza prototipali; non tutti i comandi o recovery verificati.

Candidati sorgente da ispezionare: `app/server.py:None`; `app/web/app.js:None`; `app/web/index.html:None`.

Candidati test esistenti: `verifica.py`, `docs/development/TEST_BROWSER_V9.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G1-02

**Gate:** G1 · **Scheda:** W01 — Progetto locale e recupero (G1) · **Protocollo:** T-W01

**Obiettivo canonico:** Schema versionato del progetto, UUID, asset immutabili/hash, revisioni e unità mm.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `W01.01` — Creare manifest e cartella/cache per hash; separare originale immutabile, parametri e dati rigenerabili. Dipendenza locale: Gate e prerequisiti nel piano.
- `W01.02` — Applicare comandi con revisione attesa; incrementare revisione solo a commit riuscito. Dipendenza locale: W01.01.
- `W01.03` — Autosave dopo 2 s di inattività come valore iniziale; scrivere temporaneo, rileggere hash, sostituire atomicamente dove supportato. Dipendenza locale: W01.02.
- `W01.04` — Mantenere ultimo commit valido; migrare su copia; validare percorsi, dimensione ZIP decompressa, riferimenti e hash. Dipendenza locale: W01.03.
- `W01.05` — Ripristinare dopo crash; distinguere salvataggio riuscito, pendente, errore e sola lettura. Dipendenza locale: W01.04.

**Prova richiesta dal protocollo T-W01:** 5 asset e 3 revisioni; simulare interruzione scrittura, hash errato, path traversal, quota piena; ripristinare ultimo commit senza cambiare originali.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. UI e persistenza prototipali; non tutti i comandi o recovery verificati.

Candidati sorgente da ispezionare: `app/server.py:None`; `app/web/app.js:None`; `app/web/index.html:None`.

Candidati test esistenti: `verifica.py`, `docs/development/TEST_BROWSER_V9.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G1-03

**Gate:** G1 · **Scheda:** W01 — Progetto locale e recupero (G1) · **Protocollo:** T-W01

**Obiettivo canonico:** Creazione, rinomina, salvataggio atomico, duplicazione, riapertura, autosave, recupero dopo crash, migrazioni.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-3d-ux-specialist.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `W01.01` — Creare manifest e cartella/cache per hash; separare originale immutabile, parametri e dati rigenerabili. Dipendenza locale: Gate e prerequisiti nel piano.
- `W01.02` — Applicare comandi con revisione attesa; incrementare revisione solo a commit riuscito. Dipendenza locale: W01.01.
- `W01.03` — Autosave dopo 2 s di inattività come valore iniziale; scrivere temporaneo, rileggere hash, sostituire atomicamente dove supportato. Dipendenza locale: W01.02.
- `W01.04` — Mantenere ultimo commit valido; migrare su copia; validare percorsi, dimensione ZIP decompressa, riferimenti e hash. Dipendenza locale: W01.03.
- `W01.05` — Ripristinare dopo crash; distinguere salvataggio riuscito, pendente, errore e sola lettura. Dipendenza locale: W01.04.

**Prova richiesta dal protocollo T-W01:** 5 asset e 3 revisioni; simulare interruzione scrittura, hash errato, path traversal, quota piena; ripristinare ultimo commit senza cambiare originali.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. UI e persistenza prototipali; non tutti i comandi o recovery verificati.

Candidati sorgente da ispezionare: `app/server.py:None`; `app/web/app.js:None`; `app/web/index.html:None`.

Candidati test esistenti: `verifica.py`, `docs/development/TEST_BROWSER_V9.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G1-04

**Gate:** G1 · **Scheda:** W02 — Workspace originale e macchina a stati (G1) · **Protocollo:** T-W02

**Obiettivo canonico:** Shell interattiva reale e comunicazione con il kernel; log e gestione errori, worker/coda annullabile.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-ux-specialist. **REVIEW:** morphix-3d-ux-specialist, morphix-3d-rendering-engineer, morphix-performance-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `W02.01` — Top bar con progetto, Crea/Precisione, salvataggio e export; viewport dominante; dock contestuale; inspector e asset tray richiudibili. Dipendenza locale: Gate e prerequisiti nel piano.
- `W02.02` — Separare stato visuale da dominio; camera, griglia e vista esplosa non alterano il modello. Dipendenza locale: W02.01.
- `W02.03` — Stati progetto: vuoto, pronto, modificato, salva, salvato, errore, recupero; job: queued, running, cancelling, cancelled, succeeded, failed, stale. Dipendenza locale: W02.02.
- `W02.04` — Ogni feedback di job è misurato per fase; revision mismatch scarta risultato; mantenere ultima mesh valida con indicazione obsoleta. Dipendenza locale: W02.03.
- `W02.05` — Comandi reali o non disponibili esplicitamente; Esc annulla interazione, Ctrl/Cmd+Z undo, focus da tastiera. Dipendenza locale: W02.04.

**Prova richiesta dal protocollo T-W02:** 1280×720, 1440×900 e tablet; passare modalità preservando camera; modifiche rapide durante job; crash, undo e retry; niente clipping o comandi finti.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. UI e persistenza prototipali; non tutti i comandi o recovery verificati.

Candidati sorgente da ispezionare: `app/server.py:None`; `app/web/app.js:None`; `app/web/index.html:None`.

Candidati test esistenti: `verifica.py`, `docs/development/TEST_BROWSER_V9.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G1-05

**Gate:** G1 · **Scheda:** N12 — Project Doctor (G1) · **Protocollo:** T-N12

**Obiettivo canonico:** Project Doctor: IDEA-012; prerequisiti G1-02/G1-03.

**Prerequisiti espliciti registrati:** G1-02, G1-03.
**Gate precedenti riportati nel registro:** G0. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-3d-file-format-specialist.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N12.01` — Leggere archivio in sola lettura con limiti ZIP; validare schema, hash, versioni e riferimenti. Dipendenza locale: Gate e prerequisiti nel piano.
- `N12.02` — Individuare asset mancanti/corrotti, path traversal, riferimenti ciclici e manifest incompatibili. Dipendenza locale: N12.01.
- `N12.03` — Mostrare diagnosi con gravità e opzioni di recupero; non riscrivere il file originale. Dipendenza locale: N12.02.
- `N12.04` — Ripristinare su copia da backup verificato o risorsa selezionata; invalidare cache derivata non affidabile. Dipendenza locale: N12.03.
- `N12.05` — Riaprire copia, verificare hash e journal, esportare report e consentire confronto prima di sostituire. Dipendenza locale: N12.04.

**Prova richiesta dal protocollo T-N12:** Fixture: asset mancante, byte alterato, path traversal e versione ignota; tutti rilevati/rifiutati; originale SHA-256 invariato; backup valido riaperto integralmente.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G1-06

**Gate:** G1 · **Scheda:** P34 — Offline e diagnostica (G1) · **Protocollo:** T-P34

**Obiettivo canonico:** Offline e diagnostica: IDEA-049; prerequisiti G1-04/G1-05.

**Prerequisiti espliciti registrati:** G1-04, G1-05.
**Gate precedenti riportati nel registro:** G0. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-performance-engineer.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P34.01` — Inventariare funzioni base e dipendenze di rete. Dipendenza locale: Gate e prerequisiti nel piano.
- `P34.02` — Testare import, modifica, salvataggio, export in rete disabilitata dopo installazione. Dipendenza locale: P34.01.
- `P34.03` — Registrare errori strutturati, tempi e versioni senza foto/segreti. Dipendenza locale: P34.02.
- `P34.04` — Creare report diagnostico esportabile con anteprima e redazione. Dipendenza locale: P34.03.
- `P34.05` — Verificare recupero, timeout e fallimento dipendenza opzionale.. Dipendenza locale: P34.04.

**Prova richiesta dal protocollo T-P34:** Flusso locale nominale senza richieste esterne; diagnosi riproducibile e assenza token/foto nel report; provider remoto assente non blocca base.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G1-07

**Gate:** G1 · **Scheda:** P35 — Crash Recovery e aggiornamenti (G1) · **Protocollo:** T-P35

**Obiettivo canonico:** Crash Recovery e aggiornamenti: IDEA-050; prerequisiti G1-03/G1-05.

**Prerequisiti espliciti registrati:** G1-03, G1-05.
**Gate precedenti riportati nel registro:** G0. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-3d-ux-specialist.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P35.01` — Scrivere salvataggio atomico con file temporaneo e fsync dove supportato. Dipendenza locale: Gate e prerequisiti nel piano.
- `P35.02` — Simulare interruzione durante scrittura e recuperare ultima revisione valida. Dipendenza locale: P35.01.
- `P35.03` — Progettare migrazioni versionate con backup e rollback. Dipendenza locale: P35.02.
- `P35.04` — Verificare spazio, compatibilità schema e hash prima di aggiornare. Dipendenza locale: P35.03.
- `P35.05` — Documentare installazione disinstallazione e ripristino senza perdere progetti.. Dipendenza locale: P35.04.

**Prova richiesta dal protocollo T-P35:** Crash prima/dopo rename conserva almeno una versione valida; migrazione incompatibile rifiutata e backup riapribile; nessun aggiornamento automatico distruttivo.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G2-01

**Gate:** G2 · **Scheda:** I01 — Importazione multipla e decodifica (G2) · **Protocollo:** T-I01

**Obiettivo canonico:** Caricamento simultaneo di 1, 5, 20 file, drag/drop e picker, errori individuali.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-file-format-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I01.01` — Picker/drop multiplo; controllare firma, MIME e limiti iniziali 25 MB/file, 150 MB/batch, 24 MP/file prima di allocare. Dipendenza locale: Gate e prerequisiti nel piano.
- `I01.02` — Hash bytes; deduplicare storage ma non istanze; originali immutabili. Dipendenza locale: I01.01.
- `I01.03` — Decode worker singolo; EXIF 1–8 una sola volta, profilo ICC verso sRGB, preservare alpha; SVG mantenuto vettoriale con parser senza script, entità o rete. Dipendenza locale: I01.02.
- `I01.04` — Generare thumbnail e proxy; non imporre proxy 256 px all’export; mostrare stato per asset, annulla/riprova. Dipendenza locale: I01.03.
- `I01.05` — Persistenza e riapertura; codec aggiuntivi solo con fixture e prova piattaforma. Dipendenza locale: I01.04.

**Prova richiesta dal protocollo T-I01:** 1/5/20 file; EXIF 1–8, trasparenza, SVG attivo, MIME errato, duplicato, oversize, cancel/retry, hash dopo riapertura. Un file guasto non annulla gli altri.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Import e composizione raster prototipali, risoluzione e formati limitati.

Candidati sorgente da ispezionare: `app/forma/studio.py:read_asset`; `app/forma/studio.py:compose`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G2-02

**Gate:** G2 · **Scheda:** I01 — Importazione multipla e decodifica (G2) · **Protocollo:** T-I01

**Obiettivo canonico:** Verifica firma reale/MIME, dimensioni, decompressione, SVG sanitizzato senza script/risorse esterne, EXIF orientamenti 1–8, profilo colore e alpha.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-file-format-specialist. **REVIEW:** morphix-3d-file-format-specialist, morphix-image-to-3d-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I01.01` — Picker/drop multiplo; controllare firma, MIME e limiti iniziali 25 MB/file, 150 MB/batch, 24 MP/file prima di allocare. Dipendenza locale: Gate e prerequisiti nel piano.
- `I01.02` — Hash bytes; deduplicare storage ma non istanze; originali immutabili. Dipendenza locale: I01.01.
- `I01.03` — Decode worker singolo; EXIF 1–8 una sola volta, profilo ICC verso sRGB, preservare alpha; SVG mantenuto vettoriale con parser senza script, entità o rete. Dipendenza locale: I01.02.
- `I01.04` — Generare thumbnail e proxy; non imporre proxy 256 px all’export; mostrare stato per asset, annulla/riprova. Dipendenza locale: I01.03.
- `I01.05` — Persistenza e riapertura; codec aggiuntivi solo con fixture e prova piattaforma. Dipendenza locale: I01.04.

**Prova richiesta dal protocollo T-I01:** 1/5/20 file; EXIF 1–8, trasparenza, SVG attivo, MIME errato, duplicato, oversize, cancel/retry, hash dopo riapertura. Un file guasto non annulla gli altri.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Import e composizione raster prototipali, risoluzione e formati limitati.

Candidati sorgente da ispezionare: `app/forma/studio.py:read_asset`; `app/forma/studio.py:compose`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G2-03

**Gate:** G2 · **Scheda:** I01 — Importazione multipla e decodifica (G2) · **Protocollo:** T-I01

**Obiettivo canonico:** Conservare originali e hash; preview ridotte separate, niente ridimensionamento invisibile della sorgente finale.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-file-format-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I01.01` — Picker/drop multiplo; controllare firma, MIME e limiti iniziali 25 MB/file, 150 MB/batch, 24 MP/file prima di allocare. Dipendenza locale: Gate e prerequisiti nel piano.
- `I01.02` — Hash bytes; deduplicare storage ma non istanze; originali immutabili. Dipendenza locale: I01.01.
- `I01.03` — Decode worker singolo; EXIF 1–8 una sola volta, profilo ICC verso sRGB, preservare alpha; SVG mantenuto vettoriale con parser senza script, entità o rete. Dipendenza locale: I01.02.
- `I01.04` — Generare thumbnail e proxy; non imporre proxy 256 px all’export; mostrare stato per asset, annulla/riprova. Dipendenza locale: I01.03.
- `I01.05` — Persistenza e riapertura; codec aggiuntivi solo con fixture e prova piattaforma. Dipendenza locale: I01.04.

**Prova richiesta dal protocollo T-I01:** 1/5/20 file; EXIF 1–8, trasparenza, SVG attivo, MIME errato, duplicato, oversize, cancel/retry, hash dopo riapertura. Un file guasto non annulla gli altri.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Import e composizione raster prototipali, risoluzione e formati limitati.

Candidati sorgente da ispezionare: `app/forma/studio.py:read_asset`; `app/forma/studio.py:compose`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G2-04

**Gate:** G2 · **Scheda:** I01 — Importazione multipla e decodifica (G2) · **Protocollo:** T-I01

**Obiettivo canonico:** Gestire duplicati, coda, memoria, annullamento, ripetizione, file corrotti e limite dichiarato.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-performance-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I01.01` — Picker/drop multiplo; controllare firma, MIME e limiti iniziali 25 MB/file, 150 MB/batch, 24 MP/file prima di allocare. Dipendenza locale: Gate e prerequisiti nel piano.
- `I01.02` — Hash bytes; deduplicare storage ma non istanze; originali immutabili. Dipendenza locale: I01.01.
- `I01.03` — Decode worker singolo; EXIF 1–8 una sola volta, profilo ICC verso sRGB, preservare alpha; SVG mantenuto vettoriale con parser senza script, entità o rete. Dipendenza locale: I01.02.
- `I01.04` — Generare thumbnail e proxy; non imporre proxy 256 px all’export; mostrare stato per asset, annulla/riprova. Dipendenza locale: I01.03.
- `I01.05` — Persistenza e riapertura; codec aggiuntivi solo con fixture e prova piattaforma. Dipendenza locale: I01.04.

**Prova richiesta dal protocollo T-I01:** 1/5/20 file; EXIF 1–8, trasparenza, SVG attivo, MIME errato, duplicato, oversize, cancel/retry, hash dopo riapertura. Un file guasto non annulla gli altri.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Import e composizione raster prototipali, risoluzione e formati limitati.

Candidati sorgente da ispezionare: `app/forma/studio.py:read_asset`; `app/forma/studio.py:compose`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G2-05

**Gate:** G2 · **Scheda:** I01 — Importazione multipla e decodifica (G2) · **Protocollo:** T-I01

**Obiettivo canonico:** Appunti/fotocamera dove supportati; verifica HEIC e formati aggiuntivi su fixture indipendenti.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-file-format-specialist. **REVIEW:** morphix-3d-file-format-specialist, morphix-image-to-3d-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I01.01` — Picker/drop multiplo; controllare firma, MIME e limiti iniziali 25 MB/file, 150 MB/batch, 24 MP/file prima di allocare. Dipendenza locale: Gate e prerequisiti nel piano.
- `I01.02` — Hash bytes; deduplicare storage ma non istanze; originali immutabili. Dipendenza locale: I01.01.
- `I01.03` — Decode worker singolo; EXIF 1–8 una sola volta, profilo ICC verso sRGB, preservare alpha; SVG mantenuto vettoriale con parser senza script, entità o rete. Dipendenza locale: I01.02.
- `I01.04` — Generare thumbnail e proxy; non imporre proxy 256 px all’export; mostrare stato per asset, annulla/riprova. Dipendenza locale: I01.03.
- `I01.05` — Persistenza e riapertura; codec aggiuntivi solo con fixture e prova piattaforma. Dipendenza locale: I01.04.

**Prova richiesta dal protocollo T-I01:** 1/5/20 file; EXIF 1–8, trasparenza, SVG attivo, MIME errato, duplicato, oversize, cancel/retry, hash dopo riapertura. Un file guasto non annulla gli altri.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Import e composizione raster prototipali, risoluzione e formati limitati.

Candidati sorgente da ispezionare: `app/forma/studio.py:read_asset`; `app/forma/studio.py:compose`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G3-01

**Gate:** G3 · **Scheda:** I02 — Editor fotografico non distruttivo (G3) · **Protocollo:** T-I02

**Obiettivo canonico:** Editor non distruttivo: crop, rotazione, flip, prospettiva, luminosità, contrasto, saturazione, nitidezza, rumore, undo/redo.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-ux-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I02.01` — Crop in coordinate sorgente, rotazione 90° o libera, flip, omografia da 4 punti non degeneri; mantenere trasformazione 3×3. Dipendenza locale: Gate e prerequisiti nel piano.
- `I02.02` — Regolazioni in spazio definito: esposizione moltiplica canali lineari per 2^EV, contrasto rispetto al pivot esplicito, saturazione rispetto luminanza; clip solo nel formato di uscita. Dipendenza locale: I02.01.
- `I02.03` — Denoise/nitidezza configurabili e ordine registrato; rendering proxy durante drag e full-quality al commit. Dipendenza locale: I02.02.
- `I02.04` — Undo/redo per comando, confronto originale/elaborato, reset selettivo; batch per parametri compatibili e preview individuale. Dipendenza locale: I02.03.
- `I02.05` — Rigenerare a risoluzione dichiarata per scala in mm; cancellare cache dipendenti non originali. Dipendenza locale: I02.04.

**Prova richiesta dal protocollo T-I02:** Griglia 100×60 px: crop 50×30, rotazione 90°→30×50, flip doppio identico; omografia singolare rifiutata; undo riproducibile e hash sorgente invariato.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Import e composizione raster prototipali, risoluzione e formati limitati.

Candidati sorgente da ispezionare: `app/forma/studio.py:read_asset`; `app/forma/studio.py:compose`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G3-02

**Gate:** G3 · **Scheda:** I03 — Maschere, sfondo e pennelli (G3) · **Protocollo:** T-I03

**Obiettivo canonico:** Maschere alpha, sfondo uniforme/per colore, pennello cancella/ripristina, pulizia bordi, anteprima prima/dopo; IA opzionale solo dopo pipeline deterministica.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-ux-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I03.01` — Mantieni alpha originale e maschera utente separati; soglia alpha per geometria dichiarata. Dipendenza locale: Gate e prerequisiti nel piano.
- `I03.02` — Per sfondo uniforme usa flood-fill 4-connesso dai bordi su distanza colore esplicita (es. ΔE76 in Lab); modalità globale solo su conferma. Dipendenza locale: I03.01.
- `I03.03` — Pennello add/subtract con raggio e durezza; salva stroke in coordinate sorgente, zoom non influenza risultato. Dipendenza locale: I03.02.
- `I03.04` — Morfologia con raggio in mm quando scala nota, preview differenza, conteggio fori e isole; non cancellare zone simili interne automaticamente. Dipendenza locale: I03.03.
- `I03.05` — Maschera vuota blocca vettorializzazione; IA locale opzionale in G10, fallback manuale sempre. Dipendenza locale: I03.04.

**Prova richiesta dal protocollo T-I03:** Sfondo bianco con foro e soggetto bianco interno: flood-fill conserva zone non connesse; tutto trasparente produce errore; annulla stroke e confronto.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Rimozione sfondo, non editor maschere completo.

Candidati sorgente da ispezionare: `app/forma/image_lab.py:foreground`.

Candidati test esistenti: `app/tests/test_image_lab.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G3-03

**Gate:** G3 · **Scheda:** I04 — Composizione di immagini e batch (G3) · **Protocollo:** T-I04

**Obiettivo canonico:** Livelli: trasformazioni, opacità, ordine, composizione e scelta regole sovrapposizione; batch indipendente.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-ux-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I04.01` — Posizionare in canvas mm, allineare, duplicare, bloccare, nascondere; mantenere foto originali. Dipendenza locale: Gate e prerequisiti nel piano.
- `I04.02` — Per quota/faccia, risolvere regioni visibili in ordine: Ri=Si meno unione delle silhouette sovrastanti; in 3D eliminare interpenetrazioni tra materiali. Dipendenza locale: I04.01.
- `I04.03` — Distinguere opacità visiva da materiale stampabile; fronte/retro usa piano locale orientato sulla normale uscente. Dipendenza locale: I04.02.
- `I04.04` — Batch: applicare preset a ogni asset, generare risultati indipendenti; nomi univoci, retry per singolo elemento, manifest degli errori. Dipendenza locale: I04.03.
- `I04.05` — Foto dello stesso oggetto possono essere reference o ingresso fotogrammetria, mai fuse arbitrariamente in una geometria. Dipendenza locale: I04.04.

**Prova richiesta dal protocollo T-I04:** Due quadrati 20×20 con sovrapposizione 10×20: area visibile totale 600 mm²; fronte/retro leggibili; 10 varianti con un errore isolato.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Import e composizione raster prototipali, risoluzione e formati limitati.

Candidati sorgente da ispezionare: `app/forma/studio.py:read_asset`; `app/forma/studio.py:compose`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G3-04

**Gate:** G3 · **Scheda:** I05 — Palette e materiali (G3) · **Protocollo:** T-I05

**Obiettivo canonico:** Palette: quantizzazione sui pixel del soggetto, unione, sostituzione, contagocce, HEX/RGB, aree isolate, materiali condivisi, rispetto dei profili filamento.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-file-format-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `I05.01` — Escludere sfondo; trasformare RGB in Lab; clustering deterministico, dithering off di default. Dipendenza locale: Gate e prerequisiti nel piano.
- `I05.02` — Associare regionId e materialId stabili; modificare colore, unire, remap, contagocce, HEX/RGB. Dipendenza locale: I05.01.
- `I05.03` — Conteggiare slot totali inclusa base; se 5 materiali e 4 slot, bloccare o proporre merge esplicito. Dipendenza locale: I05.02.
- `I05.04` — Eliminare micro-isole in base area mm² e larghezza mm, evidenziare quelle scartate, conservare trasparenza. Dipendenza locale: I05.03.
- `I05.05` — Riassegnare materiale senza rigenerare topologia se regioni non cambiano; invalidare geometria se cambiano confini. Dipendenza locale: I05.04.

**Prova richiesta dal protocollo T-I05:** Quattro slot totali con base condivisa/diversa, cinque protetti, gradiente e foro; salvataggio e riapertura preservano mapping.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Import e composizione raster prototipali, risoluzione e formati limitati.

Candidati sorgente da ispezionare: `app/forma/studio.py:read_asset`; `app/forma/studio.py:compose`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G4-01

**Gate:** G4 · **Scheda:** V01 — Vettorializzazione e topologia condivisa (G4) · **Protocollo:** T-V01

**Obiettivo canonico:** Estrarre regioni condivise, curve e contorni esterni/interni da raster e SVG.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `V01.01` — Scala s=L/max(W,H), Y invertito una volta; conservare curve SVG originali, viewBox, transform e fill rule; stroke convertito in outline. Dipendenza locale: Gate e prerequisiti nel piano.
- `V01.02` — Per raster estrarre confini con regola esplicita per diagonali/celle ambigue, creare grafo di archi comuni. Dipendenza locale: V01.01.
- `V01.03` — Approssimare Bézier o polilinee con corner preservati; semplificare ogni confine comune una volta. Dipendenza locale: V01.02.
- `V01.04` — Classificare anelli per contenimento, winding e fori; rilevare tangenti, self-intersection, punti ripetuti; mostrare riparazioni prima di applicarle. Dipendenza locale: V01.03.
- `V01.05` — Misurare Hausdorff campionato bidirezionale, area, numero fori e componenti; segnalare limite della risoluzione. Dipendenza locale: V01.04.

**Prova richiesta dal protocollo T-V01:** SVG A/O/B, anello, isola nel foro, due colori adiacenti e diagonale; nessun foro perso, nessun gap/overlap oltre soglia dichiarata; target 0,05 mm su profili vettoriali semplici.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili raster semplificati, non pipeline vettoriale o rilievi avanzati completa.

Candidati sorgente da ispezionare: `app/forma/image_lab.py:build_image`; `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_image_lab.py`, `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G4-02

**Gate:** G4 · **Scheda:** V01 — Vettorializzazione e topologia condivisa (G4) · **Protocollo:** T-V01

**Obiettivo canonico:** Vettorializzare con errore controllato in mm; preservare spigoli, fori, isole, adiacenze cromatiche.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-image-to-3d-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `V01.01` — Scala s=L/max(W,H), Y invertito una volta; conservare curve SVG originali, viewBox, transform e fill rule; stroke convertito in outline. Dipendenza locale: Gate e prerequisiti nel piano.
- `V01.02` — Per raster estrarre confini con regola esplicita per diagonali/celle ambigue, creare grafo di archi comuni. Dipendenza locale: V01.01.
- `V01.03` — Approssimare Bézier o polilinee con corner preservati; semplificare ogni confine comune una volta. Dipendenza locale: V01.02.
- `V01.04` — Classificare anelli per contenimento, winding e fori; rilevare tangenti, self-intersection, punti ripetuti; mostrare riparazioni prima di applicarle. Dipendenza locale: V01.03.
- `V01.05` — Misurare Hausdorff campionato bidirezionale, area, numero fori e componenti; segnalare limite della risoluzione. Dipendenza locale: V01.04.

**Prova richiesta dal protocollo T-V01:** SVG A/O/B, anello, isola nel foro, due colori adiacenti e diagonale; nessun foro perso, nessun gap/overlap oltre soglia dichiarata; target 0,05 mm su profili vettoriali semplici.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili raster semplificati, non pipeline vettoriale o rilievi avanzati completa.

Candidati sorgente da ispezionare: `app/forma/image_lab.py:build_image`; `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_image_lab.py`, `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G4-03

**Gate:** G4 · **Scheda:** V01 — Vettorializzazione e topologia condivisa (G4) · **Protocollo:** T-V01

**Obiettivo canonico:** Pulire autointersezioni 2D, punti ripetuti, contorni aperti e isole piccole con anteprima delle correzioni; gestire contatti degeneri senza unione arbitraria.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-mesh-repair-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `V01.01` — Scala s=L/max(W,H), Y invertito una volta; conservare curve SVG originali, viewBox, transform e fill rule; stroke convertito in outline. Dipendenza locale: Gate e prerequisiti nel piano.
- `V01.02` — Per raster estrarre confini con regola esplicita per diagonali/celle ambigue, creare grafo di archi comuni. Dipendenza locale: V01.01.
- `V01.03` — Approssimare Bézier o polilinee con corner preservati; semplificare ogni confine comune una volta. Dipendenza locale: V01.02.
- `V01.04` — Classificare anelli per contenimento, winding e fori; rilevare tangenti, self-intersection, punti ripetuti; mostrare riparazioni prima di applicarle. Dipendenza locale: V01.03.
- `V01.05` — Misurare Hausdorff campionato bidirezionale, area, numero fori e componenti; segnalare limite della risoluzione. Dipendenza locale: V01.04.

**Prova richiesta dal protocollo T-V01:** SVG A/O/B, anello, isola nel foro, due colori adiacenti e diagonale; nessun foro perso, nessun gap/overlap oltre soglia dichiarata; target 0,05 mm su profili vettoriali semplici.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili raster semplificati, non pipeline vettoriale o rilievi avanzati completa.

Candidati sorgente da ispezionare: `app/forma/image_lab.py:build_image`; `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_image_lab.py`, `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G4-04

**Gate:** G4 · **Scheda:** V01 — Vettorializzazione e topologia condivisa (G4) · **Protocollo:** T-V01

**Obiettivo canonico:** Misurare scostamento e partizione: nessun gap/overlap significativo, errore geometrico dichiarato.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `V01.01` — Scala s=L/max(W,H), Y invertito una volta; conservare curve SVG originali, viewBox, transform e fill rule; stroke convertito in outline. Dipendenza locale: Gate e prerequisiti nel piano.
- `V01.02` — Per raster estrarre confini con regola esplicita per diagonali/celle ambigue, creare grafo di archi comuni. Dipendenza locale: V01.01.
- `V01.03` — Approssimare Bézier o polilinee con corner preservati; semplificare ogni confine comune una volta. Dipendenza locale: V01.02.
- `V01.04` — Classificare anelli per contenimento, winding e fori; rilevare tangenti, self-intersection, punti ripetuti; mostrare riparazioni prima di applicarle. Dipendenza locale: V01.03.
- `V01.05` — Misurare Hausdorff campionato bidirezionale, area, numero fori e componenti; segnalare limite della risoluzione. Dipendenza locale: V01.04.

**Prova richiesta dal protocollo T-V01:** SVG A/O/B, anello, isola nel foro, due colori adiacenti e diagonale; nessun foro perso, nessun gap/overlap oltre soglia dichiarata; target 0,05 mm su profili vettoriali semplici.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili raster semplificati, non pipeline vettoriale o rilievi avanzati completa.

Candidati sorgente da ispezionare: `app/forma/image_lab.py:build_image`; `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_image_lab.py`, `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G5-01

**Gate:** G5 · **Scheda:** G01 — Basi e solidi parametrici (G5) · **Protocollo:** T-G01

**Obiettivo canonico:** Basi predefinite e sagome, offset, fori, dimensioni, margini, raccordi e smussi.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `G01.01` — Costruire cerchio, rettangolo, ovale, esagono, poligono o sagoma; offset con join/raggio scelto. Dipendenza locale: Gate e prerequisiti nel piano.
- `G01.02` — Applicare scala una volta, mantenere proporzioni se lock attivo; invertire l’offset negativo che annulla forma in errore. Dipendenza locale: G01.01.
- `G01.03` — Estrudere profilo chiuso tra z0 e z1; creare pareti dai contorni interni/esterni, triangolare senza attraversare fori. Dipendenza locale: G01.02.
- `G01.04` — Controllare t>0, spessori, isole, volume teorico A×h e bounds; verificare raccordi reali, non shading. Dipendenza locale: G01.03.
- `G01.05` — Rigenerare solo nodi dipendenti, conservare vecchia revisione se invalidità. Dipendenza locale: G01.04.

**Prova richiesta dal protocollo T-G01:** Anello R10/r5/h2: volume 150π mm³; profilo con due fori; offset che elimina isola; rettangolo arrotondato con raggio fuori limite rifiutato.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili ed estrusioni; kernel generale e curve esatte non dimostrati.

Candidati sorgente da ispezionare: `app/forma/engine.py:layered`; `app/forma/engine.py:circle`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G5-02

**Gate:** G5 · **Scheda:** G02 — Rilievo, incisione, intarsio e modello senza base (G5) · **Protocollo:** T-G02

**Obiettivo canonico:** Estrusione uniforme/per colore, rilievi, incisione, intarsio, bassorilievo, senza base; gestire volumi di materiale disgiunti e separazione delle parti.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-image-to-3d-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `G02.01` — Rilievo: E(Ri,t,t+hi); base e materiali disgiunti in volume, unione esplicita per export monocolore. Dipendenza locale: Gate e prerequisiti nel piano.
- `G02.02` — Incisione: B meno E(Ri,t−di,t), 0<di<t salvo foro passante; intarsio: stessa sottrazione e inserto di altro materiale. Dipendenza locale: G02.01.
- `G02.03` — Inserto assemblabile separato: offset/gioco documentato e prova fisica, distinto dall’intarsio stampato insieme. Dipendenza locale: G02.02.
- `G02.04` — Senza base: estrudi regioni, conserva isole separate e segnala disconnessioni. Dipendenza locale: G02.03.
- `G02.05` — Fronte/retro: profondità combinate non devono perforare parete salvo comando; confermare quote, intersezioni e modello finale. Dipendenza locale: G02.04.

**Prova richiesta dal protocollo T-G02:** Base 40×20×2=1600 mm³; incisione 10×10×0,5→1550, intarsio totale 1600, rilievo +80→1680; verifica materiale e volume indipendente.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili raster semplificati, non pipeline vettoriale o rilievi avanzati completa.

Candidati sorgente da ispezionare: `app/forma/image_lab.py:build_image`; `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_image_lab.py`, `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G5-03

**Gate:** G5 · **Scheda:** G01 — Basi e solidi parametrici (G5) · **Protocollo:** T-G01

**Obiettivo canonico:** Parametri e dipendenze; rigenerazione deterministica, unità mm, controlli precisione, triangolazione adattiva.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `G01.01` — Costruire cerchio, rettangolo, ovale, esagono, poligono o sagoma; offset con join/raggio scelto. Dipendenza locale: Gate e prerequisiti nel piano.
- `G01.02` — Applicare scala una volta, mantenere proporzioni se lock attivo; invertire l’offset negativo che annulla forma in errore. Dipendenza locale: G01.01.
- `G01.03` — Estrudere profilo chiuso tra z0 e z1; creare pareti dai contorni interni/esterni, triangolare senza attraversare fori. Dipendenza locale: G01.02.
- `G01.04` — Controllare t>0, spessori, isole, volume teorico A×h e bounds; verificare raccordi reali, non shading. Dipendenza locale: G01.03.
- `G01.05` — Rigenerare solo nodi dipendenti, conservare vecchia revisione se invalidità. Dipendenza locale: G01.04.

**Prova richiesta dal protocollo T-G01:** Anello R10/r5/h2: volume 150π mm³; profilo con due fori; offset che elimina isola; rettangolo arrotondato con raggio fuori limite rifiutato.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili ed estrusioni; kernel generale e curve esatte non dimostrati.

Candidati sorgente da ispezionare: `app/forma/engine.py:layered`; `app/forma/engine.py:circle`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G5-04

**Gate:** G5 · **Scheda:** G02 — Rilievo, incisione, intarsio e modello senza base (G5) · **Protocollo:** T-G02

**Obiettivo canonico:** Test forme analitiche, curve, solidi, spessori, collisioni, cavità e casi limite; preview coerente con revisione del modello.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `G02.01` — Rilievo: E(Ri,t,t+hi); base e materiali disgiunti in volume, unione esplicita per export monocolore. Dipendenza locale: Gate e prerequisiti nel piano.
- `G02.02` — Incisione: B meno E(Ri,t−di,t), 0<di<t salvo foro passante; intarsio: stessa sottrazione e inserto di altro materiale. Dipendenza locale: G02.01.
- `G02.03` — Inserto assemblabile separato: offset/gioco documentato e prova fisica, distinto dall’intarsio stampato insieme. Dipendenza locale: G02.02.
- `G02.04` — Senza base: estrudi regioni, conserva isole separate e segnala disconnessioni. Dipendenza locale: G02.03.
- `G02.05` — Fronte/retro: profondità combinate non devono perforare parete salvo comando; confermare quote, intersezioni e modello finale. Dipendenza locale: G02.04.

**Prova richiesta dal protocollo T-G02:** Base 40×20×2=1600 mm³; incisione 10×10×0,5→1550, intarsio totale 1600, rilievo +80→1680; verifica materiale e volume indipendente.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili raster semplificati, non pipeline vettoriale o rilievi avanzati completa.

Candidati sorgente da ispezionare: `app/forma/image_lab.py:build_image`; `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_image_lab.py`, `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G5-05

**Gate:** G5 · **Scheda:** R01 — Procedural Engine condiviso (G5) · **Protocollo:** T-R01

**Obiettivo canonico:** Procedural Engine condiviso: IDEA-054; prerequisiti G0-03/G0-04/G1-02/G5-03/G5-04.

**Prerequisiti espliciti registrati:** G0-03, G0-04, G1-02, G5-03, G5-04.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R01.01` — Definire contratto di generatore con ID stabile, versione, schema, limiti, seed e validazione prima di ogni job. Dipendenza locale: Gate e prerequisiti nel piano.
- `R01.02` — Adattare primitive, estrusioni, sweep e loft, raccordi, CSG e tessellazione al kernel scelto, riusando l’adapter G0. Dipendenza locale: R01.01.
- `R01.03` — Definire DAG con parametri dipendenti, socket locali e materiali; rilevare cicli e input non validi prima del calcolo. Dipendenza locale: R01.02.
- `R01.04` — Implementare rigenerazione deterministica, caching per hash, cancellazione, budget e commit atomico su revisione corrente. Dipendenza locale: R01.03.
- `R01.05` — Esporre parti con ID, trasformazioni, connettori, BOM, warnings e mesh validate; integrare registrazione generatori e test regressione. Dipendenza locale: R01.04.

**Prova richiesta dal protocollo T-R01:** Stesso schema/seed/versione produce stesso risultato canonico su fixture; cambio parametro aggiorna solo dipendenze; ciclo, NaN e input fuori budget rifiutati; export riletto e confronto volume/dimensioni.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-01

**Gate:** G6 · **Scheda:** E01 — STL di produzione (G6) · **Protocollo:** T-E01

**Obiettivo canonico:** STL binario, trasformazioni, mm convenzionali, triangoli e coordinate finite; parser indipendente sui byte finali, blocco difetti.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-file-format-specialist. **REVIEW:** morphix-3d-file-format-specialist, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `E01.01` — Applica trasformazione una sola volta; specchio inverte winding; esporta solo parti stampabili, non switch o riferimenti. Dipendenza locale: Gate e prerequisiti nel piano.
- `E01.02` — Serializza STL binario little-endian 80 byte header, uint32 N, N×50 byte; verifica finite float32 e lunghezza 84+50N. Dipendenza locale: E01.01.
- `E01.03` — Rileggi con parser distinto; confronta quote, volume, componenti, topologia e geometria campionata. Dipendenza locale: E01.02.
- `E01.04` — Scrivi temporaneo e promuovi solo dopo verifica; salvataggio vecchio file non sovrascritto da failure. Dipendenza locale: E01.03.
- `E01.05` — Per parti separate aggiungi manifest unità mm, pose e hash; STL non conserva materiale standard. Dipendenza locale: E01.04.

**Prova richiesta dal protocollo T-E01:** STL troncato, NaN/Inf, tangenti fuse, precisione float32, specchio, export dopo undo; nessun export approvato con difetto critico.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. STL e rilettura parziali, prove di produzione mancanti.

Candidati sorgente da ispezionare: `app/forma/engine.py:stl`; `app/forma/geometry_qa.py:validate_binary_stl`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-02

**Gate:** G6 · **Scheda:** E02 — 3MF, formati e preflight (G6) · **Protocollo:** T-E02

**Obiettivo canonico:** 3MF OPC/XML, relazioni, oggetti e componenti, unità, trasformazioni e materiali; validazione strutturale e rilettura indipendente.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-file-format-specialist. **REVIEW:** morphix-3d-file-format-specialist, morphix-bambu-integration-specialist, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `E02.01` — Genera pacchetto OPC con content types, relazioni e model XML; unit millimeter; risorse, ID unici, mesh, components, build e proprietà. Dipendenza locale: Gate e prerequisiti nel piano.
- `E02.02` — Verifica riferimenti, cicli, indici, matrici, materiali e zip entry; rileggi con implementazione distinta e test schema per estensioni usate. Dipendenza locale: E02.01.
- `E02.03` — Distingui assembly pose da disposizione piatto; controlla bounds, slot, spessori e componenti sospesi; warning non certificano stampa. Dipendenza locale: E02.02.
- `E02.04` — SVG vettoriale, OBJ/GLB visuali e STEP solo con adapter provato; nessuna conversione mesh→CAD dichiarata esatta. Dipendenza locale: E02.03.
- `E02.05` — Apri Bambu Studio, mappa filamenti se necessario, verifica slicing; OrcaSlicer secondo test, dopo P0. Dipendenza locale: E02.04.

**Prova richiesta dal protocollo T-E02:** 4 materiali totali, due parti con trasformazione, 3MF con ID invalido/ciclo e zip corrotto; confronto quote e materiali; slicing e foto reali prima del gate.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profilo core 3MF limitato, no collaudo slicer.

Candidati sorgente da ispezionare: `app/forma/engine.py:three_mf`; `app/forma/export_qa.py:read_export`.

Candidati test esistenti: `app/tests/test_export_qa.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-03

**Gate:** G6 · **Scheda:** E02 — 3MF, formati e preflight (G6) · **Protocollo:** T-E02

**Obiettivo canonico:** Esportazioni atomiche e revisioni, ZIP parti separate, SVG/OBJ/GLB dove pertinenti; formati non disponibili dichiarati.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-file-format-specialist. **REVIEW:** morphix-3d-file-format-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `E02.01` — Genera pacchetto OPC con content types, relazioni e model XML; unit millimeter; risorse, ID unici, mesh, components, build e proprietà. Dipendenza locale: Gate e prerequisiti nel piano.
- `E02.02` — Verifica riferimenti, cicli, indici, matrici, materiali e zip entry; rileggi con implementazione distinta e test schema per estensioni usate. Dipendenza locale: E02.01.
- `E02.03` — Distingui assembly pose da disposizione piatto; controlla bounds, slot, spessori e componenti sospesi; warning non certificano stampa. Dipendenza locale: E02.02.
- `E02.04` — SVG vettoriale, OBJ/GLB visuali e STEP solo con adapter provato; nessuna conversione mesh→CAD dichiarata esatta. Dipendenza locale: E02.03.
- `E02.05` — Apri Bambu Studio, mappa filamenti se necessario, verifica slicing; OrcaSlicer secondo test, dopo P0. Dipendenza locale: E02.04.

**Prova richiesta dal protocollo T-E02:** 4 materiali totali, due parti con trasformazione, 3MF con ID invalido/ciclo e zip corrotto; confronto quote e materiali; slicing e foto reali prima del gate.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profilo core 3MF limitato, no collaudo slicer.

Candidati sorgente da ispezionare: `app/forma/engine.py:three_mf`; `app/forma/export_qa.py:read_export`.

Candidati test esistenti: `app/tests/test_export_qa.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-04

**Gate:** G6 · **Scheda:** E02 — 3MF, formati e preflight (G6) · **Protocollo:** T-E02

**Obiettivo canonico:** Profilo stampante/ugello/materiale, piatto, spessore minimo, supporti stimati; distinguere avvisi da errori.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `E02.01` — Genera pacchetto OPC con content types, relazioni e model XML; unit millimeter; risorse, ID unici, mesh, components, build e proprietà. Dipendenza locale: Gate e prerequisiti nel piano.
- `E02.02` — Verifica riferimenti, cicli, indici, matrici, materiali e zip entry; rileggi con implementazione distinta e test schema per estensioni usate. Dipendenza locale: E02.01.
- `E02.03` — Distingui assembly pose da disposizione piatto; controlla bounds, slot, spessori e componenti sospesi; warning non certificano stampa. Dipendenza locale: E02.02.
- `E02.04` — SVG vettoriale, OBJ/GLB visuali e STEP solo con adapter provato; nessuna conversione mesh→CAD dichiarata esatta. Dipendenza locale: E02.03.
- `E02.05` — Apri Bambu Studio, mappa filamenti se necessario, verifica slicing; OrcaSlicer secondo test, dopo P0. Dipendenza locale: E02.04.

**Prova richiesta dal protocollo T-E02:** 4 materiali totali, due parti con trasformazione, 3MF con ID invalido/ciclo e zip corrotto; confronto quote e materiali; slicing e foto reali prima del gate.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profilo core 3MF limitato, no collaudo slicer.

Candidati sorgente da ispezionare: `app/forma/engine.py:three_mf`; `app/forma/export_qa.py:read_export`.

Candidati test esistenti: `app/tests/test_export_qa.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-05

**Gate:** G6 · **Scheda:** Q01 — Benchmark, collaudo e rilascio personale (G6/G7/G10) · **Protocollo:** T-Q01

**Obiettivo canonico:** Importare in Bambu Studio e verificare misure, parti, colori/AMS e slicing; stampare almeno geometria semplice, foro, profilo curvo e multicolore; registrare risultati e misure.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-bambu-integration-specialist. **REVIEW:** morphix-bambu-integration-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `Q01.01` — Benchmark: scena 100k triangoli, orbita 30 s dopo warm-up, 20 job standard per generazione/export; misurare frame time e p95 input. Dipendenza locale: Gate e prerequisiti nel piano.
- `Q01.02` — Stress: 20 foto, 50 aperture, modifiche rapide, cancel/stale, perdita contesto, quota piena; registrare RAM di picco e trend. Dipendenza locale: Q01.01.
- `Q01.03` — Target 60 FPS desktop, feedback p95 ≤100 ms, generazione 4 colori dopo vettori ≤3 s p95, export standard ≤5 s p95; investigare long task >50 ms e regressioni >20%. Dipendenza locale: Q01.02.
- `Q01.04` — Slicer: controlla quote/parti/materiali e layer, salva screenshot; stampa almeno forma semplice, foro, curva, multicolore e campioni meccanici pertinenti. Dipendenza locale: Q01.03.
- `Q01.05` — Verifica installazione pulita, backup/restore, migrazione; gate passa soltanto con evidenze e approvazione utente; distribuzione locale unica. Dipendenza locale: Q01.04.

**Prova richiesta dal protocollo T-Q01:** Nessun difetto critico o perdita dati; 3 ripetizioni per quote meccaniche; foto, calibro, materiale e profilo annotati; ogni target misurato o gate BLOCKED.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Baseline locale e campioni, non lock multipiattaforma, corpus completo o property testing.

Candidati sorgente da ispezionare: `verifica.py:None`; `scripts/verify_development.py:None`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-06

**Gate:** G6 · **Scheda:** Q01 — Benchmark, collaudo e rilascio personale (G6/G7/G10) · **Protocollo:** T-Q01

**Obiettivo canonico:** Benchmark su Mac/PC: fluidità e latenza; misurare p95 e scene di riferimento, non usare soltanto medie.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-performance-engineer. **REVIEW:** morphix-performance-engineer, morphix-3d-rendering-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `Q01.01` — Benchmark: scena 100k triangoli, orbita 30 s dopo warm-up, 20 job standard per generazione/export; misurare frame time e p95 input. Dipendenza locale: Gate e prerequisiti nel piano.
- `Q01.02` — Stress: 20 foto, 50 aperture, modifiche rapide, cancel/stale, perdita contesto, quota piena; registrare RAM di picco e trend. Dipendenza locale: Q01.01.
- `Q01.03` — Target 60 FPS desktop, feedback p95 ≤100 ms, generazione 4 colori dopo vettori ≤3 s p95, export standard ≤5 s p95; investigare long task >50 ms e regressioni >20%. Dipendenza locale: Q01.02.
- `Q01.04` — Slicer: controlla quote/parti/materiali e layer, salva screenshot; stampa almeno forma semplice, foro, curva, multicolore e campioni meccanici pertinenti. Dipendenza locale: Q01.03.
- `Q01.05` — Verifica installazione pulita, backup/restore, migrazione; gate passa soltanto con evidenze e approvazione utente; distribuzione locale unica. Dipendenza locale: Q01.04.

**Prova richiesta dal protocollo T-Q01:** Nessun difetto critico o perdita dati; 3 ripetizioni per quote meccaniche; foto, calibro, materiale e profilo annotati; ogni target misurato o gate BLOCKED.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Baseline locale e campioni, non lock multipiattaforma, corpus completo o property testing.

Candidati sorgente da ispezionare: `verifica.py:None`; `scripts/verify_development.py:None`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-07

**Gate:** G6 · **Scheda:** N13 — Export Inspector (G6) · **Protocollo:** T-N13

**Obiettivo canonico:** Export Inspector: IDEA-013; prerequisiti G6-01/G6-02/G6-03.

**Prerequisiti espliciti registrati:** G6-01, G6-02, G6-03.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-3d-file-format-specialist. **REVIEW:** morphix-3d-file-format-specialist, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N13.01` — Rileggere STL binario/ASCII e 3MF con reader separato compatibile, limiti di decompressione e validazione riferimenti. Dipendenza locale: Gate e prerequisiti nel piano.
- `N13.02` — Normalizzare unità e trasformazioni, confrontare parti, bounds, volume, orientamento e difetti topologici. Dipendenza locale: N13.01.
- `N13.03` — Per 3MF confrontare materiali/colore e trasformazioni; per STL segnalare assenza standard dei materiali. Dipendenza locale: N13.02.
- `N13.04` — Visualizzare il modello riletto, report e confronto con snapshot; bloccare export approvato con errori critici. Dipendenza locale: N13.03.
- `N13.05` — Aprire campioni in Bambu Studio/OrcaSlicer quando disponibili; registrare risultati separati e conservare hash export. Dipendenza locale: N13.04.

**Prova richiesta dal protocollo T-N13:** Cubo 10 mm: bounds ±0,05 mm e volume entro 0,1%; STL troncato e 3MF con riferimento errato rifiutati; file di revisione diversa rilevato; lettura slicer e stampa registrate separatamente.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profilo core 3MF limitato, no collaudo slicer.

Candidati sorgente da ispezionare: `app/forma/engine.py:three_mf`; `app/forma/export_qa.py:read_export`.

Candidati test esistenti: `app/tests/test_export_qa.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-08

**Gate:** G6 · **Scheda:** N02 — Tolerance Lab (G6) · **Protocollo:** T-N02

**Obiettivo canonico:** Tolerance Lab: IDEA-002; prerequisiti G6-04/G6-05.

**Prerequisiti espliciti registrati:** G6-04, G6-05.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-mechanical-engineer, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N02.01` — Generare coupon numerati di fori, perni, slot, snap e giochi a intervalli configurabili in mm; evitare sovrapposizioni e pareti insufficienti. Dipendenza locale: Gate e prerequisiti nel piano.
- `N02.02` — Esportare STL/3MF per ogni serie, riportare quote nominali e revisione; allineare i provini sul piatto. Dipendenza locale: N02.01.
- `N02.03` — Registrare stampante, ugello, layer, materiale, orientamento, slicer, temperatura e numero di campioni. Dipendenza locale: N02.02.
- `N02.04` — Inserire misure con calibro e prove di inserimento; calcolare scostamento nominale/reale e dispersione su almeno 3 campioni per variante selezionata. Dipendenza locale: N02.03.
- `N02.05` — Salvare profili per tipo di accoppiamento con provenienza e incertezza; applicare solo dietro scelta esplicita; rendere disponibili a Clicker e Flexi. Dipendenza locale: N02.04.

**Prova richiesta dal protocollo T-N02:** Serie 0,15/0,25/0,35 mm (solo fixture digitale): differenze nominali corrette entro 0,05 mm; campioni reali documentati, profilo riaperto senza perdita; nessun valore fisico approvato senza misurazioni.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-09

**Gate:** G6 · **Scheda:** P20 — Virtual Print Bed (G6) · **Protocollo:** T-P20

**Obiettivo canonico:** Virtual Print Bed: IDEA-035; prerequisiti G6-04.

**Prerequisiti espliciti registrati:** G6-04.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-3d-rendering-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P20.01` — Definire origine piatto e trasformazione da coordinate progetto. Dipendenza locale: Gate e prerequisiti nel piano.
- `P20.02` — Mostrare volume utile con quote e zone vietate. Dipendenza locale: P20.01.
- `P20.03` — Misurare bounds trasformati e segnare eccedenze XY/Z. Dipendenza locale: P20.02.
- `P20.04` — Appoggiare parti a Z=0 con trasformazione reale e undo. Dipendenza locale: P20.03.
- `P20.05` — Salvare profilo versionato e verificare export in coordinate concordate.. Dipendenza locale: P20.04.

**Prova richiesta dal protocollo T-P20:** Piatto fixture 200×200×180 con margine 5: oggetto 190×190×180 centrato ammesso, 191 mm oltre margine respinto; profilo invalido rifiutato.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. AABB rettangolare, nessuna UI/slicer.

Candidati sorgente da ispezionare: `app/forma/print_layout.py:Bed`; `app/forma/print_layout.py:arrange`.

Candidati test esistenti: `app/tests/test_print_layout.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-10

**Gate:** G6 · **Scheda:** P21 — Auto Arrange (G6) · **Protocollo:** T-P21

**Obiettivo canonico:** Auto Arrange: IDEA-036; prerequisiti G6-04/G6-09.

**Prerequisiti espliciti registrati:** G6-04, G6-09.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P21.01` — Calcolare footprint o bounding box conservativa in mm. Dipendenza locale: Gate e prerequisiti nel piano.
- `P21.02` — Ordinare elementi con algoritmo deterministico e rotazioni consentite. Dipendenza locale: P21.01.
- `P21.03` — Posizionare senza sovrapposizioni e fuori zone escluse. Dipendenza locale: P21.02.
- `P21.04` — Restituire piatti aggiuntivi o elementi non collocabili senza cambiare scala. Dipendenza locale: P21.03.
- `P21.05` — Validare le trasformazioni e confrontare export/slicer.. Dipendenza locale: P21.04.

**Prova richiesta dal protocollo T-P21:** Quattro rettangoli 40×40 su piatto 100×100 con gap 5 e margine 5 entrano senza overlap; pezzo 101 mm non collocato; stesso input stesso layout.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. AABB rettangolare, nessuna UI/slicer.

Candidati sorgente da ispezionare: `app/forma/print_layout.py:Bed`; `app/forma/print_layout.py:arrange`.

Candidati test esistenti: `app/tests/test_print_layout.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-11

**Gate:** G6 · **Scheda:** P22 — Smart Orientation (G6) · **Protocollo:** T-P22

**Obiettivo canonico:** Smart Orientation: IDEA-037; prerequisiti G6-04/G6-09.

**Prerequisiti espliciti registrati:** G6-04, G6-09.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P22.01` — Enumerare orientamenti candidati e normalizzare appoggio a Z0. Dipendenza locale: Gate e prerequisiti nel piano.
- `P22.02` — Calcolare area di contatto, quota massima e proxy overhang. Dipendenza locale: P22.01.
- `P22.03` — Valutare ingombro e punteggio con pesi dichiarati. Dipendenza locale: P22.02.
- `P22.04` — Mostrare alternative e vincoli, applicare trasformazione solo su conferma. Dipendenza locale: P22.03.
- `P22.05` — Verificare nello slicer e confrontare stime con risultato reale.. Dipendenza locale: P22.04.

**Prova richiesta dal protocollo T-P22:** Cubo con faccia protetta: orientamenti che la appoggiano esclusi; candidato eccedente Z rifiutato; riproducibilità del ranking.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-12

**Gate:** G6 · **Scheda:** P23 — Support Analyzer (G6) · **Protocollo:** T-P23

**Obiettivo canonico:** Support Analyzer: IDEA-038; prerequisiti G6-04/G6-11.

**Prerequisiti espliciti registrati:** G6-04, G6-11.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P23.01` — Calcolare normali facce e angolo rispetto al piano. Dipendenza locale: Gate e prerequisiti nel piano.
- `P23.02` — Identificare regioni rivolte verso basso e superfici sospese. Dipendenza locale: P23.01.
- `P23.03` — Separare ponti, contatti e zone potenzialmente supportate mediante euristiche dichiarate. Dipendenza locale: P23.02.
- `P23.04` — Visualizzare overlay e lista aree senza cambiare mesh. Dipendenza locale: P23.03.
- `P23.05` — Confrontare con slicing su fixture e annotare falsi positivi/negativi.. Dipendenza locale: P23.04.

**Prova richiesta dal protocollo T-P23:** Fixture con tetto orizzontale sospeso rilevato e parete verticale non marcata a soglia standard; risultato stabile e misurato.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-13

**Gate:** G6 · **Scheda:** P27 — Print Calibration (G6) · **Protocollo:** T-P27

**Obiettivo canonico:** Print Calibration: IDEA-042; prerequisiti G6-08.

**Prerequisiti espliciti registrati:** G6-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P27.01` — Generare provini misurabili o usare Tolerance Lab. Dipendenza locale: Gate e prerequisiti nel piano.
- `P27.02` — Acquisire misure ripetute e calcolare errore per asse con dispersione. Dipendenza locale: P27.01.
- `P27.03` — Proporre compensazione scalare o offset separato con ambito esplicito. Dipendenza locale: P27.02.
- `P27.04` — Applicare a copia e mostrare quote modificate senza cambiare originale. Dipendenza locale: P27.03.
- `P27.05` — Stampare provino di verifica e invalidare profilo a cambio materiale/configurazione.. Dipendenza locale: P27.04.

**Prova richiesta dal protocollo T-P27:** Nominale 20, misurato 19,8: fattore 20/19,8; misure zero/incoerenti rifiutate; verifica fisica separata.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G6-14

**Gate:** G6 · **Scheda:** P36 — End-to-end stampa e regressione (G6) · **Protocollo:** T-P36

**Obiettivo canonico:** End-to-end stampa e regressione: IDEA-051; prerequisiti G6-05/G6-06.

**Prerequisiti espliciti registrati:** G6-05, G6-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-bambu-integration-specialist. **REVIEW:** morphix-bambu-integration-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P36.01` — Automatizzare pipeline import fino a file riletto e confrontare snapshot. Dipendenza locale: Gate e prerequisiti nel piano.
- `P36.02` — Verificare misure, colori e organizzazione parti. Dipendenza locale: P36.01.
- `P36.03` — Aprire in slicer supportato e conservare versione/progetto slicing. Dipendenza locale: P36.02.
- `P36.04` — Stampare provini e misurare con configurazione annotata. Dipendenza locale: P36.03.
- `P36.05` — Ripetere dopo cambi kernel o exporter e registrare differenze.. Dipendenza locale: P36.04.

**Prova richiesta dal protocollo T-P36:** Almeno 5 fixture nominali e 5 negative; STL/3MF validi, slicer senza riparazione obbligatoria per casi approvati; stampa e misure separate.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-01

**Gate:** G7 · **Scheda:** U01 — Viewport 3D e camera (G7) · **Protocollo:** T-U01

**Obiettivo canonico:** WebGL reale: orbita, zoom, pan, ortografica/prospettiva, cubo vista, luci, griglia, selezione/raycast, isolamento, clipping e wireframe.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-rendering-engineer. **REVIEW:** morphix-3d-rendering-engineer, morphix-3d-ux-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `U01.01` — Renderer WebGL/Three.js candidato; separa scene render da kernel, mapping ID entità→mesh. Dipendenza locale: Gate e prerequisiti nel piano.
- `U01.02` — Orbit/pan/zoom, fit, cubo vista, proiezione ortografica/prospettica, illuminazione studio, griglia, assi, isolamento e wireframe. Dipendenza locale: U01.01.
- `U01.03` — Raycast seleziona ID stabile; highlight e misura in coordinate mondo; clipping solo vista salvo comando taglio esplicito. Dipendenza locale: U01.02.
- `U01.04` — Vista esplosa interpola pose visuali; simulazione visuale non esporta pose non approvate. Dipendenza locale: U01.03.
- `U01.05` — Dispose texture e buffer; context loss ricrea scena dall’ultima revisione; LOD mai esportato. Dipendenza locale: U01.04.

**Prova richiesta dal protocollo T-U01:** Selezionare parte nascosta/visibile, fit modello 1/100 mm, switch proiezione, clipping e explode senza alterare hash produzione; context loss e ripristino.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. UI e persistenza prototipali; non tutti i comandi o recovery verificati.

Candidati sorgente da ispezionare: `app/server.py:None`; `app/web/app.js:None`; `app/web/index.html:None`.

Candidati test esistenti: `verifica.py`, `docs/development/TEST_BROWSER_V9.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-02

**Gate:** G7 · **Scheda:** U02 — Comandi di modellazione e misurazione (G7) · **Protocollo:** T-U02

**Obiettivo canonico:** Manipolazione X/Y/Z, trasformazioni numeriche, snapping, allineamento, grouping, booleane, undo/redo; tutte modificano la geometria/revisione reale.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-ux-specialist. **REVIEW:** morphix-3d-ux-specialist, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `U02.01` — Preview drag visuale e conferma singolo comando; validate parametri, matrice non singolare, bound e dipendenze. Dipendenza locale: Gate e prerequisiti nel piano.
- `U02.02` — Move/rotate/scale, duplicate, delete, group, align, mirror, array, booleane; scale modifica quote funzionali e richiede revalidazione. Dipendenza locale: U02.01.
- `U02.03` — Misura punto-punto in coordinate mondo, bounds e sezione; distanza minima non confusa con misura superficiale. Dipendenza locale: U02.02.
- `U02.04` — Undo/redo su stack deterministico; nuovo comando dopo undo elimina ramo redo salvo snapshot versionato. Dipendenza locale: U02.03.
- `U02.05` — Aggiorna inspector contestuale; libreria visuale con miniature della mesh reale, ricerca, filtro compatibilità. Dipendenza locale: U02.04.

**Prova richiesta dal protocollo T-U02:** Cubo 10 mm traslato 5 mm, scala 2×→20 mm, specchio mantiene volume positivo, undo ripristina hash geometria; delete asset referenziato chiede conferma.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. UI e persistenza prototipali; non tutti i comandi o recovery verificati.

Candidati sorgente da ispezionare: `app/server.py:None`; `app/web/app.js:None`; `app/web/index.html:None`.

Candidati test esistenti: `verifica.py`, `docs/development/TEST_BROWSER_V9.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-03

**Gate:** G7 · **Scheda:** U02 — Comandi di modellazione e misurazione (G7) · **Protocollo:** T-U02

**Obiettivo canonico:** Testi/font, forme, SVG, componenti e miniature generate da modelli reali; proprietà contestuali e materiali.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-ux-specialist. **REVIEW:** morphix-3d-ux-specialist, morphix-3d-rendering-engineer, morphix-procedural-generation-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `U02.01` — Preview drag visuale e conferma singolo comando; validate parametri, matrice non singolare, bound e dipendenze. Dipendenza locale: Gate e prerequisiti nel piano.
- `U02.02` — Move/rotate/scale, duplicate, delete, group, align, mirror, array, booleane; scale modifica quote funzionali e richiede revalidazione. Dipendenza locale: U02.01.
- `U02.03` — Misura punto-punto in coordinate mondo, bounds e sezione; distanza minima non confusa con misura superficiale. Dipendenza locale: U02.02.
- `U02.04` — Undo/redo su stack deterministico; nuovo comando dopo undo elimina ramo redo salvo snapshot versionato. Dipendenza locale: U02.03.
- `U02.05` — Aggiorna inspector contestuale; libreria visuale con miniature della mesh reale, ricerca, filtro compatibilità. Dipendenza locale: U02.04.

**Prova richiesta dal protocollo T-U02:** Cubo 10 mm traslato 5 mm, scala 2×→20 mm, specchio mantiene volume positivo, undo ripristina hash geometria; delete asset referenziato chiede conferma.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. UI e persistenza prototipali; non tutti i comandi o recovery verificati.

Candidati sorgente da ispezionare: `app/server.py:None`; `app/web/app.js:None`; `app/web/index.html:None`.

Candidati test esistenti: `verifica.py`, `docs/development/TEST_BROWSER_V9.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-04

**Gate:** G7 · **Scheda:** U01 — Viewport 3D e camera (G7) · **Protocollo:** T-U01

**Obiettivo canonico:** Viste esplose, misure, modalità Crea/Precisione/Stampa; controlli geometrici, collisioni e gestione revisioni stale.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-rendering-engineer. **REVIEW:** morphix-3d-rendering-engineer, morphix-computational-geometry-engineer, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `U01.01` — Renderer WebGL/Three.js candidato; separa scene render da kernel, mapping ID entità→mesh. Dipendenza locale: Gate e prerequisiti nel piano.
- `U01.02` — Orbit/pan/zoom, fit, cubo vista, proiezione ortografica/prospettica, illuminazione studio, griglia, assi, isolamento e wireframe. Dipendenza locale: U01.01.
- `U01.03` — Raycast seleziona ID stabile; highlight e misura in coordinate mondo; clipping solo vista salvo comando taglio esplicito. Dipendenza locale: U01.02.
- `U01.04` — Vista esplosa interpola pose visuali; simulazione visuale non esporta pose non approvate. Dipendenza locale: U01.03.
- `U01.05` — Dispose texture e buffer; context loss ricrea scena dall’ultima revisione; LOD mai esportato. Dipendenza locale: U01.04.

**Prova richiesta dal protocollo T-U01:** Selezionare parte nascosta/visibile, fit modello 1/100 mm, switch proiezione, clipping e explode senza alterare hash produzione; context loss e ripristino.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. UI e persistenza prototipali; non tutti i comandi o recovery verificati.

Candidati sorgente da ispezionare: `app/server.py:None`; `app/web/app.js:None`; `app/web/index.html:None`.

Candidati test esistenti: `verifica.py`, `docs/development/TEST_BROWSER_V9.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-05

**Gate:** G7 · **Scheda:** Q01 — Benchmark, collaudo e rilascio personale (G6/G7/G10) · **Protocollo:** T-Q01

**Obiettivo canonico:** Prestazioni: 60 FPS target su scene standard, risposta <=100 ms target, generazione standard <=3 s dopo vettori; registrare dispositivo/scena, p95, memoria, perdita contesto e recupero.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-performance-engineer. **REVIEW:** morphix-performance-engineer, morphix-3d-rendering-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `Q01.01` — Benchmark: scena 100k triangoli, orbita 30 s dopo warm-up, 20 job standard per generazione/export; misurare frame time e p95 input. Dipendenza locale: Gate e prerequisiti nel piano.
- `Q01.02` — Stress: 20 foto, 50 aperture, modifiche rapide, cancel/stale, perdita contesto, quota piena; registrare RAM di picco e trend. Dipendenza locale: Q01.01.
- `Q01.03` — Target 60 FPS desktop, feedback p95 ≤100 ms, generazione 4 colori dopo vettori ≤3 s p95, export standard ≤5 s p95; investigare long task >50 ms e regressioni >20%. Dipendenza locale: Q01.02.
- `Q01.04` — Slicer: controlla quote/parti/materiali e layer, salva screenshot; stampa almeno forma semplice, foro, curva, multicolore e campioni meccanici pertinenti. Dipendenza locale: Q01.03.
- `Q01.05` — Verifica installazione pulita, backup/restore, migrazione; gate passa soltanto con evidenze e approvazione utente; distribuzione locale unica. Dipendenza locale: Q01.04.

**Prova richiesta dal protocollo T-Q01:** Nessun difetto critico o perdita dati; 3 ripetizioni per quote meccaniche; foto, calibro, materiale e profilo annotati; ogni target misurato o gate BLOCKED.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Baseline locale e campioni, non lock multipiattaforma, corpus completo o property testing.

Candidati sorgente da ispezionare: `verifica.py:None`; `scripts/verify_development.py:None`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-06

**Gate:** G7 · **Scheda:** N01 — Mesh Doctor (G7) · **Protocollo:** T-N01

**Obiettivo canonico:** Mesh Doctor: IDEA-001; prerequisiti G0-04/G7-04.

**Prerequisiti espliciti registrati:** G0-04, G7-04.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-mesh-repair-specialist. **REVIEW:** morphix-mesh-repair-specialist, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N01.01` — Classificare bordi aperti, facce duplicate, triangoli degeneri, orientamento, intersezioni e contatti; restituire ID facce e coordinate. Dipendenza locale: Gate e prerequisiti nel piano.
- `N01.02` — Disegnare overlay selezionabile e zoom sulla regione; distinguere errore, avviso e controllo non disponibile. Dipendenza locale: N01.01.
- `N01.03` — Proporre riparazioni individuali su copia: deduplica, orientamento o chiusura solo di bordi confermati; preservare fori progettati. Dipendenza locale: N01.02.
- `N01.04` — Calcolare delta di volume, bounds, componenti e superficie; richiedere conferma per ogni modifica irreversibile. Dipendenza locale: N01.03.
- `N01.05` — Rivalidare il risultato e salvare una nuova revisione annullabile; bloccare export approvato se permane un errore. Dipendenza locale: N01.04.

**Prova richiesta dal protocollo T-N01:** Fixture: cubo aperto, faccia duplicata, foro intenzionale, guscio invertito, solidi interpenetranti; localizzare tutti i difetti attesi o segnalare controllo bloccato. Riparazione nominale: zero bordi aperti e nessun foro intenzionale chiuso; undo ripristina hash.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Validatore parziale; riparazione Mesh Doctor non dimostrata.

Candidati sorgente da ispezionare: `app/forma/geometry_qa.py:validate`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-07

**Gate:** G7 · **Scheda:** N03 — Printability Heatmap (G7) · **Protocollo:** T-N03

**Obiettivo canonico:** Printability Heatmap: IDEA-003; prerequisiti G6-04/G7-04.

**Prerequisiti espliciti registrati:** G6-04, G7-04.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N03.01` — Selezionare metodo geometrico per stima spessore; registrare risoluzione, errore stimato e regioni non valutabili. Dipendenza locale: Gate e prerequisiti nel piano.
- `N03.02` — Stimare spessore e inclinazione rispetto al piano; separare pareti sottili da sbalzi e possibili isole sospese. Dipendenza locale: N03.01.
- `N03.03` — Visualizzare overlay con scala in mm/gradi, legenda, tooltip e possibilità di isolare regioni. Dipendenza locale: N03.02.
- `N03.04` — Confrontare soglie del profilo e permettere suggerimenti di modifica, mai correzione automatica silenziosa. Dipendenza locale: N03.03.
- `N03.05` — Aggiornare il report per revisione e orientamento; non riusare risultati obsoleti. Dipendenza locale: N03.04.

**Prova richiesta dal protocollo T-N03:** Fixture con pareti 0,4/0,8/1,6 mm e facce a 30/45/60 gradi: stime di riferimento entro 0,10 mm per zone planari e 2 gradi; segnalare zone non affidabili; orientamento cambiato invalida overlay.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-08

**Gate:** G7 · **Scheda:** N05 — Parametric Timeline (G7) · **Protocollo:** T-N05

**Obiettivo canonico:** Parametric Timeline: IDEA-005; prerequisiti G5-03/G1-02/G7-02.

**Prerequisiti espliciti registrati:** G5-03, G1-02, G7-02.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-procedural-generation-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N05.01` — Definire nodi con input/output, parametri, versione algoritmo, hash e dipendenze esplicite. Dipendenza locale: Gate e prerequisiti nel piano.
- `N05.02` — Validare aciclicità e unità; ordinare topologicamente il grafo e costruire chiavi cache deterministiche. Dipendenza locale: N05.01.
- `N05.03` — Esporre timeline modificabile; aggiornare solo nodi dipendenti e annullare job obsoleti. Dipendenza locale: N05.02.
- `N05.04` — Gestire errore a metà rigenerazione con rollback all’ultima revisione valida e diagnostica sul nodo. Dipendenza locale: N05.03.
- `N05.05` — Persistenza e migrazioni: riaprire il grafo, confrontare rigenerazione incrementale e completa. Dipendenza locale: N05.04.

**Prova richiesta dal protocollo T-N05:** Cambiare altezza 3→5 mm in una catena estrusione/taglio: bounds e volume equivalenti alla rigenerazione completa entro soglia kernel; rifiutare ciclo, risorsa mancante e job stale; undo ripristina revisione.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-09

**Gate:** G7 · **Scheda:** N06 — Model Compare (G7) · **Protocollo:** T-N06

**Obiettivo canonico:** Model Compare: IDEA-006; prerequisiti G1-03/G7-04.

**Prerequisiti espliciti registrati:** G1-03, G7-04.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-geometry-auditor, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N06.01` — Leggere due snapshot immutabili, elencare parti aggiunte/rimosse e materiali cambiati. Dipendenza locale: Gate e prerequisiti nel piano.
- `N06.02` — Confrontare bounding box, volume e trasformazioni in coordinate comuni; allineamento manuale o dichiarato. Dipendenza locale: N06.01.
- `N06.03` — Campionare distanza bidirezionale tra superfici con metodo e densità registrati; non alterare geometrie. Dipendenza locale: N06.02.
- `N06.04` — Mostrare overlay, delta numerici e regioni interessate; consentire confronto visivo affiancato. Dipendenza locale: N06.03.
- `N06.05` — Salvare report con revisioni, unità, soglie e metodo; invalidare se cambia uno snapshot. Dipendenza locale: N06.04.

**Prova richiesta dal protocollo T-N06:** Due cubi da 10 mm e uno traslato di 1 mm: delta bounds noto e volume invariato; auto-confronto nullo entro 0,05 mm; rilevare cambio colore e parte rimossa; nessuna modifica sorgenti.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-10

**Gate:** G7 · **Scheda:** N09 — Reference Workspace (G7) · **Protocollo:** T-N09

**Obiettivo canonico:** Reference Workspace: IDEA-009; prerequisiti G2-03/G3-03/G7-01.

**Prerequisiti espliciti registrati:** G2-03, G3-03, G7-01.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-ux-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N09.01` — Importare e conservare gli originali tramite asset ID/hash; creare proxy solo per rendering. Dipendenza locale: Gate e prerequisiti nel piano.
- `N09.02` — Disporre immagini affiancate o su piani frontale/laterale/superiore orientabili. Dipendenza locale: N09.01.
- `N09.03` — Calibrare con due punti e distanza in mm; rifiutare distanza nulla e indicare prospettiva non calibrata. Dipendenza locale: N09.02.
- `N09.04` — Gestire visibilità, opacità, blocco e snapping esplicito; mantenere i riferimenti separati da solidi. Dipendenza locale: N09.03.
- `N09.05` — Persistenza e ripristino delle pose; escludere tutti i piani reference dall’export geometrico. Dipendenza locale: N09.04.

**Prova richiesta dal protocollo T-N09:** Tre immagini e segmento noto 50 mm: scala verificata entro 0,05 mm nel piano calibrato; hash originali identici dopo riapertura; nessuna faccia reference in STL/3MF.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-11

**Gate:** G7 · **Scheda:** N14 — Command Palette (G7) · **Protocollo:** T-N14

**Obiettivo canonico:** Command Palette: IDEA-014; prerequisiti G1-01/G7-02.

**Prerequisiti espliciti registrati:** G1-01, G7-02.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-3d-ux-specialist. **REVIEW:** morphix-3d-ux-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N14.01` — Generare indice dai comandi implementati, con nome, alias, categoria, prerequisiti e scorciatoie. Dipendenza locale: Gate e prerequisiti nel piano.
- `N14.02` — Mostrare palette Ctrl/Cmd+K con ricerca, selezione tastiera, focus e chiusura Escape. Dipendenza locale: N14.01.
- `N14.03` — Filtrare per modalità, oggetto selezionato e disponibilità; spiegare disabilitazione. Dipendenza locale: N14.02.
- `N14.04` — Eseguire lo stesso comando tipizzato della UI senza duplicare logica; conferma per operazioni distruttive. Dipendenza locale: N14.03.
- `N14.05` — Misurare latenza e testare tastiera, focus, undo/redo e conflitti di shortcut. Dipendenza locale: N14.04.

**Prova richiesta dal protocollo T-N14:** Su catalogo fixture da 100 comandi ricerca p95 ≤100 ms sul dispositivo dichiarato; comando disabilitato non eseguibile; focus torna al viewport; comando sconosciuto assente.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-12

**Gate:** G7 · **Scheda:** P01 — Sketch Studio (G7) · **Protocollo:** T-P01

**Obiettivo canonico:** Sketch Studio: IDEA-016; prerequisiti G7-02/G7-08.

**Prerequisiti espliciti registrati:** G7-02, G7-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P01.01` — Creare entità linea/arco/Bezier con ID e piano di lavoro. Dipendenza locale: Gate e prerequisiti nel piano.
- `P01.02` — Risolvere vincoli coincidenza, parallelismo, perpendicolarità, tangenza e quote con residui espliciti. Dipendenza locale: P01.01.
- `P01.03` — Evidenziare gradi di libertà e vincoli incompatibili senza spostamenti silenziosi. Dipendenza locale: P01.02.
- `P01.04` — Convertire solo profili chiusi non autointersecanti in facce ed estrusioni. Dipendenza locale: P01.03.
- `P01.05` — Salvare vincoli, undo e rigenerare tutte le dipendenze.. Dipendenza locale: P01.04.

**Prova richiesta dal protocollo T-P01:** Rettangolo quotato 40×20 estruso 5 mm: volume 4000 mm³ entro 0,1%, quote ±0,05 mm; vincoli contraddittori e profilo aperto rifiutati.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-13

**Gate:** G7 · **Scheda:** P02 — Sculpt Studio (G7) · **Protocollo:** T-P02

**Obiettivo canonico:** Sculpt Studio: IDEA-017; prerequisiti G7-01/G7-06.

**Prerequisiti espliciti registrati:** G7-01, G7-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-modeling-specialist. **REVIEW:** morphix-3d-modeling-specialist, morphix-mesh-repair-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P02.01` — Definire picking, topologia locale, spazio mondo e maschera. Dipendenza locale: Gate e prerequisiti nel piano.
- `P02.02` — Implementare pennelli inflate, smooth e grab con limite di spostamento. Dipendenza locale: P02.01.
- `P02.03` — Applicare remesh locale opzionale su copia preservando bordo e colori. Dipendenza locale: P02.02.
- `P02.04` — Controllare volume, normali e autointersezioni dopo stroke, con undo. Dipendenza locale: P02.03.
- `P02.05` — Separare anteprima GPU dal commit geometrico e misurare p95.. Dipendenza locale: P02.04.

**Prova richiesta dal protocollo T-P02:** Su sfera fixture stroke deterministico, simmetria entro 0,05 mm e undo identico all'hash iniziale; mesh non valida non approvabile.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-14

**Gate:** G7 · **Scheda:** P03 — Surface Studio (G7) · **Protocollo:** T-P03

**Obiettivo canonico:** Surface Studio: IDEA-018; prerequisiti G0-05/G7-08/G7-12.

**Prerequisiti espliciti registrati:** G0-05, G7-08, G7-12.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P03.01` — Selezionare backend B-rep o mesh e documentare capacità. Dipendenza locale: Gate e prerequisiti nel piano.
- `P03.02` — Implementare sweep, loft e rivoluzione con corrispondenza delle sezioni. Dipendenza locale: P03.01.
- `P03.03` — Controllare orientamento delle curve, cuspidi, twist e giunzioni. Dipendenza locale: P03.02.
- `P03.04` — Chiudere o ispessire superficie prima di esportare come solido. Dipendenza locale: P03.03.
- `P03.05` — Misurare deviazione tra superficie e mesh esportata.. Dipendenza locale: P03.04.

**Prova richiesta dal protocollo T-P03:** Loft tra due cerchi di raggio 10 e 20 distanti 30 mm: volume tronco di cono entro 0,5%; profili incompatibili segnalati.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-15

**Gate:** G7 · **Scheda:** P04 — Model Modifier (G7) · **Protocollo:** T-P04

**Obiettivo canonico:** Model Modifier: IDEA-019; prerequisiti G7-02/G7-08.

**Prerequisiti espliciti registrati:** G7-02, G7-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-modeling-specialist. **REVIEW:** morphix-3d-modeling-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P04.01` — Definire bend, twist e taper in coordinate locali con unità esplicite. Dipendenza locale: Gate e prerequisiti nel piano.
- `P04.02` — Applicare trasformazioni ai vertici o superfici sulla revisione di anteprima. Dipendenza locale: P04.01.
- `P04.03` — Proteggere punti di collegamento oppure rigenerarli con conferma. Dipendenza locale: P04.02.
- `P04.04` — Validare orientamento, volume e collisioni, controllare Jacobiano/deformazioni degeneri. Dipendenza locale: P04.03.
- `P04.05` — Commit non distruttivo, undo, ripetibilità e confronto versione.. Dipendenza locale: P04.04.

**Prova richiesta dal protocollo T-P04:** Twist 0 restituisce geometria equivalente; twist 90° su barra fixture mantiene le sezioni previste e niente autointersezioni; annullamento ripristina la revisione.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-16

**Gate:** G7 · **Scheda:** P05 — Smart Hollow (G7) · **Protocollo:** T-P05

**Obiettivo canonico:** Smart Hollow: IDEA-020; prerequisiti G0-03/G7-06.

**Prerequisiti espliciti registrati:** G0-03, G7-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-mesh-repair-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P05.01` — Determinare metodo offset interno supportato dal kernel. Dipendenza locale: Gate e prerequisiti nel piano.
- `P05.02` — Sottrarre il volume interno preservando zone protette e pareti. Dipendenza locale: P05.01.
- `P05.03` — Aggiungere aperture di drenaggio/accesso solo se richieste. Dipendenza locale: P05.02.
- `P05.04` — Misurare spessore e cavità e segnalare zone irrisolvibili. Dipendenza locale: P05.03.
- `P05.05` — Rileggere export e verificare orientamento dei gusci interni.. Dipendenza locale: P05.04.

**Prova richiesta dal protocollo T-P05:** Cubo 30 mm con cavità 26 mm: volume 9424 mm³ entro 0,1%; spessore 2 mm ±0,05; offset impossibile rifiutato.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-17

**Gate:** G7 · **Scheda:** P06 — Pattern Studio (G7) · **Protocollo:** T-P06

**Obiettivo canonico:** Pattern Studio: IDEA-021; prerequisiti G7-02/G7-08.

**Prerequisiti espliciti registrati:** G7-02, G7-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P06.01` — Definire pattern lineare, circolare, lungo percorso e orientamento tangente. Dipendenza locale: Gate e prerequisiti nel piano.
- `P06.02` — Generare trasformazioni deterministiche con ID persistenti. Dipendenza locale: P06.01.
- `P06.03` — Supportare istanze collegate e copie indipendenti. Dipendenza locale: P06.02.
- `P06.04` — Controllare sovrapposizioni, limiti di memoria e invalidità del percorso. Dipendenza locale: P06.03.
- `P06.05` — Commit parametrico e generazione delle geometrie reali per l'export.. Dipendenza locale: P06.04.

**Prova richiesta dal protocollo T-P06:** Quattro fori equidistanti su cerchio R20 con distanza angolare 90° e centri ±0,05 mm; conteggio zero e percorso degenere rifiutati.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-18

**Gate:** G7 · **Scheda:** P07 — Texture Studio (G7) · **Protocollo:** T-P07

**Obiettivo canonico:** Texture Studio: IDEA-022; prerequisiti G5-03/G7-06.

**Prerequisiti espliciti registrati:** G5-03, G7-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-modeling-specialist. **REVIEW:** morphix-3d-modeling-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P07.01` — Separare texture visiva da rilievo geometrico. Dipendenza locale: Gate e prerequisiti nel piano.
- `P07.02` — Mappare coordinate UV o proiezione locale e controllare distorsioni. Dipendenza locale: P07.01.
- `P07.03` — Generare dettagli reali con budget di triangoli e spessore minimo. Dipendenza locale: P07.02.
- `P07.04` — Rifinire transizioni ai bordi e proteggere sedi funzionali. Dipendenza locale: P07.03.
- `P07.05` — Validare solidi e misurare altezza/periodo sulla mesh riletta.. Dipendenza locale: P07.04.

**Prova richiesta dal protocollo T-P07:** Su piastra 40×40 rilievo periodico 1 mm ±0,05 e passo 4 mm ±0,05; zone protette immutate; export include rilievi.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-19

**Gate:** G7 · **Scheda:** P09 — Parametric Templates (G7) · **Protocollo:** T-P09

**Obiettivo canonico:** Parametric Templates: IDEA-024; prerequisiti G1-03/G7-08.

**Prerequisiti espliciti registrati:** G1-03, G7-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P09.01` — Selezionare parametri esposti, valori default, unità e intervalli. Dipendenza locale: Gate e prerequisiti nel piano.
- `P09.02` — Serializzare grafo dipendenze e hash asset in template versionato. Dipendenza locale: P09.01.
- `P09.03` — Creare istanza indipendente con ID nuovi e migrazione schema. Dipendenza locale: P09.02.
- `P09.04` — Rigenerare in modo deterministico e bloccare cicli/valori non validi. Dipendenza locale: P09.03.
- `P09.05` — Testare esportazione, condivisione locale e ripristino.. Dipendenza locale: P09.04.

**Prova richiesta dal protocollo T-P09:** Due istanze 30 e 60 mm si rigenerano indipendentemente, template e asset originali invariati; ciclo e asset mancante rilevati.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-20

**Gate:** G7 · **Scheda:** P37 — Regressione grafica e performance (G7) · **Protocollo:** T-P37

**Obiettivo canonico:** Regressione grafica e performance: IDEA-052; prerequisiti G7-01/G7-05.

**Prerequisiti espliciti registrati:** G7-01, G7-05.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-ux-specialist. **REVIEW:** morphix-3d-ux-specialist, morphix-performance-engineer, morphix-3d-rendering-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P37.01` — Definire scene e dimensioni viewport riproducibili. Dipendenza locale: Gate e prerequisiti nel piano.
- `P37.02` — Automatizzare screenshot con camera fissa e tolleranza antialias. Dipendenza locale: P37.01.
- `P37.03` — Misurare p50/p95 frame, latenza, CPU/GPU/RAM e durata generazione. Dipendenza locale: P37.02.
- `P37.04` — Testare cambio contesto, crash GPU, annullamento e memory leak. Dipendenza locale: P37.03.
- `P37.05` — Confrontare prima/dopo e bloccare regressioni oltre soglia approvata.. Dipendenza locale: P37.04.

**Prova richiesta dal protocollo T-P37:** Target 60 FPS scene standard, p95 input ≤100 ms e generazione ≤3 s secondo fixture; nessuna crescita RAM persistente >10% dopo 20 cicli target.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-21

**Gate:** G7 · **Scheda:** R02 — Pattern & Lattice — estensione Pattern Studio (G7) · **Protocollo:** T-R02

**Obiettivo canonico:** Pattern & Lattice — estensione Pattern Studio: IDEA-055; prerequisiti G5-05/G7-17/G7-06.

**Prerequisiti espliciti registrati:** G5-05, G7-17, G7-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-computational-geometry-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R02.01` — Riutilizzare Pattern Studio e definire celle reticolari, alveolari e Voronoi con parametri fisici. Dipendenza locale: Gate e prerequisiti nel piano.
- `R02.02` — Generare reti 2D/3D e limitare il numero di celle prima di allocare memoria. Dipendenza locale: R02.01.
- `R02.03` — Intersecare con dominio, unire nodi e mantenere spessori/giunti; distinguere reticolo interno, superficie e traforo. Dipendenza locale: R02.02.
- `R02.04` — Mostrare preview LOD e mappe spessori; supportare undo e ripristino senza alterare originale. Dipendenza locale: R02.03.
- `R02.05` — Verificare mesh chiuse, nodi, volume, pareti e export; stampare coupon di almeno tre tipi. Dipendenza locale: R02.04.

**Prova richiesta dal protocollo T-R02:** Fixture cubo con 3 tipi di cella e 3 passi: quote nominali, nessun frammento indesiderato, limiti memoria e pareti minime verificati; coupon fisici con esito registrato.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-22

**Gate:** G7 · **Scheda:** R09 — Modifica universale mesh — estensione editor (G7) · **Protocollo:** T-R09

**Obiettivo canonico:** Modifica universale mesh — estensione editor: IDEA-062; prerequisiti G0-03/G7-06/G7-13/G7-15/G7-18.

**Prerequisiti espliciti registrati:** G0-03, G7-06, G7-13, G7-15, G7-18.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-mesh-repair-specialist. **REVIEW:** morphix-mesh-repair-specialist, morphix-3d-modeling-specialist, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R09.01` — Mappare selezione regioni/superfici e rilevare feature riconoscibili con confidence. Dipendenza locale: Gate e prerequisiti nel piano.
- `R09.02` — Integrare cancellazione, foro, chiusura, taglio, fusione e levigatura con validazione. Dipendenza locale: R09.01.
- `R09.03` — Aggiungere modifica facce riconoscibili, morphing, proiezione, incisione su curve e inserimento connettori. Dipendenza locale: R09.02.
- `R09.04` — Mostrare delta e preservare dettagli; undo/redo e annullamento su copia. Dipendenza locale: R09.03.
- `R09.05` — Collaudare mesh nominali, aperte, degenerate e non riconoscibili; rilettura export. Dipendenza locale: R09.04.

**Prova richiesta dal protocollo T-R09:** Fixture con foro e taglio a misura, fusione senza facce interne, limite deviazione levigatura dichiarato; nessuna promessa di recupero CAD da mesh arbitraria.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G7-23

**Gate:** G7 · **Scheda:** R10 — Color Painting e separazione geometrica (G7) · **Protocollo:** T-R10

**Obiettivo canonico:** Color Painting e separazione geometrica: IDEA-063; prerequisiti G3-04/G5-02/G7-01/G7-18/G6-02.

**Prerequisiti espliciti registrati:** G3-04, G5-02, G7-01, G7-18, G6-02.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-rendering-engineer. **REVIEW:** morphix-3d-rendering-engineer, morphix-3d-file-format-specialist, morphix-bambu-integration-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R10.01` — Implementare pennello, riempimento regioni, selezione, maschere e texture importate. Dipendenza locale: Gate e prerequisiti nel piano.
- `R10.02` — Persistenza del colore per faccia o regione su revisione; conservare colore originale. Dipendenza locale: R10.01.
- `R10.03` — Separare materiali in volumi stampabili dove geometricamente fattibile; controllare contatti e spessori. Dipendenza locale: R10.02.
- `R10.04` — Collegare Material Studio e mapping AMS esistente, distinguendo colore visivo da filamento. Dipendenza locale: R10.03.
- `R10.05` — Validare 3MF, parti, colori e undo; verificare slicer con profilo reale. Dipendenza locale: R10.04.

**Prova richiesta dal protocollo T-R10:** Fixture multicolore con mapping corretto e nessun gap/overlap oltre soglia dichiarata; round-trip 3MF e slicer con colori verificati.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G8-01

**Gate:** G8 · **Scheda:** M01 — Clicker: profilo switch e coupon (G8) · **Protocollo:** T-M01

**Obiettivo canonico:** Misurare uno switch reale, datasheet, stelo, clip, corsa, ingombro; profilo parametrico e provini tolleranza.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-cad-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M01.01` — Registrare misure nominali e almeno 3 letture delle quote critiche; orientare frame sullo stelo. Dipendenza locale: Gate e prerequisiti nel piano.
- `M01.02` — Definire cavità per dimensione misurata +2c per lato; ritenzione e aperture da geometria reale, non dimensione MX presunta. Dipendenza locale: M01.01.
- `M01.03` — Generare provini con giochi 0,15/0,20/0,25/0,30/0,35 mm per lato da adattare. Dipendenza locale: M01.02.
- `M01.04` — Stampare, misurare, inserire/estrarre switch, annotare forza qualitativa o misurata, danni e gioco. Dipendenza locale: M01.03.
- `M01.05` — Approvare profilo soltanto dopo ritorno libero e assemblaggio; registrare versione e materiale. Dipendenza locale: M01.04.

**Prova richiesta dal protocollo T-M01:** Coupon dimensionali: ingresso e ritenzione senza danni, switch estraibile secondo progetto, stelo libero; nessuna compatibilità universale.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** LEGACY. Solo prototipo storico, meccanica fisica non verificata.

Candidati sorgente da ispezionare: `legacy_clicker/forma/engine.py:build`.

Candidati test esistenti: `legacy_clicker/tests/test_engine.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G8-02

**Gate:** G8 · **Scheda:** M02 — Clicker: base, pulsante e multi-switch (G8) · **Protocollo:** T-M02

**Obiettivo canonico:** Base, alloggiamento, stelo/pulsante, pareti, ritenzione, inserimento/rimozione, corsa libera e collisioni durante pressione.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-computational-geometry-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M02.01` — Costruire cavità con pareti minime, base e ritenzione; collegamento stelo e pulsante come parte separata. Dipendenza locale: Gate e prerequisiti nel piano.
- `M02.02` — Verificare posizione riposo/fondo, percorso della corsa con swept volume conservativo o campioni adattivi; distinguere contatto previsto da collisione. Dipendenza locale: M02.01.
- `M02.03` — Per STL importato: orienta, taglia con piano, verifica sezioni e pareti residue; se manca volume utile, blocca e suggerisci ingrandimento. Dipendenza locale: M02.02.
- `M02.04` — Per multi-switch ripeti per istanza, controlla intersezioni tra sedi e pulsanti; pulsanti indipendenti di default. Dipendenza locale: M02.03.
- `M02.05` — Esporta base/pulsanti separati, escludi switch acquistati; slicing e 1000 pressioni su configurazione campione. Dipendenza locale: M02.04.

**Prova richiesta dal protocollo T-M02:** Prima singolo validato, poi 2/3 switch; prova collisione intenzionale e cavità che perfora fondo; 1000 pressioni senza blocco/rottura come target interno.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** LEGACY. Solo prototipo storico, meccanica fisica non verificata.

Candidati sorgente da ispezionare: `legacy_clicker/forma/engine.py:build`.

Candidati test esistenti: `legacy_clicker/tests/test_engine.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G8-03

**Gate:** G8 · **Scheda:** M02 — Clicker: base, pulsante e multi-switch (G8) · **Protocollo:** T-M02

**Obiettivo canonico:** Immagine/logo/testo o modello importato; rilievi colorati, asole e magneti; divisione del modello e separazione parti.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-image-to-3d-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M02.01` — Costruire cavità con pareti minime, base e ritenzione; collegamento stelo e pulsante come parte separata. Dipendenza locale: Gate e prerequisiti nel piano.
- `M02.02` — Verificare posizione riposo/fondo, percorso della corsa con swept volume conservativo o campioni adattivi; distinguere contatto previsto da collisione. Dipendenza locale: M02.01.
- `M02.03` — Per STL importato: orienta, taglia con piano, verifica sezioni e pareti residue; se manca volume utile, blocca e suggerisci ingrandimento. Dipendenza locale: M02.02.
- `M02.04` — Per multi-switch ripeti per istanza, controlla intersezioni tra sedi e pulsanti; pulsanti indipendenti di default. Dipendenza locale: M02.03.
- `M02.05` — Esporta base/pulsanti separati, escludi switch acquistati; slicing e 1000 pressioni su configurazione campione. Dipendenza locale: M02.04.

**Prova richiesta dal protocollo T-M02:** Prima singolo validato, poi 2/3 switch; prova collisione intenzionale e cavità che perfora fondo; 1000 pressioni senza blocco/rottura come target interno.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** LEGACY. Solo prototipo storico, meccanica fisica non verificata.

Candidati sorgente da ispezionare: `legacy_clicker/forma/engine.py:build`.

Candidati test esistenti: `legacy_clicker/tests/test_engine.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G8-04

**Gate:** G8 · **Scheda:** M02 — Clicker: base, pulsante e multi-switch (G8) · **Protocollo:** T-M02

**Obiettivo canonico:** Switch multipli, posizionamento, orientamento, pulsanti indipendenti, layout e interferenze.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-computational-geometry-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M02.01` — Costruire cavità con pareti minime, base e ritenzione; collegamento stelo e pulsante come parte separata. Dipendenza locale: Gate e prerequisiti nel piano.
- `M02.02` — Verificare posizione riposo/fondo, percorso della corsa con swept volume conservativo o campioni adattivi; distinguere contatto previsto da collisione. Dipendenza locale: M02.01.
- `M02.03` — Per STL importato: orienta, taglia con piano, verifica sezioni e pareti residue; se manca volume utile, blocca e suggerisci ingrandimento. Dipendenza locale: M02.02.
- `M02.04` — Per multi-switch ripeti per istanza, controlla intersezioni tra sedi e pulsanti; pulsanti indipendenti di default. Dipendenza locale: M02.03.
- `M02.05` — Esporta base/pulsanti separati, escludi switch acquistati; slicing e 1000 pressioni su configurazione campione. Dipendenza locale: M02.04.

**Prova richiesta dal protocollo T-M02:** Prima singolo validato, poi 2/3 switch; prova collisione intenzionale e cavità che perfora fondo; 1000 pressioni senza blocco/rottura come target interno.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** LEGACY. Solo prototipo storico, meccanica fisica non verificata.

Candidati sorgente da ispezionare: `legacy_clicker/forma/engine.py:build`.

Candidati test esistenti: `legacy_clicker/tests/test_engine.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G8-05

**Gate:** G8 · **Scheda:** M02 — Clicker: base, pulsante e multi-switch (G8) · **Protocollo:** T-M02

**Obiettivo canonico:** Vista esplosa, simulazione cinematica e stampa/assemblaggio; prove 1.000 pressioni senza blocchi o rotture (obiettivo interno), risultati per profilo reale.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-3d-printing-specialist, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M02.01` — Costruire cavità con pareti minime, base e ritenzione; collegamento stelo e pulsante come parte separata. Dipendenza locale: Gate e prerequisiti nel piano.
- `M02.02` — Verificare posizione riposo/fondo, percorso della corsa con swept volume conservativo o campioni adattivi; distinguere contatto previsto da collisione. Dipendenza locale: M02.01.
- `M02.03` — Per STL importato: orienta, taglia con piano, verifica sezioni e pareti residue; se manca volume utile, blocca e suggerisci ingrandimento. Dipendenza locale: M02.02.
- `M02.04` — Per multi-switch ripeti per istanza, controlla intersezioni tra sedi e pulsanti; pulsanti indipendenti di default. Dipendenza locale: M02.03.
- `M02.05` — Esporta base/pulsanti separati, escludi switch acquistati; slicing e 1000 pressioni su configurazione campione. Dipendenza locale: M02.04.

**Prova richiesta dal protocollo T-M02:** Prima singolo validato, poi 2/3 switch; prova collisione intenzionale e cavità che perfora fondo; 1000 pressioni senza blocco/rottura come target interno.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** LEGACY. Solo prototipo storico, meccanica fisica non verificata.

Candidati sorgente da ispezionare: `legacy_clicker/forma/engine.py:build`.

Candidati test esistenti: `legacy_clicker/tests/test_engine.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G9-01

**Gate:** G9 · **Scheda:** M03 — Flexi: giunto e standard connettori (G9) · **Protocollo:** T-M03

**Obiettivo canonico:** Standard connettori, pose, limiti, quote e tolleranze; prototipi di un tipo di articolazione con più giochi.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M03.01` — Scegli un giunto prigioniero print-in-place; genera due coupon con vincoli di appoggio e giochi per lato espliciti. Dipendenza locale: Gate e prerequisiti nel piano.
- `M03.02` — Allinea frame A e B con T_B=T_A×M×inv(F_B), dove M è accoppiamento registrato; verifica orientamento e limiti. Dipendenza locale: M03.01.
- `M03.03` — Calcola distanza tra superfici mobili e collisioni lungo moto; controlla cattura meccanica e zone di fusione. Dipendenza locale: M03.02.
- `M03.04` — Stampa serie giochi; stacca senza utensili pericolosi, verifica libertà e resistenza con protocollo concordato. Dipendenza locale: M03.03.
- `M03.05` — Dopo un giunto valido, passa a 3 segmenti; scala anatomia senza scalare automaticamente il clearance. Dipendenza locale: M03.04.

**Prova richiesta dal protocollo T-M03:** Tre segmenti senza fusioni, rotazione entro intervallo previsto, nessuna separazione accidentale durante prova definita; verifica almeno tre campioni.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G9-02

**Gate:** G9 · **Scheda:** M03 — Flexi: giunto e standard connettori (G9) · **Protocollo:** T-M03

**Obiettivo canonico:** Tre segmenti print-in-place, slicing, prova separazione e movimento, collisioni lungo l'intervallo di rotazione.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M03.01` — Scegli un giunto prigioniero print-in-place; genera due coupon con vincoli di appoggio e giochi per lato espliciti. Dipendenza locale: Gate e prerequisiti nel piano.
- `M03.02` — Allinea frame A e B con T_B=T_A×M×inv(F_B), dove M è accoppiamento registrato; verifica orientamento e limiti. Dipendenza locale: M03.01.
- `M03.03` — Calcola distanza tra superfici mobili e collisioni lungo moto; controlla cattura meccanica e zone di fusione. Dipendenza locale: M03.02.
- `M03.04` — Stampa serie giochi; stacca senza utensili pericolosi, verifica libertà e resistenza con protocollo concordato. Dipendenza locale: M03.03.
- `M03.05` — Dopo un giunto valido, passa a 3 segmenti; scala anatomia senza scalare automaticamente il clearance. Dipendenza locale: M03.04.

**Prova richiesta dal protocollo T-M03:** Tre segmenti senza fusioni, rotazione entro intervallo previsto, nessuna separazione accidentale durante prova definita; verifica almeno tre campioni.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G9-03

**Gate:** G9 · **Scheda:** M04 — Flexi: creature modulari e conversione (G9) · **Protocollo:** T-M04

**Obiettivo canonico:** Libreria originale di teste/corpi/code/zampe/occhi/ali/accessori con punti di collegamento, versioni e miniature.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-3d-modeling-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M04.01` — Seleziona testa/corpo/coda e segmenti; componi per connessioni compatibili, valuta ingombri e simmetrie. Dipendenza locale: Gate e prerequisiti nel piano.
- `M04.02` — Aggiungi occhi, orecchie, ali, zampe, corna, cappelli, colori, testo e accessori solo se posizione e vincolo validi. Dipendenza locale: M04.01.
- `M04.03` — Regola numero segmenti e dimensione; ricostruisci catena senza cambiare giochi validati; impedisci collisioni. Dipendenza locale: M04.02.
- `M04.04` — Conversione statica assistita: segmenta, posiziona piani e giunti, taglia e aggiungi connettori; mostra regioni non convertibili. Dipendenza locale: M04.03.
- `M04.05` — Simula, esplodi, export posa stampa e stampa creature campione prima di approvazione. Dipendenza locale: M04.04.

**Prova richiesta dal protocollo T-M04:** Tre segmenti, animale 5/10 segmenti, accessorio incompatibile rifiutato; conversione mesh sottile fallisce esplicitamente; prove fisiche dei giunti.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G9-04

**Gate:** G9 · **Scheda:** M04 — Flexi: creature modulari e conversione (G9) · **Protocollo:** T-M04

**Obiettivo canonico:** Composizione modulare, segmenti, proporzioni, colori, accessori, asola/magnete e simulazione; impedire combinazioni incompatibili.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-mechanical-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M04.01` — Seleziona testa/corpo/coda e segmenti; componi per connessioni compatibili, valuta ingombri e simmetrie. Dipendenza locale: Gate e prerequisiti nel piano.
- `M04.02` — Aggiungi occhi, orecchie, ali, zampe, corna, cappelli, colori, testo e accessori solo se posizione e vincolo validi. Dipendenza locale: M04.01.
- `M04.03` — Regola numero segmenti e dimensione; ricostruisci catena senza cambiare giochi validati; impedisci collisioni. Dipendenza locale: M04.02.
- `M04.04` — Conversione statica assistita: segmenta, posiziona piani e giunti, taglia e aggiungi connettori; mostra regioni non convertibili. Dipendenza locale: M04.03.
- `M04.05` — Simula, esplodi, export posa stampa e stampa creature campione prima di approvazione. Dipendenza locale: M04.04.

**Prova richiesta dal protocollo T-M04:** Tre segmenti, animale 5/10 segmenti, accessorio incompatibile rifiutato; conversione mesh sottile fallisce esplicitamente; prove fisiche dei giunti.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G9-05

**Gate:** G9 · **Scheda:** M04 — Flexi: creature modulari e conversione (G9) · **Protocollo:** T-M04

**Obiettivo canonico:** Conversione assistita di modello statico: segmentazione, tagli e connettori; non promettere conversione arbitraria perfetta.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mesh-repair-specialist. **REVIEW:** morphix-mesh-repair-specialist, morphix-mechanical-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `M04.01` — Seleziona testa/corpo/coda e segmenti; componi per connessioni compatibili, valuta ingombri e simmetrie. Dipendenza locale: Gate e prerequisiti nel piano.
- `M04.02` — Aggiungi occhi, orecchie, ali, zampe, corna, cappelli, colori, testo e accessori solo se posizione e vincolo validi. Dipendenza locale: M04.01.
- `M04.03` — Regola numero segmenti e dimensione; ricostruisci catena senza cambiare giochi validati; impedisci collisioni. Dipendenza locale: M04.02.
- `M04.04` — Conversione statica assistita: segmenta, posiziona piani e giunti, taglia e aggiungi connettori; mostra regioni non convertibili. Dipendenza locale: M04.03.
- `M04.05` — Simula, esplodi, export posa stampa e stampa creature campione prima di approvazione. Dipendenza locale: M04.04.

**Prova richiesta dal protocollo T-M04:** Tre segmenti, animale 5/10 segmenti, accessorio incompatibile rifiutato; conversione mesh sottile fallisce esplicitamente; prove fisiche dei giunti.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G9-06

**Gate:** G9 · **Scheda:** N04 — Smart Assembly (G9) · **Protocollo:** T-N04

**Obiettivo canonico:** Smart Assembly: IDEA-004; prerequisiti G7-02/G9-01.

**Prerequisiti espliciti registrati:** G7-02, G9-01.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N04.01` — Definire schema connettore: ID, tipo, posa locale, asse, ingombro, compatibilità e gradi di libertà. Dipendenza locale: Gate e prerequisiti nel piano.
- `N04.02` — Mostrare punti agganciabili e candidati compatibili; calcolare posa target da frame locale e frame destinazione. Dipendenza locale: N04.01.
- `N04.03` — Applicare snap in anteprima; controllare limiti, interferenze e collegamenti ciclici non supportati. Dipendenza locale: N04.02.
- `N04.04` — Confermare come comando atomico annullabile; aggiornare dipendenze e preservare i solidi sorgente. Dipendenza locale: N04.03.
- `N04.05` — Verificare pose esportate e, per giunti funzionali, stampare e assemblare campioni calibrati. Dipendenza locale: N04.04.

**Prova richiesta dal protocollo T-N04:** Connettori ruotati di 90 gradi: posizione entro 0,05 mm e orientamento entro 0,1 gradi; connettore incompatibile rifiutato; export mantiene pose; prove fisiche separate.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G9-07

**Gate:** G9 · **Scheda:** R03 — Libreria procedurale originale e moduli anatomici (G9) · **Protocollo:** T-R03

**Obiettivo canonico:** Libreria procedurale originale e moduli anatomici: IDEA-056; prerequisiti G5-05/G9-03/G9-04/G9-06.

**Prerequisiti espliciti registrati:** G5-05, G9-03, G9-04, G9-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-3d-modeling-specialist, morphix-mechanical-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R03.01` — Catalogare archetipi originali di teste, occhi, corpi, arti, ali, code, corna e accessori; usare primitive/sweep o asset con licenza verificata. Dipendenza locale: Gate e prerequisiti nel piano.
- `R03.02` — Definire coordinate locali, proporzioni, punti di attacco, classi compatibilità, simmetria e regole di scala. Dipendenza locale: R03.01.
- `R03.03` — Generare varianti riproducibili e registrare hash, origine, licenza, autore e versione per ogni ricetta o mesh. Dipendenza locale: R03.02.
- `R03.04` — Riutilizzare connettori G9 e Component Builder; preview generata dalla geometria effettiva, non foto decorativa. Dipendenza locale: R03.03.
- `R03.05` — Verificare combinazioni nominali/incompatibili, forme chiuse e incastri con provini; conservare esempi originali. Dipendenza locale: R03.04.

**Prova richiesta dal protocollo T-R03:** Almeno 3 archetipi, 3 teste, 3 corpi, 3 code, 3 accessori con combinazioni compatibili misurate e rifiuto degli attacchi incompatibili; evidenza di provenienza per tutti gli asset.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-01

**Gate:** G10 · **Scheda:** X01 — Keychain: portachiavi, QR e NFC (G10) · **Protocollo:** T-X01

**Obiettivo canonico:** Keychain: fori/asole rinforzate, fronte/retro, nomi batch, QR testato fisicamente, sede NFC.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X01.01` — Genera base e decoro fronte/retro; determina foro con centro a distanza ≥ D/2+w da contorno, oppure asola esterna unita con area reale. Dipendenza locale: Gate e prerequisiti nel piano.
- `X01.02` — Controlla spessore residuo e raccordi, rinforza zona se necessario con conferma. Dipendenza locale: X01.01.
- `X01.03` — QR: codifica contenuto, mantieni quiet zone, dimensione modulo coerente col profilo ugello; prova scansione dopo slicing e stampa. Dipendenza locale: X01.02.
- `X01.04` — NFC: cavità da dimensioni reali, gioco e coperchio, segnala necessità inserimento; prova lettura dopo assemblaggio. Dipendenza locale: X01.03.
- `X01.05` — Batch da CSV con nomi univoci e output separati; clicker/giunto solo da profili G8/G9. Dipendenza locale: X01.04.

**Prova richiesta dal protocollo T-X01:** Foro D5 con w2: distanza centro-bordo ≥4,5 mm; foro troppo vicino rifiutato; 10 nomi, QR scansionabile, NFC letto; prova trazione con carico definito prima.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Keychain, Magnet, Tray e Plate sperimentali; non generatori completi.

Candidati sorgente da ispezionare: `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-02

**Gate:** G10 · **Scheda:** X02 — Magnet: sedi e ritenzione (G10) · **Protocollo:** T-X02

**Obiettivo canonico:** Magnet: cavità circolari/rettangolari, ritenzione e inserimento, prove dimensionali e sicurezza piccoli magneti.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-mechanical-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X02.01` — Genera cavità cilindrica o rettangolare con gioco esplicito; profondità misurata, parete residua, accesso inserimento. Dipendenza locale: Gate e prerequisiti nel piano.
- `X02.02` — Definisci orientamento/polarità e posizione se più magneti; segnala interferenze con parti e viti. Dipendenza locale: X02.01.
- `X02.03` — Per inserimento durante stampa indica altezza di pausa da verificare nello slicer, non generare G-code automatico. Dipendenza locale: X02.02.
- `X02.04` — Per coperchio meccanico verifica cattura e montaggio; per colla lascia sede e istruzioni senza supporre tenuta. Dipendenza locale: X02.03.
- `X02.05` — Stampa coupon, misura, prova ritenzione e assemblaggio. Dipendenza locale: X02.04.

**Prova richiesta dal protocollo T-X02:** Magnete misurato Ø10 con gioco 0,2 mm/lato: sede nominale Ø10,4; parete insufficiente blocca; provare ritenzione secondo carico definito.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Keychain, Magnet, Tray e Plate sperimentali; non generatori completi.

Candidati sorgente da ispezionare: `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-03

**Gate:** G10 · **Scheda:** X03 — Logo: font, insegne e luce (G10) · **Protocollo:** T-X03

**Obiettivo canonico:** Logo: font, rilievi/intarsi, scritte e insegne, supporti, LED e cavi; verifica termica/elettrica separata se applicabile.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-cad-engineer, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X03.01` — Shaping testo e outline dei glifi; gestisci fori, kerning, testo curvo e fallback font esplicito. Dipendenza locale: Gate e prerequisiti nel piano.
- `X03.02` — Genera rilievo/incisione/intarsio o lettere singole; base, distanziali e fori di fissaggio parametrizzati. Dipendenza locale: X03.01.
- `X03.03` — Se supera piatto, proponi tagli lontano da dettagli e connettori con quote; mantieni allineamento. Dipendenza locale: X03.02.
- `X03.04` — Per insegna luminosa: volume LED/cavo, diffusore, aperture e coperchio; controlla accesso e distanza dagli elementi. Dipendenza locale: X03.03.
- `X03.05` — Esporta sezioni e parti con ordine di montaggio, verifica leggibilità e incastri. Dipendenza locale: X03.04.

**Prova richiesta dal protocollo T-X03:** Testo A/O/B conserva fori; insegna 300 mm su piatto 250 richiede segmentazione; montaggio campione e lettura fronte/retro.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-04

**Gate:** G10 · **Scheda:** X04 — Figure: statuette e incastri (G10) · **Protocollo:** T-X04

**Obiettivo canonico:** Figure: componenti modulari, pose, accessori, basi, separazione e incastri, verifica di stampa.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-modeling-specialist. **REVIEW:** morphix-3d-modeling-specialist, morphix-procedural-generation-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X04.01` — Componi testa, corpo, arti, capelli, accessori e pose compatibili; conserva origine e proporzioni. Dipendenza locale: Gate e prerequisiti nel piano.
- `X04.02` — Per parte intera verifica unione vera; per assemblaggio usa piani taglio e connettori con chiave antitorsione e gioco testato. Dipendenza locale: X04.01.
- `X04.03` — Valuta spessori, elementi sospesi e base di appoggio; orientamento di stampa distinto da posa esposta. Dipendenza locale: X04.02.
- `X04.04` — Per svuotamento solo kernel verificato e pareti minime; per generazione da foto mostra approssimazione e zone non osservate. Dipendenza locale: X04.03.
- `X04.05` — Export parte unica o assemblaggio, preview fedele e prove fisiche. Dipendenza locale: X04.04.

**Prova richiesta dal protocollo T-X04:** Due pose, testa sostituibile, base con incastro; prova di montaggio, nessuna parte sospesa inattesa in slicer.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-05

**Gate:** G10 · **Scheda:** X05 — Fidget: meccanismi parametrici (G10) · **Protocollo:** T-X05

**Obiettivo canonico:** Fidget: ingranaggi, slider, spinner, infinity cube, magneti/cuscinetti; ogni meccanismo provato singolarmente.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-procedural-generation-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X05.01` — Iniziare con un solo meccanismo. Per ingranaggi evolventi: modulo m>0, z intero, d=mz, distanza assi m(z1+z2)/2; verificare sottotaglio e gioco, non usare solo cerchi dentati. Dipendenza locale: Gate e prerequisiti nel piano.
- `X05.02` — Spinner: sede cuscinetto da misure, simmetria e massa; slider: guide, corsa e arresti, magneti opzionali. Dipendenza locale: X05.01.
- `X05.03` — Infinity cube: catena di cerniere, orientamenti e sweep; verificare movimento senza interferenze e prigionia. Dipendenza locale: X05.02.
- `X05.04` — Simula intervallo con limiti dichiarati, controlla pareti; genera pezzi e provini tolleranze. Dipendenza locale: X05.03.
- `X05.05` — Stampa e collauda ogni meccanismo indipendentemente; combina solo profili approvati. Dipendenza locale: X05.04.

**Prova richiesta dal protocollo T-X05:** Coppia ingranaggi m1 z20/30: distanza 25 mm; verifica rotazione senza incastro; slider finecorsa e cubo pieghevole testati fisicamente.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-06

**Gate:** G10 · **Scheda:** X06 — Art: bassorilievi, litofanie e pannelli (G10) · **Protocollo:** T-X06

**Obiettivo canonico:** Art: litofanie, rilievi e mappe di profondità, curve, cornici e cambi filamento; calibrare spessori e verificare luce.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-modeling-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X06.01` — Elabora foto con stack Image; genera h=hmin+(hmax−hmin)f, inverti per litofania se richiesto. Dipendenza locale: Gate e prerequisiti nel piano.
- `X06.02` — Calibra relazione luce/spessore con coupon del filamento; per litofania curva trasforma coordinate con raggio e angolo, verifica spessore normale. Dipendenza locale: X06.01.
- `X06.03` — Triangola adattivamente superficie, chiudi lati e fondo, segnala zone mancanti; non inventare retro fotografico. Dipendenza locale: X06.02.
- `X06.04` — Per quadri multilayer, quantizza per altezze e profilo materiale, indica cambi da configurare nello slicer. Dipendenza locale: X06.03.
- `X06.05` — Aggiungi cornice/supporti, suddividi pannelli e connettori; confronta immagine e stampa. Dipendenza locale: X06.04.

**Prova richiesta dal protocollo T-X06:** Mappa costante h2 su 20×20→800 mm³; rampa min/max corretti; coupon trasmissione e pannello stampato; nessun foro non voluto.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Profili raster semplificati, non pipeline vettoriale o rilievi avanzati completa.

Candidati sorgente da ispezionare: `app/forma/image_lab.py:build_image`; `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_image_lab.py`, `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-07

**Gate:** G10 · **Scheda:** X07 — Utility: organizer e sistemi modulari (G10) · **Protocollo:** T-X07

**Obiettivo canonico:** Utility: organizer, divisori, supporti, Gridfinity, passacavi, fissaggi; dimensioni e prove di assemblaggio.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-procedural-generation-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X07.01` — Costruisci contenitore esterno meno cavità interna; pareti/fondo t espliciti, raccordi compatibili. Dipendenza locale: Gate e prerequisiti nel piano.
- `X07.02` — Dividi volume con setti parametrici, fori/passacavi e supporti, verifica che le cavità non invadano pareti. Dipendenza locale: X07.01.
- `X07.03` — Per Gridfinity o altro sistema usa profilo dimensionale verificato e versionato, non compatibilità nominale. Dipendenza locale: X07.02.
- `X07.04` — Coperchio e incastri su coupon, fori di fissaggio e supporti secondo misure; generazione multipla per misure diverse. Dipendenza locale: X07.03.
- `X07.05` — Verifica ingombri, orientamento e assemblaggio; prova carico definito dall’utilizzatore se necessario. Dipendenza locale: X07.04.

**Prova richiesta dal protocollo T-X07:** Box 60×40×30 t2 con fondo2 e aperto: interno 56×36×28; 2 divisori, coperchio e passacavo; prova di montaggio.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Keychain, Magnet, Tray e Plate sperimentali; non generatori completi.

Candidati sorgente da ispezionare: `app/forma/studio.py:build`.

Candidati test esistenti: `app/tests/test_studio.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-08

**Gate:** G10 · **Scheda:** X08 — Engineering: scocche e componenti tecnici (G10) · **Protocollo:** T-X08

**Obiettivo canonico:** Engineering: scocche PCB, aperture, inserti, coperchi, filettature, ventilazione e sezioni; esportazione STEP solo con kernel CAD idoneo; nessuna certificazione strutturale/termica automatica.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-mechanical-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X08.01` — Definisci coordinate PCB e keep-out, scocca, cavità e colonnine; viti/inserti da scheda o misura, coupon prima. Dipendenza locale: Gate e prerequisiti nel piano.
- `X08.02` — Genera aperture per porte, bottoni, display e cavi usando quote del componente; controlla accessibilità in assemblaggio. Dipendenza locale: X08.01.
- `X08.03` — Coperchio a vite/clip, cerniere, griglie, ventole e passacavi; controlla collisioni e pareti residue. Dipendenza locale: X08.02.
- `X08.04` — Seziona per ispezione, esplodi in ordine montaggio, conserva componenti elettronici come reference non stampabili. Dipendenza locale: X08.03.
- `X08.05` — STEP solo con kernel BRep idoneo e prova round-trip; altrimenti STL/3MF, documenta limiti. Dipendenza locale: X08.04.

**Prova richiesta dal protocollo T-X08:** PCB test 50×30 con fori noti: centri entro 0,05 mm digitale; inserto e porte montati sul campione; apertura interferente segnalata.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-09

**Gate:** G10 · **Scheda:** X09 — Library, Print e Render (G10) · **Protocollo:** T-X09

**Obiettivo canonico:** Library/Print/Render: asset originali, punti di connessione, versioni, profili stampante, piatti, anteprime e render del modello effettivo; mantenere provenienza delle dipendenze e asset.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-3d-rendering-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X09.01` — Catalogare asset con UUID, versioni, autore/provenienza, quote, connettori, compatibilità e validazione; miniature dal modello effettivo. Dipendenza locale: Gate e prerequisiti nel piano.
- `X09.02` — Search/filter per famiglia e profilo; importare su copia, conservare la versione usata dal progetto. Dipendenza locale: X09.01.
- `X09.03` — Print: piatto, orientamento, bounds, slot, parti; suggerimenti supporti e orientamento come euristiche; non sostituire slicer. Dipendenza locale: X09.02.
- `X09.04` — Render: camera, luci, sfondo, materiale visuale, ombre, PNG trasparente, JPG, turntable e vista esplosa; snapshot stessa revisione. Dipendenza locale: X09.03.
- `X09.05` — Verificare coerenza modello/render/export; distinguere accessori di scena da parti fisiche. Dipendenza locale: X09.04.

**Prova richiesta dal protocollo T-X09:** Cambio asset non modifica progetti vecchi; render di modello a 4 parti mostra stessi ID/pose; pezzo fuori piatto segnalato; backup libreria ripristinabile.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-10

**Gate:** G10 · **Scheda:** X10 — Ricostruzione 3D multi-foto (G10) · **Protocollo:** T-X10

**Obiettivo canonico:** IMG-005: ricostruzione 3D da più foto con sovrapposizione e calibrazione/scala, pose camera, nuvola/mesh, riparazione, test metrici; gestire riflessi, occlusioni e foto insufficienti. Separata dalla conversione 2.5D.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-mesh-repair-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X10.01` — Controlla nitidezza, copertura, sovrapposizione e duplicati; guida acquisizione con luce diffusa e viste multiple. Dipendenza locale: Gate e prerequisiti nel piano.
- `X10.02` — Spike locale COLMAP o equivalente: feature/matching, pose SfM, MVS, fusione, meshing; checkpoint e cancel, no upload automatico. Dipendenza locale: X10.01.
- `X10.03` — Scala s=Lreale/Lmesh; allinea assi, confronta quote indipendenti, riporta zone senza osservazione e accuratezza misurata. Dipendenza locale: X10.02.
- `X10.04` — Riparazione su copia: decimazione controllata, fori chiusi solo con consenso, texture/regioni materiali separate. Dipendenza locale: X10.03.
- `X10.05` — Produci reference OBJ/GLB e STL/3MF solo se mesh valida e modello adatto; fallimento esplicito su foto insufficienti. Dipendenza locale: X10.04.

**Prova richiesta dal protocollo T-X10:** Oggetto misurato con 3 quote, 1 per scala e 2 per verifica; set insufficiente o riflettente con esito non garantito; verificare errori e copertura prima di export.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-11

**Gate:** G10 · **Scheda:** X11 — IA opzionale, offline e comandi validati (G10) · **Protocollo:** T-X11

**Obiettivo canonico:** AI locale o opzionale: assistenza alla progettazione, segmentazione e generazione di idee; parametri e geometrie validate, niente invio foto senza consenso.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `X11.01` — Interpretare testo in proposta di comandi tipizzati, mai scrittura diretta di geometria o file. Dipendenza locale: Gate e prerequisiti nel piano.
- `X11.02` — Mostrare anteprima, parametri e conferma; eseguire gli stessi validator e controlli di compatibilità dei comandi manuali. Dipendenza locale: X11.01.
- `X11.03` — Segmentazione e generazione immagini opzionali, distinguere asset sintetico da foto; locale per default e consenso per invio esterno. Dipendenza locale: X11.02.
- `X11.04` — Bloccare comandi non supportati, parametri fuori range e riferimenti inesistenti; annulla senza mutare originale. Dipendenza locale: X11.03.
- `X11.05` — Fallback manuale sempre disponibile, log delle scelte e del modello usato. Dipendenza locale: X11.04.

**Prova richiesta dal protocollo T-X11:** Prompt drago 150 mm 10 segmenti: comando validato o richiesta correzione; tentativo creare giunto non validato blocca; undo ripristina revisione.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-13

**Gate:** G10 · **Scheda:** N07 — Material Studio (G10) · **Protocollo:** T-N07

**Obiettivo canonico:** Material Studio: IDEA-007; prerequisiti G3-04/G6-04/G10-09.

**Prerequisiti espliciti registrati:** G3-04, G6-04, G10-09.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-material-science-specialist. **REVIEW:** morphix-material-science-specialist, morphix-3d-printing-specialist, morphix-3d-rendering-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N07.01` — Creare schema bobina, materiale, diametro, colore nominale o misurato, lotto opzionale e profili associati. Dipendenza locale: Gate e prerequisiti nel piano.
- `N07.02` — Gestire aggiunta/modifica/archiviazione e storico calibrazioni; permettere colori manuali senza inventare misure. Dipendenza locale: N07.01.
- `N07.03` — Associare materiali a parti e regioni, mostrare palette compatibile con configurazione filamenti. Dipendenza locale: N07.02.
- `N07.04` — Mappare materiale/colore nel profilo 3MF supportato e produrre report di associazione per lo slicer. Dipendenza locale: N07.03.
- `N07.05` — Verificare salvataggio, riapertura e aggiornamenti senza alterare progetti storici. Dipendenza locale: N07.04.

**Prova richiesta dal protocollo T-N07:** Tre bobine con due colori uguali ma materiali diversi: ID distinti, mapping 3MF e riapertura coerenti; bobina archiviata non perde riferimento; colore nominale marcato come tale.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-14

**Gate:** G10 · **Scheda:** N08 — Smart Split (G10) · **Protocollo:** T-N08

**Obiettivo canonico:** Smart Split: IDEA-008; prerequisiti G0-03/G6-04/G10-08.

**Prerequisiti espliciti registrati:** G0-03, G6-04, G10-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-mechanical-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N08.01` — Analizzare ingombro del modello e proporre piani candidati orientati evitando zone funzionali marcate. Dipendenza locale: Gate e prerequisiti nel piano.
- `N08.02` — Consentire spostamento/rotazione del piano e mostrare sezioni; dividere con booleane robuste. Dipendenza locale: N08.01.
- `N08.03` — Generare connettori maschio/femmina calibrabili, giochi, riferimenti di orientamento e numerazione. Dipendenza locale: N08.02.
- `N08.04` — Verificare solidi, pareti, collisioni e ingombri di ciascuna parte con orientamento dichiarato. Dipendenza locale: N08.03.
- `N08.05` — Esportare parti separate e guida assemblaggio; confrontare volumi prima/dopo al netto di materiale aggiunto/rimosso; stampa e assemblaggio. Dipendenza locale: N08.04.

**Prova richiesta dal protocollo T-N08:** Barra 300×20×10 mm su piatto utile 200×200 mm: ogni pezzo entro ingombro; bilancio volume entro 0,1% o soglia kernel documentata; rifiutare taglio che danneggia zona protetta; prova fisica.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-15

**Gate:** G10 · **Scheda:** N10 — Variant Generator (G10) · **Protocollo:** T-N10

**Obiettivo canonico:** Variant Generator: IDEA-010; prerequisiti G5-03/G10-01.

**Prerequisiti espliciti registrati:** G5-03, G10-01.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-performance-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N10.01` — Validare colonne/parametri, unità, range e combinazioni prima di creare la coda; mostrare numero varianti. Dipendenza locale: Gate e prerequisiti nel piano.
- `N10.02` — Creare snapshot indipendenti con ID univoci e nomi sicuri; prevedere duplicati e limiti. Dipendenza locale: N10.01.
- `N10.03` — Eseguire generazione in coda annullabile con risultati per variante, senza mutare il master. Dipendenza locale: N10.02.
- `N10.04` — Validare ogni geometria; isolare fallimenti e consentire retry; export solo revisioni valide. Dipendenza locale: N10.03.
- `N10.05` — Salvare ricetta, parametri, hash, versione kernel e report di completamento. Dipendenza locale: N10.04.

**Prova richiesta dal protocollo T-N10:** CSV con 3 altezze valide 2/3/4 mm e una negativa: tre varianti corrette, una respinta, zero sovrascritture; annullamento senza file parziali pubblicati; ripetizione coerente.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-16

**Gate:** G10 · **Scheda:** N11 — Component Builder (G10) · **Protocollo:** T-N11

**Obiettivo canonico:** Component Builder: IDEA-011; prerequisiti G9-03/G10-09.

**Prerequisiti espliciti registrati:** G9-03, G10-09.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N11.01` — Selezionare componenti stampabili e definire origine/assi locali; validare mesh e proprietà. Dipendenza locale: Gate e prerequisiti nel piano.
- `N11.02` — Definire connettori, range parametri e regole compatibilità; verificare ID univoci. Dipendenza locale: N11.01.
- `N11.03` — Generare miniatura dal modello reale e scheda misure, materiali e stato collaudo. Dipendenza locale: N11.02.
- `N11.04` — Salvare versione immutabile nella libreria locale; nuova modifica crea revisione distinta. Dipendenza locale: N11.03.
- `N11.05` — Inserire il componente in due progetti e testare aggiornamento esplicito o mantenimento versione precedente. Dipendenza locale: N11.04.

**Prova richiesta dal protocollo T-N11:** Componente con due connettori: riuso in due progetti, geometria e posa corrette; v1 immutata dopo v2; riferimento incompatibile rifiutato; miniatura corrisponde a geometria.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-17

**Gate:** G10 · **Scheda:** N15 — AI Design Assistant (G10) · **Protocollo:** T-N15

**Obiettivo canonico:** AI Design Assistant: IDEA-015; prerequisiti G10-11.

**Prerequisiti espliciti registrati:** G10-11.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V11, nessuna implementazione.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `N15.01` — Definire provider locale/opzionale, budget risorse e consenso esplicito per qualsiasi trasferimento esterno. Dipendenza locale: Gate e prerequisiti nel piano.
- `N15.02` — Interpretare richiesta in proposta strutturata di parametri e comandi ammessi; nessuna esecuzione di codice arbitrario. Dipendenza locale: N15.01.
- `N15.03` — Validare schema, compatibilità, revisioni, unità e dipendenze; mostrare alternative e limiti. Dipendenza locale: N15.02.
- `N15.04` — Generare anteprima su copia con il motore deterministico; far confermare le modifiche e permettere undo. Dipendenza locale: N15.03.
- `N15.05` — Validare e registrare proposta, comandi, modello finale e report; gestire timeout, rifiuti e provider assente. Dipendenza locale: N15.04.

**Prova richiesta dal protocollo T-N15:** Tre richieste fixture: cambio colore, scala e componente non compatibile; prime due anteprimabili e annullabili, ultima respinta; nessun upload automatico; stessi controlli geometrici del flusso manuale.

**Evidenza richiesta:** Fixture/hash, ambiente, log, misure, UI e slicer/stampa quando applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-20

**Gate:** G10 · **Scheda:** P11 — Scan Studio (G10) · **Protocollo:** T-P11

**Obiettivo canonico:** Scan Studio: IDEA-026; prerequisiti G10-10/G7-06.

**Prerequisiti espliciti registrati:** G10-10, G7-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-mesh-repair-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P11.01` — Importare con limiti punti e unità esplicite. Dipendenza locale: Gate e prerequisiti nel piano.
- `P11.02` — Filtrare outlier e registrare scansioni tramite riferimenti e ICP con residui. Dipendenza locale: P11.01.
- `P11.03` — Stimare normali e generare mesh secondo metodo scelto. Dipendenza locale: P11.02.
- `P11.04` — Riempire lacune soltanto su copia evidenziando aree inferite. Dipendenza locale: P11.03.
- `P11.05` — Confrontare distanza campione-superficie e validare geometria esportata.. Dipendenza locale: P11.04.

**Prova richiesta dal protocollo T-P11:** Fixture di sfera campionata con rumore noto: errore mediano ≤0,2 mm e p95 ≤0,5 mm target; scala ignota e scansioni senza sovrapposizione bloccate.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-19

**Gate:** G10 · **Scheda:** P10 — Photo to Figure (G10) · **Protocollo:** T-P10

**Obiettivo canonico:** Photo to Figure: IDEA-025; prerequisiti G10-04/G10-10/G10-20.

**Prerequisiti espliciti registrati:** G10-04, G10-10, G10-20.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-3d-modeling-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P10.01` — Separare silhouette/relief 2.5D da ricostruzione volumetrica. Dipendenza locale: Gate e prerequisiti nel piano.
- `P10.02` — Allineare riferimenti multi-vista o scegliere generazione assistita marcata approssimata. Dipendenza locale: P10.01.
- `P10.03` — Ricostruire mesh e rifinire tratti, pose e parti non osservate manualmente. Dipendenza locale: P10.02.
- `P10.04` — Aggiungere base, spessori, separazioni e riparazioni non distruttive. Dipendenza locale: P10.03.
- `P10.05` — Verificare corrispondenza osservabile, quote, mesh e stampa campione.. Dipendenza locale: P10.04.

**Prova richiesta dal protocollo T-P10:** Con foto di figura campione con scala nota: altezza entro 1% del riferimento; foto singola non etichettata come ricostruzione fedele; mesh chiusa verificata.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-21

**Gate:** G10 · **Scheda:** P12 — Blueprint to 3D (G10) · **Protocollo:** T-P12

**Obiettivo canonico:** Blueprint to 3D: IDEA-027; prerequisiti G7-02/G10-08/G7-12.

**Prerequisiti espliciti registrati:** G7-02, G10-08, G7-12.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-image-to-3d-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P12.01` — Importare viste con rotazione e calibrazione. Dipendenza locale: Gate e prerequisiti nel piano.
- `P12.02` — Estrarre linee, quote e simboli assistiti senza eseguire contenuto attivo. Dipendenza locale: P12.01.
- `P12.03` — Far confermare associazioni tra viste e feature mancanti. Dipendenza locale: P12.02.
- `P12.04` — Costruire sketch e operazioni parametriche dalla topologia confermata. Dipendenza locale: P12.03.
- `P12.05` — Confrontare proiezioni e quote con tavola, esportare modello e rapporto.. Dipendenza locale: P12.04.

**Prova richiesta dal protocollo T-P12:** Tavola fixture con piastra 50×30×5 e foro Ø6: quote ±0,05 mm; conflitto tra viste o quota mancante segnalato prima del commit.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-22

**Gate:** G10 · **Scheda:** P13 — STL to Editable Model (G10) · **Protocollo:** T-P13

**Obiettivo canonico:** STL to Editable Model: IDEA-028; prerequisiti G7-06/G10-08.

**Prerequisiti espliciti registrati:** G7-06, G10-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-mesh-repair-specialist, morphix-3d-file-format-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P13.01` — Importare mesh e controllare struttura, unità e integrità. Dipendenza locale: Gate e prerequisiti nel piano.
- `P13.02` — Segmentare piani, cilindri e primitive con stima residui. Dipendenza locale: P13.01.
- `P13.03` — Ricostruire feature parametriche con punti di riferimento e quote confermate. Dipendenza locale: P13.02.
- `P13.04` — Preservare zone non riconosciute come mesh e distinguere ricostruzione da conversione esatta. Dipendenza locale: P13.03.
- `P13.05` — Confrontare bounds, volume e distanza superficie, salvare modello e originale.. Dipendenza locale: P13.04.

**Prova richiesta dal protocollo T-P13:** Piastra STL con foro noto: recupero dimensioni ±0,05 mm e diametro ±0,1 mm target; superficie organica marcata non ricostruibile esattamente.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-18

**Gate:** G10 · **Scheda:** P08 — Reverse Engineering (G10) · **Protocollo:** T-P08

**Obiettivo canonico:** Reverse Engineering: IDEA-023; prerequisiti G7-02/G10-08/G10-20/G10-22.

**Prerequisiti espliciti registrati:** G7-02, G10-08, G10-20, G10-22.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-image-to-3d-specialist, morphix-mesh-repair-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P08.01` — Definire riferimenti, unità, scale e incertezza delle misure. Dipendenza locale: Gate e prerequisiti nel piano.
- `P08.02` — Allineare asset e identificare primitive e sezioni. Dipendenza locale: P08.01.
- `P08.03` — Ricostruire feature quotate e collegarle alle misure confermate. Dipendenza locale: P08.02.
- `P08.04` — Mostrare residuo e zone mancanti, chiedere misure non osservabili. Dipendenza locale: P08.03.
- `P08.05` — Confrontare modello, originale e provino fisico.. Dipendenza locale: P08.04.

**Prova richiesta dal protocollo T-P08:** Supporto fixture con 5 quote note e 2 non osservabili: quote note ±0,05 mm digitali, mancanti marcate non confermate; nessuna quota inventata.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-23

**Gate:** G10 · **Scheda:** P14 — Egg Maker (G10) · **Protocollo:** T-P14

**Obiettivo canonico:** Egg Maker: IDEA-029; prerequisiti G10-06/G10-08.

**Prerequisiti espliciti registrati:** G10-06, G10-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-3d-modeling-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P14.01` — Generare superficie assialsimmetrica o profilo parametrico. Dipendenza locale: Gate e prerequisiti nel piano.
- `P14.02` — Creare guscio superiore/inferiore e bordo con spessore controllato. Dipendenza locale: P14.01.
- `P14.03` — Aggiungere chiusura scelta e tolleranze da Tolerance Lab. Dipendenza locale: P14.02.
- `P14.04` — Applicare decorazioni geometriche senza invadere incastri. Dipendenza locale: P14.03.
- `P14.05` — Esportare parti separate e verificare assemblaggio fisico.. Dipendenza locale: P14.04.

**Prova richiesta dal protocollo T-P14:** Uovo H80 Ø50 parete 2 mm: quote ±0,05 mm digitali; separazione senza collisione e chiusura testata fisicamente.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-24

**Gate:** G10 · **Scheda:** P15 — Stamp Maker (G10) · **Protocollo:** T-P15

**Obiettivo canonico:** Stamp Maker: IDEA-030; prerequisiti G10-01/G10-03.

**Prerequisiti espliciti registrati:** G10-01, G10-03.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P15.01` — Pulire profili e distinguere timbro da tagliapasta. Dipendenza locale: Gate e prerequisiti nel piano.
- `P15.02` — Specchiare il testo per impronta su richiesta, mantenendo anteprima del risultato. Dipendenza locale: P15.01.
- `P15.03` — Estrudere linee con spessore e bordo parametrico. Dipendenza locale: P15.02.
- `P15.04` — Generare impugnatura o piastra rinforzata e unire volumi compatibili. Dipendenza locale: P15.03.
- `P15.05` — Testare impronta/taglio reale e leggibilità, export valido.. Dipendenza locale: P15.04.

**Prova richiesta dal protocollo T-P15:** Testo ASIMMETRICO produce impronta leggibile non specchiata; bordo 1,5 mm ±0,05 digitali; profilo aperto bloccato.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-25

**Gate:** G10 · **Scheda:** P16 — Lamp Maker (G10) · **Protocollo:** T-P16

**Obiettivo canonico:** Lamp Maker: IDEA-031; prerequisiti G10-03/G10-06/G10-08.

**Prerequisiti espliciti registrati:** G10-03, G10-06, G10-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-cad-engineer, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P16.01` — Generare corpo cavo con profili e pattern. Dipendenza locale: Gate e prerequisiti nel piano.
- `P16.02` — Integrare sede per componente misurato e passaggio cavo. Dipendenza locale: P16.01.
- `P16.03` — Controllare spessore, fori, accesso e separazione delle parti. Dipendenza locale: P16.02.
- `P16.04` — Simulare solo illuminazione indicativa con geometria reale. Dipendenza locale: P16.03.
- `P16.05` — Verificare assemblaggio e richiedere misurazioni termiche/elettriche appropriate.. Dipendenza locale: P16.04.

**Prova richiesta dal protocollo T-P16:** Diffusore fixture Ø100 H120 parete 2 mm: misure ±0,05 digitali e montaggio verificato a freddo; nessun claim sicurezza elettrica.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-26

**Gate:** G10 · **Scheda:** P17 — Puzzle Maker (G10) · **Protocollo:** T-P17

**Obiettivo canonico:** Puzzle Maker: IDEA-032; prerequisiti G10-05/G9-06.

**Prerequisiti espliciti registrati:** G10-05, G9-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-procedural-generation-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P17.01` — Definire vincoli e sequenza di movimento di ogni parte. Dipendenza locale: Gate e prerequisiti nel piano.
- `P17.02` — Generare parti con connettori validati e giochi calibrati. Dipendenza locale: P17.01.
- `P17.03` — Verificare interferenze lungo percorsi e posizioni finali. Dipendenza locale: P17.02.
- `P17.04` — Esportare pezzi identificati e istruzioni, mantenere stato risolto. Dipendenza locale: P17.03.
- `P17.05` — Eseguire montaggio e risoluzione fisica ripetuta.. Dipendenza locale: P17.04.

**Prova richiesta dal protocollo T-P17:** Puzzle scorrevole fixture: percorso noto raggiungibile, nessun attraversamento geometrico nella simulazione; 20 cicli fisici senza blocchi target.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-27

**Gate:** G10 · **Scheda:** P18 — Dock Maker (G10) · **Protocollo:** T-P18

**Obiettivo canonico:** Dock Maker: IDEA-033; prerequisiti G10-07/G10-08.

**Prerequisiti espliciti registrati:** G10-07, G10-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-mechanical-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P18.01` — Definire inviluppo del dispositivo e zone di accesso. Dipendenza locale: Gate e prerequisiti nel piano.
- `P18.02` — Generare supporto parametrico con margini e passaggi cavi. Dipendenza locale: P18.01.
- `P18.03` — Controllare ingombri, stabilità geometrica e accessibilità. Dipendenza locale: P18.02.
- `P18.04` — Separare parti per stampa e aggiungere fissaggi validati. Dipendenza locale: P18.03.
- `P18.05` — Testare inserimento/rimozione e appoggio con dispositivo reale.. Dipendenza locale: P18.04.

**Prova richiesta dal protocollo T-P18:** Fixture telefono 80×12 mm con gioco definito: sede digitale ±0,05 mm; inserimento e stabilità su piano collaudati.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-28

**Gate:** G10 · **Scheda:** P19 — Box Maker (G10) · **Protocollo:** T-P19

**Obiettivo canonico:** Box Maker: IDEA-034; prerequisiti G10-07/G10-08/G7-16.

**Prerequisiti espliciti registrati:** G10-07, G10-08, G7-16.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-cad-engineer. **REVIEW:** morphix-cad-engineer, morphix-procedural-generation-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P19.01` — Generare guscio e scegliere riferimento interno o esterno. Dipendenza locale: Gate e prerequisiti nel piano.
- `P19.02` — Creare coperchio e giunto selezionato con gioco misurato. Dipendenza locale: P19.01.
- `P19.03` — Aggiungere divisori, aperture e sedi senza ridurre spessore minimo. Dipendenza locale: P19.02.
- `P19.04` — Simulare apertura e controllare collisioni. Dipendenza locale: P19.03.
- `P19.05` — Esportare parti e verificare apertura/chiusura fisica.. Dipendenza locale: P19.04.

**Prova richiesta dal protocollo T-P19:** Scatola esterna 80×60×30 parete 2 mm: ingombro ±0,05, interno coerente; 50 cicli apertura/chiusura target senza rottura.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-29

**Gate:** G10 · **Scheda:** P24 — Filament Manager (G10) · **Protocollo:** T-P24

**Obiettivo canonico:** Filament Manager: IDEA-039; prerequisiti G10-13.

**Prerequisiti espliciti registrati:** G10-13.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-material-science-specialist. **REVIEW:** morphix-material-science-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P24.01` — Registrare ID bobina, peso lordo/tara e stato. Dipendenza locale: Gate e prerequisiti nel piano.
- `P24.02` — Aggiornare consumi manualmente o da file slicer confermato. Dipendenza locale: P24.01.
- `P24.03` — Gestire colore effettivo e profili compatibili con Material Studio. Dipendenza locale: P24.02.
- `P24.04` — Mostrare scorte e discrepanze senza valori negativi. Dipendenza locale: P24.03.
- `P24.05` — Salvare storico e import/export locale con validazione.. Dipendenza locale: P24.04.

**Prova richiesta dal protocollo T-P24:** Bobina 1000 g, tara 250 g, consumo 100 g: residuo 650 g; doppio import non duplica consumo, massa invalida rifiutata.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-30

**Gate:** G10 · **Scheda:** P25 — AMS Color Mapping (G10) · **Protocollo:** T-P25

**Obiettivo canonico:** AMS Color Mapping: IDEA-040; prerequisiti G3-04/G6-02/G10-13/G10-29.

**Prerequisiti espliciti registrati:** G3-04, G6-02, G10-13, G10-29.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-bambu-integration-specialist. **REVIEW:** morphix-bambu-integration-specialist, morphix-3d-file-format-specialist, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P25.01` — Associare colori a materiali e slot mediante distanza cromatica e vincoli. Dipendenza locale: Gate e prerequisiti nel piano.
- `P25.02` — Consentire override manuale e riduzione palette con anteprima. Dipendenza locale: P25.01.
- `P25.03` — Segnalare slot mancanti o materiali incompatibili. Dipendenza locale: P25.02.
- `P25.04` — Conservare mappatura e distinguere dati core 3MF da profilo slicer. Dipendenza locale: P25.03.
- `P25.05` — Importare in Bambu Studio e verificare assegnazioni effettive.. Dipendenza locale: P25.04.

**Prova richiesta dal protocollo T-P25:** Palette 4 colori e 3 slot: mancato slot visibile e nessuna assegnazione falsa; override persistente; verifica slicer registrata.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-31

**Gate:** G10 · **Scheda:** P26 — Print History (G10) · **Protocollo:** T-P26

**Obiettivo canonico:** Print History: IDEA-041; prerequisiti G10-09.

**Prerequisiti espliciti registrati:** G10-09.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-bambu-integration-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P26.01` — Creare record immutabile di job con ID e revisione. Dipendenza locale: Gate e prerequisiti nel piano.
- `P26.02` — Importare durata e consumo da risultati slicer o input manuale marcato. Dipendenza locale: P26.01.
- `P26.03` — Registrare foto, misure e esito fisico associati al campione. Dipendenza locale: P26.02.
- `P26.04` — Consentire filtri, confronto e nuova stampa da revisione conservata. Dipendenza locale: P26.03.
- `P26.05` — Backup locale e verifica hash del file di riferimento.. Dipendenza locale: P26.04.

**Prova richiesta dal protocollo T-P26:** Due stampe stesso modello con revisioni diverse restano distinte; file mancante evidenziato; nessuna modifica retroattiva al record.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-32

**Gate:** G10 · **Scheda:** P28 — Failure Lab (G10) · **Protocollo:** T-P28

**Obiettivo canonico:** Failure Lab: IDEA-043; prerequisiti G10-09/G10-31.

**Prerequisiti espliciti registrati:** G10-09, G10-31.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P28.01` — Classificare difetto e conservare contesto della stampa. Dipendenza locale: Gate e prerequisiti nel piano.
- `P28.02` — Separare cause osservate da ipotesi. Dipendenza locale: P28.01.
- `P28.03` — Proporre una variazione alla volta e provino di controllo. Dipendenza locale: P28.02.
- `P28.04` — Collegare tentativi, risultati e condizioni operative. Dipendenza locale: P28.03.
- `P28.05` — Archiviare lezioni con evidenza e confronto prima/dopo.. Dipendenza locale: P28.04.

**Prova richiesta dal protocollo T-P28:** Due tentativi con una variabile modificata e risultato tracciato; cause non confermate etichettate ipotesi; privacy locale.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-33

**Gate:** G10 · **Scheda:** P29 — Assembly Guide (G10) · **Protocollo:** T-P29

**Obiettivo canonico:** Assembly Guide: IDEA-044; prerequisiti G9-06/G10-09.

**Prerequisiti espliciti registrati:** G9-06, G10-09.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-3d-ux-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P29.01` — Estrarre BOM con ID, quantità e misure confermate. Dipendenza locale: Gate e prerequisiti nel piano.
- `P29.02` — Costruire sequenza di montaggio da vincoli o conferma utente. Dipendenza locale: P29.01.
- `P29.03` — Generare viste esplose dal modello reale con orientamento e ID. Dipendenza locale: P29.02.
- `P29.04` — Indicare inserimenti, controlli, attrezzi e avvertenze pertinenti. Dipendenza locale: P29.03.
- `P29.05` — Esportare guida e verificarla tramite assemblaggio fisico.. Dipendenza locale: P29.04.

**Prova richiesta dal protocollo T-P29:** Fixture 3 parti + 4 viti: quantità/ID corretti, sequenza riproducibile; parti mancanti bloccano guida approvata.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-34

**Gate:** G10 · **Scheda:** P30 — MORPHIX Intelligence (G10) · **Protocollo:** T-P30

**Obiettivo canonico:** MORPHIX Intelligence: IDEA-045; prerequisiti G10-17/G6-13.

**Prerequisiti espliciti registrati:** G10-17, G6-13.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P30.01` — Analizzare metadati e report geometrici del progetto senza invio automatico. Dipendenza locale: Gate e prerequisiti nel piano.
- `P30.02` — Proporre correzioni, dimensioni, meccanismi compatibili e varianti tramite comandi tipizzati. Dipendenza locale: P30.01.
- `P30.03` — Interpretare riferimenti tecnici e distinguere quote confermate da ipotesi. Dipendenza locale: P30.02.
- `P30.04` — Confrontare alternative con simulazioni e calibrazioni registrate, proporre senza eseguire azioni arbitrarie. Dipendenza locale: P30.03.
- `P30.05` — Mostrare diff e anteprima, consenso, undo e log della verifica deterministica.. Dipendenza locale: P30.04.

**Prova richiesta dal protocollo T-P30:** Fixture comando dimensione, variante e connettore incompatibile: prime due validate e annullabili, terzo respinto; nessun trasferimento senza consenso.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-35

**Gate:** G10 · **Scheda:** P38 — API contracts e plugin locali (G10) · **Protocollo:** T-P38

**Obiettivo canonico:** API contracts e plugin locali: IDEA-053; prerequisiti G10-16/G0-07.

**Prerequisiti espliciti registrati:** G10-16, G0-07.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V12; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-procedural-generation-specialist.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `P38.01` — Documentare endpoint reali, richieste/risposte/errori e revisioni. Dipendenza locale: Gate e prerequisiti nel piano.
- `P38.02` — Generare schema e verificare compatibilità con client attivo. Dipendenza locale: P38.01.
- `P38.03` — Definire manifest generatori locali con API versionata e permessi minimi. Dipendenza locale: P38.02.
- `P38.04` — Validare plugin, isolare fallimenti e rifiutare incompatibilità. Dipendenza locale: P38.03.
- `P38.05` — Testare disattivazione, migrazione, regressione e documentazione automatica.. Dipendenza locale: P38.04.

**Prova richiesta dal protocollo T-P38:** Plugin fixture dichiarato compatibile espone generatore reale; manifest incompatibile rifiutato; disabilitazione non perde progetto; schema API verificato contro runtime.

**Evidenza richiesta:** Fixture/hash, ambiente, comando, log, soglie, misure; UI, slicer e stampa ove applicabili.. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. API prototipale; sistema plugin non verificato.

Candidati sorgente da ispezionare: `app/server.py:None`.

Candidati test esistenti: `verifica.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-36

**Gate:** G10 · **Scheda:** R04 — Popping Maker (G10) · **Protocollo:** T-R04

**Obiettivo canonico:** Popping Maker: IDEA-057; prerequisiti G5-05/G8-05/G9-07/G10-04/G10-28.

**Prerequisiti espliciti registrati:** G5-05, G8-05, G9-07, G10-04, G10-28.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-procedural-generation-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R04.01` — Creare famiglie originali di contenitori e personaggi con socket; scegliere un meccanismo per MVP. Dipendenza locale: Gate e prerequisiti nel piano.
- `R04.02` — Generare cavità, guida antirotazione, finecorsa, ritenzione e accesso per assemblaggio/riparazione. Dipendenza locale: R04.01.
- `R04.03` — Configurare corsa e giochi con profili misurati, collisioni lungo il percorso e stabilità. Dipendenza locale: R04.02.
- `R04.04` — Integrare varianti estetiche, materiali separati, vista esplosa, lista componenti e istruzioni. Dipendenza locale: R04.03.
- `R04.05` — Esportare parti reali; slicing e collaudo del ciclo di apertura/chiusura su campioni fisici. Dipendenza locale: R04.04.

**Prova richiesta dal protocollo T-R04:** 3 configurazioni con corsa nominale verificata entro 0,2 mm digitale, nessuna collisione nella corsa utile; target 1000 cicli fisici senza blocchi o distacchi, da registrare.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-37

**Gate:** G10 · **Scheda:** R05 — Mold Maker (G10) · **Protocollo:** T-R05

**Obiettivo canonico:** Mold Maker: IDEA-058; prerequisiti G5-05/G7-06/G7-16/G10-22.

**Prerequisiti espliciti registrati:** G5-05, G7-06, G7-16, G10-22.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-computational-geometry-engineer. **REVIEW:** morphix-computational-geometry-engineer, morphix-cad-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R05.01` — Validare originale e scegliere piani di separazione; individuare sottosquadri e zone non estraibili. Dipendenza locale: Gate e prerequisiti nel piano.
- `R05.02` — Generare blocchi e cavità mediante CSG, compensazione e spessore esterno. Dipendenza locale: R05.01.
- `R05.03` — Creare perni anti-inversione, canali di colata/sfiato, flange e chiusure parametriche. Dipendenza locale: R05.02.
- `R05.04` — Mostrare sezione, estrazione assistita e collisioni; supportare più parti con ID stabili. Dipendenza locale: R05.03.
- `R05.05` — Verificare volumi, allineamento, rilettura export e prova di colata con materiale dichiarato. Dipendenza locale: R05.04.

**Prova richiesta dal protocollo T-R05:** Fixture sfera e pezzo asimmetrico: cavità e pareti misurate ±0,1 mm digitali; perni accoppiati, sottosquadro fixture segnalato, prova colata e separazione registrate.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-38

**Gate:** G10 · **Scheda:** R06 — Kinetic Maker — estensione Fidget (G10) · **Protocollo:** T-R06

**Obiettivo canonico:** Kinetic Maker — estensione Fidget: IDEA-059; prerequisiti G5-05/G9-06/G10-05/G10-08.

**Prerequisiti espliciti registrati:** G5-05, G9-06, G10-05, G10-08.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-procedural-generation-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R06.01` — Definire libreria di giunti, ingranaggi a evolvente e camme con parametri e limiti validi. Dipendenza locale: Gate e prerequisiti nel piano.
- `R06.02` — Generare supporti, trasmissioni, albero e arresti, riusando Engineering e Smart Assembly. Dipendenza locale: R06.01.
- `R06.03` — Implementare cinematica con vincoli, rapporti, fase e collisioni lungo il ciclo, indicando risoluzione e limiti. Dipendenza locale: R06.02.
- `R06.04` — Integrare geometrie originali decorative, accessori, regolazioni, BOM e vista esplosa. Dipendenza locale: R06.03.
- `R06.05` — Collaudare rapporti, ingombri, export e moto manuale dei prototipi fisici. Dipendenza locale: R06.04.

**Prova richiesta dal protocollo T-R06:** Due coppie di ingranaggi con rapporti attesi, una camma con corsa misurabile e un manovellismo; collisioni fixture rilevate; 100 cicli fisici target per ciascun meccanismo approvato.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-39

**Gate:** G10 · **Scheda:** R07 — Terrain Maker (G10) · **Protocollo:** T-R07

**Obiettivo canonico:** Terrain Maker: IDEA-060; prerequisiti G5-05/G6-01/G6-02/G7-06/G10-06.

**Prerequisiti espliciti registrati:** G5-05, G6-01, G6-02, G7-06, G10-06.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; PARZIALE — primitive heightfield e 6 test locali; protocollo completo NOT_RUN.. Non è un nuovo esito.

**PLAN:** morphix-image-to-3d-specialist. **REVIEW:** morphix-image-to-3d-specialist, morphix-computational-geometry-engineer, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R07.01` — Importare griglia locale e poi DEM documentati; gestire NoData, proiezione, datum, ritaglio e licenze. Dipendenza locale: Gate e prerequisiti nel piano.
- `R07.02` — Generare solido a griglia triangolata con base chiusa e scala in mm; riusare primitive terrain_solid dopo audit. Dipendenza locale: R07.01.
- `R07.03` — Aggiungere cornici, etichette, rilievi, livelli, divisione piatto e varianti; edifici solo con dati dedicati. Dipendenza locale: R07.02.
- `R07.04` — Controllare bounds, volume, pareti e risoluzione; distinguere altezza reale, esagerazione e dati mancanti. Dipendenza locale: R07.03.
- `R07.05` — Integrare UI e export STL/3MF; fixture analitiche e campione geografico con misure e slicer. Dipendenza locale: R07.04.

**Prova richiesta dal protocollo T-R07:** Piano/rampa/griglia rettangolare con volume analitico e bounds ±0,05 mm, determinismo STL, NoData rifiutato o gestito esplicitamente; campione DEM con CRS documentato e stampa.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** PARZIALE. Heightfield backend, non Terrain Maker completo.

Candidati sorgente da ispezionare: `app/forma/procedural.py:terrain_solid`.

Candidati test esistenti: `app/tests/test_procedural.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-40

**Gate:** G10 · **Scheda:** R08 — Automata Maker — modalità di Kinetic Maker (G10) · **Protocollo:** T-R08

**Obiettivo canonico:** Automata Maker — modalità di Kinetic Maker: IDEA-061; prerequisiti G9-07/G10-38/G10-04.

**Prerequisiti espliciti registrati:** G9-07, G10-38, G10-04.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-procedural-generation-specialist, morphix-3d-printing-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R08.01` — Definire movimenti originali semplici (oscillazione, salita, rotazione) e punti di attacco dei personaggi. Dipendenza locale: Gate e prerequisiti nel piano.
- `R08.02` — Riutilizzare trasmissioni Kinetic e convertire profilo movimento in camme/leveraggi parametrizzati. Dipendenza locale: R08.01.
- `R08.03` — Sincronizzare più elementi, controllare fasi, arresti, collisioni e interferenze sul ciclo. Dipendenza locale: R08.02.
- `R08.04` — Generare struttura, carter accessibile, manovella, parti decorative e istruzioni di assemblaggio. Dipendenza locale: R08.03.
- `R08.05` — Validare traiettorie digitali e 100 cicli manuali target con misure, foto e difetti. Dipendenza locale: R08.04.

**Prova richiesta dal protocollo T-R08:** Due automi originali con almeno due movimenti sincronizzati; traiettoria/escursione confrontate con fixture, zero collisioni non previste; prova manuale documentata.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-41

**Gate:** G10 · **Scheda:** R11 — Engineering Lab — estensione meccanica (G10) · **Protocollo:** T-R11

**Obiettivo canonico:** Engineering Lab — estensione meccanica: IDEA-064; prerequisiti G6-08/G6-13/G7-07/G9-06/G10-08/G10-38.

**Prerequisiti espliciti registrati:** G6-08, G6-13, G7-07, G9-06, G10-08, G10-38.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-mechanical-engineer. **REVIEW:** morphix-mechanical-engineer, morphix-cad-engineer, morphix-material-science-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R11.01` — Riutilizzare fit checker, clearance, motion e thickness; definire profili hardware misurati con versioni. Dipendenza locale: Gate e prerequisiti nel piano.
- `R11.02` — Calcolare volume, massa e baricentro per densità dichiarata; verificare proiezione su base di appoggio. Dipendenza locale: R11.01.
- `R11.03` — Integrare verifiche d’ingombro, traiettorie, interferenze e mappe gioco/spessore. Dipendenza locale: R11.02.
- `R11.04` — Definire eventuale analisi strutturale preliminare con ipotesi, discretizzazione, condizioni al contorno e confronto analitico. Dipendenza locale: R11.03.
- `R11.05` — Validare fixture e provini reali; separare stima, simulazione e certificazione. Dipendenza locale: R11.04.

**Prova richiesta dal protocollo T-R11:** Baricentro cubo e composito verificati analiticamente, fixture instabile rilevata, giochi misurati; benchmark strutturale se solver disponibile, altrimenti NOT_RUN.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-42

**Gate:** G10 · **Scheda:** R12 — Conversione e riparazione universale file (G10) · **Protocollo:** T-R12

**Obiettivo canonico:** Conversione e riparazione universale file: IDEA-065; prerequisiti G2-02/G2-05/G6-03/G7-06/G10-22.

**Prerequisiti espliciti registrati:** G2-02, G2-05, G6-03, G7-06, G10-22.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-file-format-specialist. **REVIEW:** morphix-3d-file-format-specialist, morphix-mesh-repair-specialist, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R12.01` — Inventariare codec/kernel e licenze; dichiarare capacità reali per import/export e formato. Dipendenza locale: Gate e prerequisiti nel piano.
- `R12.02` — Rilevare firma, limiti, unità, materiali, scene, risorse esterne e contenuti non fidati. Dipendenza locale: R12.01.
- `R12.03` — Integrare conversione mesh/CAD/2D con report perdita di feature e risoluzione; PDF solo estrazione assistita. Dipendenza locale: R12.02.
- `R12.04` — Riutilizzare Mesh Doctor ed Export Inspector, preservare originale/hash e revisione. Dipendenza locale: R12.03.
- `R12.05` — Fixture nominali e negative per ciascun formato supportato; round-trip e parser indipendente. Dipendenza locale: R12.04.

**Prova richiesta dal protocollo T-R12:** Matrice capacità per tutti i formati elencati, esiti e limiti per ciascuno; round-trip dimensioni entro soglia dichiarata e materiali quando rappresentabili; formati non supportati rifiutati.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-43

**Gate:** G10 · **Scheda:** R13 — Produzione batch e ottimizzazione — estensione Print (G10) · **Protocollo:** T-R13

**Obiettivo canonico:** Produzione batch e ottimizzazione — estensione Print: IDEA-066; prerequisiti G6-10/G6-14/G10-15/G10-30/G10-31/G10-33.

**Prerequisiti espliciti registrati:** G6-10, G6-14, G10-15, G10-30, G10-31, G10-33.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-3d-printing-specialist. **REVIEW:** morphix-3d-printing-specialist, morphix-bambu-integration-specialist, morphix-performance-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R13.01` — Riutilizzare Variant Generator e Auto Arrange per batch con manifest e ID per revisione. Dipendenza locale: Gate e prerequisiti nel piano.
- `R13.02` — Implementare export atomico multiplo, annullamento, retry e risultati separati per variante. Dipendenza locale: R13.01.
- `R13.03` — Usare dati slicing effettivi per layer, materiale, tempi e scarti; non inventare stime come risultati. Dipendenza locale: R13.02.
- `R13.04` — Integrare coda locale, checklist parti, manuale illustrato, qualità e prototipi fisici con versioni. Dipendenza locale: R13.03.
- `R13.05` — Testare batch di almeno 20 varianti, fallimento parziale, annullamento e ripristino; confronto slicer. Dipendenza locale: R13.04.

**Prova richiesta dal protocollo T-R13:** 20 varianti distinte con export coerente, nessun file stale, errori isolati, misure e dati layer/materiale confrontati con sorgente slicer quando disponibile.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-44

**Gate:** G10 · **Scheda:** R14 — MORPHIX Builder — generatore di generatori (G10) · **Protocollo:** T-R14

**Obiettivo canonico:** MORPHIX Builder — generatore di generatori: IDEA-067; prerequisiti G5-05/G7-19/G9-07/G10-16/G10-35/G10-42.

**Prerequisiti espliciti registrati:** G5-05, G7-19, G9-07, G10-16, G10-35, G10-42.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; NOT_RUN — specifica V13; nessun collaudo completo.. Non è un nuovo esito.

**PLAN:** morphix-procedural-generation-specialist. **REVIEW:** morphix-procedural-generation-specialist, morphix-cad-engineer, morphix-3d-quality-assurance.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `R14.01` — Definire schema dichiarativo con ID, input tipizzati, min/max, default, dipendenze e output; niente eval o codice arbitrario. Dipendenza locale: Gate e prerequisiti nel piano.
- `R14.02` — Collegare nodi procedurali esistenti e componenti importati; validare DAG, socket, unità e budget. Dipendenza locale: R14.01.
- `R14.03` — Generare automaticamente pannello contestuale con soli controlli pertinenti, anteprima e rollback. Dipendenza locale: R14.02.
- `R14.04` — Salvare/versionare ricette locali, migrazioni, miniature dalla mesh e libreria; importare solo manifest convalidati. Dipendenza locale: R14.03.
- `R14.05` — Creare due generatori fixture (supporto parametrico e personaggio modulare), rigenerare varianti e collaudare export, reload e incompatibilità. Dipendenza locale: R14.04.

**Prova richiesta dal protocollo T-R14:** Due generatori creati senza codice utente, almeno 3 varianti ciascuno, round-trip progetto con seed e hash, ciclo/parametro invalido bloccati, nessuna esecuzione arbitraria.

**Evidenza richiesta:** Log, fixture/hash, revisione; export, UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (protocollo completo V13).

**Mappatura di partenza:** DA_ISPEZIONARE. Nessuna associazione verificata: ispezionare sorgente, non presumere assenza.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

## G10-12

**Gate:** G10 · **Scheda:** Q01 — Benchmark, collaudo e rilascio personale (G6/G7/G10) · **Protocollo:** T-Q01

**Obiettivo canonico:** Stabilizzazione: regressione completa, prestazioni, backup/restore, compatibilità piattaforme, documentazione e installazione. Nessuna funzione commerciale.

**Prerequisiti espliciti registrati:** nessuno aggiuntivo registrato; leggere il piano.
**Gate precedenti riportati nel registro:** G0, G1, G2, G3, G4, G5, G6, G7, G8, G9. Confermare la dipendenza effettiva nel piano e nella scheda.

**Stato storico alla consegna:** APERTO; Non collaudato per intero. Non è un nuovo esito.

**PLAN:** morphix-3d-quality-assurance. **REVIEW:** morphix-3d-quality-assurance, morphix-performance-engineer, morphix-3d-printing-specialist, morphix-bambu-integration-specialist.

**Passaggi della scheda (assegnare al ticket quelli pertinenti):**

- `Q01.01` — Benchmark: scena 100k triangoli, orbita 30 s dopo warm-up, 20 job standard per generazione/export; misurare frame time e p95 input. Dipendenza locale: Gate e prerequisiti nel piano.
- `Q01.02` — Stress: 20 foto, 50 aperture, modifiche rapide, cancel/stale, perdita contesto, quota piena; registrare RAM di picco e trend. Dipendenza locale: Q01.01.
- `Q01.03` — Target 60 FPS desktop, feedback p95 ≤100 ms, generazione 4 colori dopo vettori ≤3 s p95, export standard ≤5 s p95; investigare long task >50 ms e regressioni >20%. Dipendenza locale: Q01.02.
- `Q01.04` — Slicer: controlla quote/parti/materiali e layer, salva screenshot; stampa almeno forma semplice, foro, curva, multicolore e campioni meccanici pertinenti. Dipendenza locale: Q01.03.
- `Q01.05` — Verifica installazione pulita, backup/restore, migrazione; gate passa soltanto con evidenze e approvazione utente; distribuzione locale unica. Dipendenza locale: Q01.04.

**Prova richiesta dal protocollo T-Q01:** Nessun difetto critico o perdita dati; 3 ripetizioni per quote meccaniche; foto, calibro, materiale e profilo annotati; ogni target misurato o gate BLOCKED.

**Evidenza richiesta:** Log + fixture/hash; UI, slicer e stampa se applicabili. Stato registrato: NON ESEGUITO (nuovo protocollo).

**Mappatura di partenza:** PARZIALE. Baseline locale e campioni, non lock multipiattaforma, corpus completo o property testing.

Candidati sorgente da ispezionare: `verifica.py:None`; `scripts/verify_development.py:None`.

Candidati test esistenti: `app/tests/test_g0.py`.

**Consegna attesa dal ricevente:** rapporto del ticket con gap effettivi, file/simboli e fixture pertinenti, risultati e limiti separati per ogni controllo, revisione specialistica, evidenze e proposta di stato. Se la prova completa riguarda più ticket, registrare la parte effettivamente dimostrata e mantenere aperti i criteri residui.

