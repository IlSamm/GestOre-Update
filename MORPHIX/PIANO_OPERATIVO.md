# MORPHIX | Piano operativo unico

Consegna documentale V16 — stato di sviluppo V15, Personal Workshop + integrazione ECC. I passaggi e i collaudi sono destinati al ricevente durante lo sviluppo autorizzato. Per lo stato reale leggere `docs/development/STATO_REALE.md` e `STATE.json`; per il processo `docs/development/MASTER_DEVELOPMENT_SYSTEM.md`. Tutti i gate del prodotto sono aperti. I numeri e le soglie sono requisiti di progetto, non prestazioni già dimostrate. Riferimento tecnico: `docs/MORPHIX_Specifica_Master.pdf`. Nessun abbonamento, marketplace, negozio, account obbligatorio. Applicazione locale, originale, scura, fluida; non copia del riferimento.

## Procedura obbligatoria per ogni ticket
- [ ] Leggere requisito e dipendenze; esplicitare input/output, schema e unità.
- [ ] Definire caso nominale, limiti, errori e comportamento di annullamento/ripristino.
- [ ] Scrivere test ripetibili; registrare versione dipendenze e ambiente.
- [ ] Implementare una sola funzione, senza regressioni o controlli finti.
- [ ] Verificare i dati reali, l'interfaccia se coinvolta e la persistenza.
- [ ] Per geometrie: verificare dimensioni, topologia, volume, collisioni e rilettura indipendente quando applicabili.
- [ ] Per parti meccaniche: slicing, stampa e test fisico quando applicabili.
- [ ] Registrare esiti PASS/FAIL/BLOCCATO, prove e limitazioni; correggere i difetti critici.
- [ ] Ottenere approvazione del gate; aggiornare documentazione, campioni e archivio unico.

## G0 — Fondamenta e scelta kernel (ATTIVO; parziale)
Dipendenze: nessuna. G0.2 ha verificato 26 metodi automatici, profili piani e rilettura STL. Il vecchio Clicker non usa G0.2.
- [ ] G0-01 Riprodurre suite G0.2 su Mac e PC con versioni annotate; congelare dipendenze compatibili.
- [ ] G0-02 Spike Manifold: installare versione fissata, adattatore con interfaccia input/output in mm, provare cubi/sfere/estrusioni.
- [ ] G0-03 CSG 3D: unione, sottrazione, intersezione, cavità, gusci multipli, trasformazioni e specchiatura; confronto volumi analitici.
- [ ] G0-04 Validator: auto-intersezioni non adiacenti, gusci/cavità, contatti puntuali e per spigolo, triangoli degeneri, float32, coordinate estreme, orientamento, volume.
- [ ] G0-05 Benchmark comparativo con fixture e limiti di tempo/memoria; scegliere kernel con decisione documentata; preservare test G0.2.
- [ ] G0-06 Repository e CI, log, test automatici per ogni modifica; integrare adattatore e validatore.
- [ ] G0-07 Riproducibilità e lock multipiattaforma: IDEA-046; prerequisiti G0-01/G0-06. Scheda P31, test T-P31.
- [ ] G0-08 Golden Geometry Corpus: IDEA-047; prerequisiti G0-04/G0-06. Scheda P32, test T-P32.
- [ ] G0-09 Property Testing geometrico: IDEA-048; prerequisiti G0-04/G0-06. Scheda P33, test T-P33.
**Uscita:** suite nominale e negativa superata, decisione kernel motivata e riproducibile, nessuna geometria non valida ammessa come solido approvato. Non è ancora il collaudo fisico del prodotto.

## G1 — Workspace e archivio locale
Dipende da G0. Core/Editor essenziale.
- [ ] G1-01 Design system originale: viewport predominante, pannello contestuale, libreria visiva, modalità Crea/Precisione, contrasti, focus, scorciatoie, pannelli richiudibili.
- [ ] G1-02 Schema versionato del progetto, UUID, asset immutabili/hash, revisioni e unità mm.
- [ ] G1-03 Creazione, rinomina, salvataggio atomico, duplicazione, riapertura, autosave, recupero dopo crash, migrazioni.
- [ ] G1-04 Shell interattiva reale e comunicazione con il kernel; log e gestione errori, worker/coda annullabile.
- [ ] G1-05 Project Doctor — scheda N12, test T-N12; prerequisiti G1-02/G1-03.
- [ ] G1-06 Offline e diagnostica: IDEA-049; prerequisiti G1-04/G1-05. Scheda P34, test T-P34.
- [ ] G1-07 Crash Recovery e aggiornamenti: IDEA-050; prerequisiti G1-03/G1-05. Scheda P35, test T-P35.
**Uscita:** riaprire progetto senza perdita; crash simulato recuperato; nessun comando inattivo presentato come operativo.

## G2 — Importazione multipla (IMG-001)
Dipende da G1. Primo ticket immagine descritto nel PDF V6. PNG/JPEG/SVG iniziali; WebP, HEIC/HEIF, AVIF, BMP, TIFF progressivamente dopo verifica codec; non dichiarare formati non decodificati.
- [ ] G2-01 Caricamento simultaneo di 1, 5, 20 file, drag/drop e picker, errori individuali.
- [ ] G2-02 Verifica firma reale/MIME, dimensioni, decompressione, SVG sanitizzato senza script/risorse esterne, EXIF orientamenti 1–8, profilo colore e alpha.
- [ ] G2-03 Conservare originali e hash; preview ridotte separate, niente ridimensionamento invisibile della sorgente finale.
- [ ] G2-04 Gestire duplicati, coda, memoria, annullamento, ripetizione, file corrotti e limite dichiarato.
- [ ] G2-05 Appunti/fotocamera dove supportati; verifica HEIC e formati aggiuntivi su fixture indipendenti.
**Uscita:** T01–T10 del PDF superati, originali identici dopo riapertura, errori per file e UI reattiva. Nessuna IA o ricostruzione 3D in questa fase.

## G3 — Image Lab: elaborazione interna (IMG-002/003/004/006)
Dipende da G2.
- [ ] G3-01 Editor non distruttivo: crop, rotazione, flip, prospettiva, luminosità, contrasto, saturazione, nitidezza, rumore, undo/redo.
- [ ] G3-02 Maschere alpha, sfondo uniforme/per colore, pennello cancella/ripristina, pulizia bordi, anteprima prima/dopo; IA opzionale solo dopo pipeline deterministica.
- [ ] G3-03 Livelli: trasformazioni, opacità, ordine, composizione e scelta regole sovrapposizione; batch indipendente.
- [ ] G3-04 Palette: quantizzazione sui pixel del soggetto, unione, sostituzione, contagocce, HEX/RGB, aree isolate, materiali condivisi, rispetto dei profili filamento.
**Uscita:** fixture con alpha, fori e colori preservati; risultato composito riproducibile, originali immutati, undo e salvataggio coerenti. IMG-005 è percorso avanzato separato, non estrusione di foto.

## G4 — Vector Engine (IMG-007)
Dipende da G3.
- [ ] G4-01 Estrarre regioni condivise, curve e contorni esterni/interni da raster e SVG.
- [ ] G4-02 Vettorializzare con errore controllato in mm; preservare spigoli, fori, isole, adiacenze cromatiche.
- [ ] G4-03 Pulire autointersezioni 2D, punti ripetuti, contorni aperti e isole piccole con anteprima delle correzioni; gestire contatti degeneri senza unione arbitraria.
- [ ] G4-04 Misurare scostamento e partizione: nessun gap/overlap significativo, errore geometrico dichiarato.
**Uscita:** fixture raster e SVG, curve, fori, concavità, colori adiacenti e forme disconnesse superano i test del PDF. Niente estrusione a scalini nascosta.

## G5 — Geometry Engine (IMG-008/009)
Dipende da G4 e G0.
- [ ] G5-01 Basi predefinite e sagome, offset, fori, dimensioni, margini, raccordi e smussi.
- [ ] G5-02 Estrusione uniforme/per colore, rilievi, incisione, intarsio, bassorilievo, senza base; gestire volumi di materiale disgiunti e separazione delle parti.
- [ ] G5-03 Parametri e dipendenze; rigenerazione deterministica, unità mm, controlli precisione, triangolazione adattiva.
- [ ] G5-04 Test forme analitiche, curve, solidi, spessori, collisioni, cavità e casi limite; preview coerente con revisione del modello.
- [ ] G5-05 Procedural Engine condiviso: IDEA-054; prerequisiti G0-03/G0-04/G1-02/G5-03/G5-04. Scheda R01, test T-R01.
**Uscita:** solidi digitali validi, precisione misurata, nessun errore critico, geometrie corrispondenti alle proprietà e ai file esportabili.

## G6 — Export Engine e Print (MVP fisico)
Dipende da G5.
- [ ] G6-01 STL binario, trasformazioni, mm convenzionali, triangoli e coordinate finite; parser indipendente sui byte finali, blocco difetti.
- [ ] G6-02 3MF OPC/XML, relazioni, oggetti e componenti, unità, trasformazioni e materiali; validazione strutturale e rilettura indipendente.
- [ ] G6-03 Esportazioni atomiche e revisioni, ZIP parti separate, SVG/OBJ/GLB dove pertinenti; formati non disponibili dichiarati.
- [ ] G6-04 Profilo stampante/ugello/materiale, piatto, spessore minimo, supporti stimati; distinguere avvisi da errori.
- [ ] G6-05 Importare in Bambu Studio e verificare misure, parti, colori/AMS e slicing; stampare almeno geometria semplice, foro, profilo curvo e multicolore; registrare risultati e misure.
- [ ] G6-06 Benchmark su Mac/PC: fluidità e latenza; misurare p95 e scene di riferimento, non usare soltanto medie.
- [ ] G6-07 Export Inspector — scheda N13, test T-N13; prerequisiti G6-01/G6-02/G6-03.
- [ ] G6-08 Tolerance Lab — scheda N02, test T-N02; prerequisiti G6-04/G6-05.
- [ ] G6-09 Virtual Print Bed: IDEA-035; prerequisiti G6-04. Scheda P20, test T-P20.
- [ ] G6-10 Auto Arrange: IDEA-036; prerequisiti G6-04/G6-09. Scheda P21, test T-P21.
- [ ] G6-11 Smart Orientation: IDEA-037; prerequisiti G6-04/G6-09. Scheda P22, test T-P22.
- [ ] G6-12 Support Analyzer: IDEA-038; prerequisiti G6-04/G6-11. Scheda P23, test T-P23.
- [ ] G6-13 Print Calibration: IDEA-042; prerequisiti G6-08. Scheda P27, test T-P27.
- [ ] G6-14 End-to-end stampa e regressione: IDEA-051; prerequisiti G6-05/G6-06. Scheda P36, test T-P36.
**Uscita:** percorso immagine→STL/3MF→slicer→stampa dimostrato, nessun difetto critico nei casi approvati; precisione digitale distinta dalla tolleranza fisica.

## G7 — Editor di precisione completo
Dipende da G6; UI progressiva di G1 continua.
- [ ] G7-01 WebGL reale: orbita, zoom, pan, ortografica/prospettiva, cubo vista, luci, griglia, selezione/raycast, isolamento, clipping e wireframe.
- [ ] G7-02 Manipolazione X/Y/Z, trasformazioni numeriche, snapping, allineamento, grouping, booleane, undo/redo; tutte modificano la geometria/revisione reale.
- [ ] G7-03 Testi/font, forme, SVG, componenti e miniature generate da modelli reali; proprietà contestuali e materiali.
- [ ] G7-04 Viste esplose, misure, modalità Crea/Precisione/Stampa; controlli geometrici, collisioni e gestione revisioni stale.
- [ ] G7-05 Prestazioni: 60 FPS target su scene standard, risposta <=100 ms target, generazione standard <=3 s dopo vettori; registrare dispositivo/scena, p95, memoria, perdita contesto e recupero.
- [ ] G7-06 Mesh Doctor — scheda N01, test T-N01; prerequisiti G0-04/G7-04.
- [ ] G7-07 Printability Heatmap — scheda N03, test T-N03; prerequisiti G6-04/G7-04.
- [ ] G7-08 Parametric Timeline — scheda N05, test T-N05; prerequisiti G5-03/G1-02/G7-02.
- [ ] G7-09 Model Compare — scheda N06, test T-N06; prerequisiti G1-03/G7-04.
- [ ] G7-10 Reference Workspace — scheda N09, test T-N09; prerequisiti G2-03/G3-03/G7-01.
- [ ] G7-11 Command Palette — scheda N14, test T-N14; prerequisiti G1-01/G7-02.
- [ ] G7-12 Sketch Studio: IDEA-016; prerequisiti G7-02/G7-08. Scheda P01, test T-P01.
- [ ] G7-13 Sculpt Studio: IDEA-017; prerequisiti G7-01/G7-06. Scheda P02, test T-P02.
- [ ] G7-14 Surface Studio: IDEA-018; prerequisiti G0-05/G7-08/G7-12. Scheda P03, test T-P03.
- [ ] G7-15 Model Modifier: IDEA-019; prerequisiti G7-02/G7-08. Scheda P04, test T-P04.
- [ ] G7-16 Smart Hollow: IDEA-020; prerequisiti G0-03/G7-06. Scheda P05, test T-P05.
- [ ] G7-17 Pattern Studio: IDEA-021; prerequisiti G7-02/G7-08. Scheda P06, test T-P06.
- [ ] G7-18 Texture Studio: IDEA-022; prerequisiti G5-03/G7-06. Scheda P07, test T-P07.
- [ ] G7-19 Parametric Templates: IDEA-024; prerequisiti G1-03/G7-08. Scheda P09, test T-P09.
- [ ] G7-20 Regressione grafica e performance: IDEA-052; prerequisiti G7-01/G7-05. Scheda P37, test T-P37.
- [ ] G7-21 Pattern & Lattice — estensione Pattern Studio: IDEA-055; prerequisiti G5-05/G7-17/G7-06. Scheda R02, test T-R02.
- [ ] G7-22 Modifica universale mesh — estensione editor: IDEA-062; prerequisiti G0-03/G7-06/G7-13/G7-15/G7-18. Scheda R09, test T-R09.
- [ ] G7-23 Color Painting e separazione geometrica: IDEA-063; prerequisiti G3-04/G5-02/G7-01/G7-18/G6-02. Scheda R10, test T-R10.
**Uscita:** test end-to-end dei comandi, export identico alla revisione visualizzata, salvataggio stabile e benchmark reali; interfaccia originale scura approvata.

## G8 — Morphix Clicker
Dipende da G7 e G6. Il legacy è soltanto un riferimento.
- [ ] G8-01 Misurare uno switch reale, datasheet, stelo, clip, corsa, ingombro; profilo parametrico e provini tolleranza.
- [ ] G8-02 Base, alloggiamento, stelo/pulsante, pareti, ritenzione, inserimento/rimozione, corsa libera e collisioni durante pressione.
- [ ] G8-03 Immagine/logo/testo o modello importato; rilievi colorati, asole e magneti; divisione del modello e separazione parti.
- [ ] G8-04 Switch multipli, posizionamento, orientamento, pulsanti indipendenti, layout e interferenze.
- [ ] G8-05 Vista esplosa, simulazione cinematica e stampa/assemblaggio; prove 1.000 pressioni senza blocchi o rotture (obiettivo interno), risultati per profilo reale.
**Uscita:** prima singolo validato, poi multipli e conversione da STL; test fisici documentati, nessuna compatibilità universale presunta.

## G9 — Morphix Flexi
Dipende da G7 e G6.
- [ ] G9-01 Standard connettori, pose, limiti, quote e tolleranze; prototipi di un tipo di articolazione con più giochi.
- [ ] G9-02 Tre segmenti print-in-place, slicing, prova separazione e movimento, collisioni lungo l'intervallo di rotazione.
- [ ] G9-03 Libreria originale di teste/corpi/code/zampe/occhi/ali/accessori con punti di collegamento, versioni e miniature.
- [ ] G9-04 Composizione modulare, segmenti, proporzioni, colori, accessori, asola/magnete e simulazione; impedire combinazioni incompatibili.
- [ ] G9-05 Conversione assistita di modello statico: segmentazione, tagli e connettori; non promettere conversione arbitraria perfetta.
- [ ] G9-06 Smart Assembly — scheda N04, test T-N04; prerequisiti G7-02/G9-01.
- [ ] G9-07 Libreria procedurale originale e moduli anatomici: IDEA-056; prerequisiti G5-05/G9-03/G9-04/G9-06. Scheda R03, test T-R03.
**Uscita:** giunto e creature campione stampati, movimenti e resistenza verificati, nessuna fusione indesiderata; export coerente.

## G10 — Espansione personale (una voce alla volta)
Dipende da G7; meccanismi dipendono dai rispettivi gate G8/G9. Ogni sottogate ha una specifica nel PDF e deve ricevere ticket/test dedicati prima di implementare.
- [ ] G10-01 Keychain: fori/asole rinforzate, fronte/retro, nomi batch, QR testato fisicamente, sede NFC.
- [ ] G10-02 Magnet: cavità circolari/rettangolari, ritenzione e inserimento, prove dimensionali e sicurezza piccoli magneti.
- [ ] G10-03 Logo: font, rilievi/intarsi, scritte e insegne, supporti, LED e cavi; verifica termica/elettrica separata se applicabile.
- [ ] G10-04 Figure: componenti modulari, pose, accessori, basi, separazione e incastri, verifica di stampa.
- [ ] G10-05 Fidget: ingranaggi, slider, spinner, infinity cube, magneti/cuscinetti; ogni meccanismo provato singolarmente.
- [ ] G10-06 Art: litofanie, rilievi e mappe di profondità, curve, cornici e cambi filamento; calibrare spessori e verificare luce.
- [ ] G10-07 Utility: organizer, divisori, supporti, Gridfinity, passacavi, fissaggi; dimensioni e prove di assemblaggio.
- [ ] G10-08 Engineering: scocche PCB, aperture, inserti, coperchi, filettature, ventilazione e sezioni; esportazione STEP solo con kernel CAD idoneo; nessuna certificazione strutturale/termica automatica.
- [ ] G10-09 Library/Print/Render: asset originali, punti di connessione, versioni, profili stampante, piatti, anteprime e render del modello effettivo; mantenere provenienza delle dipendenze e asset.
- [ ] G10-10 IMG-005: ricostruzione 3D da più foto con sovrapposizione e calibrazione/scala, pose camera, nuvola/mesh, riparazione, test metrici; gestire riflessi, occlusioni e foto insufficienti. Separata dalla conversione 2.5D.
- [ ] G10-11 AI locale o opzionale: assistenza alla progettazione, segmentazione e generazione di idee; parametri e geometrie validate, niente invio foto senza consenso.
- [ ] G10-13 Material Studio — scheda N07, test T-N07; prerequisiti G3-04/G6-04/G10-09.
- [ ] G10-14 Smart Split — scheda N08, test T-N08; prerequisiti G0-03/G6-04/G10-08.
- [ ] G10-15 Variant Generator — scheda N10, test T-N10; prerequisiti G5-03/G10-01.
- [ ] G10-16 Component Builder — scheda N11, test T-N11; prerequisiti G9-03/G10-09.
- [ ] G10-17 AI Design Assistant — scheda N15, test T-N15; prerequisiti G10-11.
- [ ] G10-20 Scan Studio: IDEA-026; prerequisiti G10-10/G7-06. Scheda P11, test T-P11.
- [ ] G10-19 Photo to Figure: IDEA-025; prerequisiti G10-04/G10-10/G10-20. Scheda P10, test T-P10.
- [ ] G10-21 Blueprint to 3D: IDEA-027; prerequisiti G7-02/G10-08/G7-12. Scheda P12, test T-P12.
- [ ] G10-22 STL to Editable Model: IDEA-028; prerequisiti G7-06/G10-08. Scheda P13, test T-P13.
- [ ] G10-18 Reverse Engineering: IDEA-023; prerequisiti G7-02/G10-08/G10-20/G10-22. Scheda P08, test T-P08.
- [ ] G10-23 Egg Maker: IDEA-029; prerequisiti G10-06/G10-08. Scheda P14, test T-P14.
- [ ] G10-24 Stamp Maker: IDEA-030; prerequisiti G10-01/G10-03. Scheda P15, test T-P15.
- [ ] G10-25 Lamp Maker: IDEA-031; prerequisiti G10-03/G10-06/G10-08. Scheda P16, test T-P16.
- [ ] G10-26 Puzzle Maker: IDEA-032; prerequisiti G10-05/G9-06. Scheda P17, test T-P17.
- [ ] G10-27 Dock Maker: IDEA-033; prerequisiti G10-07/G10-08. Scheda P18, test T-P18.
- [ ] G10-28 Box Maker: IDEA-034; prerequisiti G10-07/G10-08/G7-16. Scheda P19, test T-P19.
- [ ] G10-29 Filament Manager: IDEA-039; prerequisiti G10-13. Scheda P24, test T-P24.
- [ ] G10-30 AMS Color Mapping: IDEA-040; prerequisiti G3-04/G6-02/G10-13/G10-29. Scheda P25, test T-P25.
- [ ] G10-31 Print History: IDEA-041; prerequisiti G10-09. Scheda P26, test T-P26.
- [ ] G10-32 Failure Lab: IDEA-043; prerequisiti G10-09/G10-31. Scheda P28, test T-P28.
- [ ] G10-33 Assembly Guide: IDEA-044; prerequisiti G9-06/G10-09. Scheda P29, test T-P29.
- [ ] G10-34 MORPHIX Intelligence: IDEA-045; prerequisiti G10-17/G6-13. Scheda P30, test T-P30.
- [ ] G10-35 API contracts e plugin locali: IDEA-053; prerequisiti G10-16/G0-07. Scheda P38, test T-P38.
- [ ] G10-36 Popping Maker: IDEA-057; prerequisiti G5-05/G8-05/G9-07/G10-04/G10-28. Scheda R04, test T-R04.
- [ ] G10-37 Mold Maker: IDEA-058; prerequisiti G5-05/G7-06/G7-16/G10-22. Scheda R05, test T-R05.
- [ ] G10-38 Kinetic Maker — estensione Fidget: IDEA-059; prerequisiti G5-05/G9-06/G10-05/G10-08. Scheda R06, test T-R06.
- [ ] G10-39 Terrain Maker: IDEA-060; prerequisiti G5-05/G6-01/G6-02/G7-06/G10-06. Scheda R07, test T-R07.
- [ ] G10-40 Automata Maker — modalità di Kinetic Maker: IDEA-061; prerequisiti G9-07/G10-38/G10-04. Scheda R08, test T-R08.
- [ ] G10-41 Engineering Lab — estensione meccanica: IDEA-064; prerequisiti G6-08/G6-13/G7-07/G9-06/G10-08/G10-38. Scheda R11, test T-R11.
- [ ] G10-42 Conversione e riparazione universale file: IDEA-065; prerequisiti G2-02/G2-05/G6-03/G7-06/G10-22. Scheda R12, test T-R12.
- [ ] G10-43 Produzione batch e ottimizzazione — estensione Print: IDEA-066; prerequisiti G6-10/G6-14/G10-15/G10-30/G10-31/G10-33. Scheda R13, test T-R13.
- [ ] G10-44 MORPHIX Builder — generatore di generatori: IDEA-067; prerequisiti G5-05/G7-19/G9-07/G10-16/G10-35/G10-42. Scheda R14, test T-R14.
- [ ] G10-12 Stabilizzazione: regressione completa, prestazioni, backup/restore, compatibilità piattaforme, documentazione e installazione. Nessuna funzione commerciale.
**Uscita:** approvazione distinta di ciascun generatore; niente integrazioni premature. Il prodotto è completo solo dopo collaudo dei requisiti applicabili, non dopo la presenza di tutte le schermate.

## Registro da compilare per ciascun test
ID requisito | versione/commit | fixture/hash | ambiente | input/parametri | risultato atteso | risultato misurato | PASS/FAIL/BLOCCATO | allegato/evidenza | difetto | approvazione.
Per stampe: slicer e versione, stampante, ugello, materiale, layer, orientamento, tempo, misure nominali/reali, foto, prova funzionale. I limiti fisici dipendono dal profilo reale.

## Prossima azione unica
G0-01/G0-02: riproduzione dell'ambiente e confronto kernel. Non aprire nuovi generatori prima della chiusura G0. I test passati sul prototipo non autorizzano a saltare gate.

## Revisione V7 — Specifiche esecutive
Il PDF master contiene 198 pagine (38 nuove + 160 precedenti). Le schede V7 sono disponibili anche in `docs/specifiche_esecutive/SPECIFICHE_V7.md`. `BACKLOG.csv` collega i 60 ticket G0–G10 ai test; `TASK_ELEMENTARI.csv` contiene 165 passaggi; `CATALOGO_COMANDI.csv` documenta 79 comandi; `MATRICE_TEST.csv` contiene 33 protocolli ancora da eseguire. Il JSON Schema è un contratto proposto, non l’API attiva. G0.2 è la base geometrica storica del sorgente attivo V8/V9; nessun gate è stato chiuso. In caso di conflitto V7 prevale, poi G0.2/V6 e fonti precedenti. Tutti i nuovi PASS richiedono evidenza.

## V10 — Registro delle opportunità
Le nuove idee non approvate sono in `docs/development/IDEAS.csv`; il processo è definito in `docs/development/INNOVATION.md`. Il registro è parte del pacchetto unico; IDEA-001–015 sono ora integrate nel backlog vincolante come requisiti pianificati. Nessuna idea modifica l'ordine dei gate; un'estensione approvata aggiorna il ticket pertinente, i test e le specifiche, evitando duplicazioni.

## V11 — Estensioni pianificate
Le 15 idee ChatGPT sono incluse su richiesta dell’utente. Seguire `IDEAS_IMPLEMENTATION.csv` per i prerequisiti e le schede N01–N15. G6-08 Tolerance Lab prepara i profili da usare in G8/G9; G10-12 stabilizzazione viene eseguito dopo G10-13–17. L’approvazione di inclusione non chiude gate e non dichiara i test superati. Totali storici V11: 75 ticket, 240 passaggi, 48 protocolli, 79 comandi baseline (nuovi comandi da registrare durante implementazione).

## V12 — Audit iniziale e priorità
Prima di qualsiasi nuovo ticket eseguire `python scripts/audit_project.py --run-tests`; leggere il report locale e distinguere prove parziali, fallimenti e NOT_RUN. Le estensioni P01–P38 sono pianificate, non approvate come implementazioni. G0-01 resta attivo.

## V13 — Generazione procedurale e integrazione
Schede R01–R14, prerequisiti in IDEAS_IMPLEMENTATION.csv. Riusare i moduli canonici indicati nel documento `docs/specifiche_esecutive/PROCEDURAL_ENGINE.md`; non duplicare generatori. Il checkpoint rimane G0-01. La primitive terrain_solid è parziale e non autorizza chiusure.
