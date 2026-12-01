# Problemi e limiti noti — V14

| ID | Problema / evidenza | Risoluzione prevista |
|---|---|---|
| KI-01 | ~~Kernel non selezionato~~ → manifold3d proposto (ADR-003), in attesa di approvazione | G0-02–05 |
| KI-02 | ~~Lock e riproduzione Mac/Windows~~ → CI verde su 3 OS × 2 Python (V17); hardware dell'utente non provato | G0-01, G0-07 |
| KI-03 | ECC dichiarato, runtime non verificato | prima sessione Claude |
| KI-04 | Store schema v1 con recovery implementato (V17); G1-07 aggiornamenti e migrazioni oltre V8 da completare | G1-07 |
| KI-05 | Preview 128–1024 px, HEIC/SVG e pipeline full-resolution non collaudati | G2–G4 |
| KI-06 | 5 modi sperimentali, vettori e CAD avanzato mancanti | G4–G7 |
| KI-07 | 3MF profilo limitato; Bambu Studio/AMS e stampa non provati | G6-02/05, P36 |
| KI-08 | GPU/prestazioni/accessibilità e grafica definitiva non approvate | G1-01, G7, P37 |
| KI-09 | Clicker isolato, Flexi e meccanismi non collaudati fisicamente | G8–G9 |
| KI-10 | ~~AABB piatto e heightfield scollegati~~ → collegati a UI in V17 (piatto, terreno) | P20/P21, R07 |
| KI-11 | La maggioranza delle schede ha solo requisiti; audit non è analisi semantica automatica completa | tutti i ticket |
| KI-12 | CI multipiattaforma eseguita (V17, run 46770855480); non è certificazione dell'app desktop | G0-06/P31 |

Ogni nuova voce: ID, gravità, riproduzione, ambiente, ticket, evidenza, workaround se valido, stato. Non cancellare una voce senza risoluzione documentata. Nessuna di queste voci autorizza saltare il gate.

## V17
| ID | Problema / evidenza | Risoluzione prevista |
|---|---|---|
| KI-13 | QA indipendente lenta su mesh grandi: giroide “fine” 490k tri ≈ 65 s, standard ≈ 2–6 s; validate() ancora in Python puro | Vettorializzare validate(); worker con progresso (G1-04, G7-05) |
| KI-14 | Pieghe non complanari tra triangoli adiacenti e spessori minimi (K02.4) non controllati | G7-06 Mesh Doctor, G7-07 heatmap |
| KI-15 | Generatori Studio V8 (Image/Keychain/Magnet/Tray/Plate) restano sincroni e non usano ancora il kernel 3D | G1-04, G5 |
| KI-16 | Ricette: escursione cinematica della cerniera e ingranamento della coppia di ingranaggi non simulati; nessuna prova fisica | G9, G10-05 |
| KI-17 | Hash STL identici osservati su 3 OS (23/23), non garantiti per versioni future; accettazione resta su volumi e misure | G0-07 |
| KI-18 | Le immagini caricate nello store salvano larghezza/altezza fittizie (1×1) dal browser | G2-03 |
