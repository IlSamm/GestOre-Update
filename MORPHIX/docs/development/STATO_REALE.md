# Stato reale — V9 / integrazione ECC

Fonte aggiornata per lo stato, non sostituisce i requisiti V7/master. Tutti gli 11 gate G0–G10 sono aperti. Primo ticket G0-01. Le specifiche 198 pagine, 60 ticket, 165 passaggi, 79 comandi, 33 protocolli e i campioni sono conservati. L'implementazione attiva è `app/`; il Clicker storico resta isolato. La V8 anticipa alcune funzioni senza completare i gate. Non ridefinire come validati gli elementi storicamente testati solo in parte.

| Gate | Stato effettivo | Evidenza / lacuna |
|---|---|---|
| G0 | Parziale, attivo | Estrusioni piane, QA strutturale e rilettura; mancano kernel generale, CSG, intersezioni arbitrarie, benchmark e riproduzione Mac/Windows |
| G1 | Prototipo | Editor scuro, apertura/salvataggio JSON; no schema definitivo, migrazioni, autosave atomico |
| G2 | Prototipo | Fino a 20 immagini PNG/JPEG/WEBP/BMP/TIFF/AVIF se decoder disponibile; HEIC, SVG sicuro e gestione piena risoluzione mancanti |
| G3 | Prototipo | Composizione a livelli, filtri, sfondo uniforme; no maschere manuali, elaborazione batch, confronto live completo |
| G4 | Parziale | Profili raster semplificati; vera vettorializzazione e contorni condivisi da completare |
| G5 | Prototipo | Cinque modi geometrici: Image, Keychain, Magnet, Tray, Plate. Non sono moduli completi. Intarsi, incisioni, rilievi variabili, CSG avanzato mancanti |
| G6 | Parziale | STL e 3MF sperimentali, snapshot e controlli strutturali; compatibilità slicer/AMS e stampa non eseguite |
| G7 | Prototipo | Viewport WebGL e fallback software; GPU, performance, strumenti CAD e accessibilità completa non verificati |
| G8 | Storico isolato | Clicker in legacy_clicker; manca integrazione e collaudo fisico |
| G9 | Pianificato | Flexi e giunture non implementati |
| G10 | Pianificato / prototipi parziali | Figure, Logo, Fidget, Art, Utility avanzato, Engineering avanzato, AI, Library, Print, Render e fotogrammetria da completare |

## Limiti e correzioni V9
- Il flusso a singola immagine e risoluzione 256 px appartiene all'Image Lab storico; Personal Workshop usa composizione a 128–1024 px e conserva gli originali. Non dichiarare elaborazione full-resolution.
- Corretto messaggio limite file legacy 10 MB; rifiutate modalità sfondo e forma piastra sconosciute. 3MF: rilettura strutturale dei byte prodotti con reader del profilo core MORPHIX (non verifica generale 3MF/slicer). Il frontend scarta risposta di generazione superata e non scarica un export dopo cambio revisione. Queste modifiche non chiudono G0/G6/G7.
- ECC: configurazione di progetto e workflow presenti; attivazione effettiva su Claude Code rimane da collaudare. Nessun plugin o credenziale incorporati, nessun cambio alle preferenze globali. L'archivio iniziale non conteneva CLAUDE.md né .claude. Il testo completo di un eventuale prompt Master Development System esterno non era disponibile; il sistema qui presente integra i requisiti del repository e quelli dell'utente, non pretende una fusione di un documento non ricevuto.
- Consultare `VERIFICA_V9.txt` per esiti effettivamente eseguiti. Il test browser V9 con bridge HTTP ha verificato le due race di revisione, oltre alla generazione e al salvataggio. GPU non disponibile; nessuna nuova prova GPU o stampa fisica.

## Aggiornamento V10
Registro delle proposte, quarta skill locale e processo condiviso di innovazione aggiunti. Nessun cambiamento alle funzionalità applicative, ai gate o allo stato dei ticket. Il PDF master V7 e le prove V9 sono storici e conservati. Le nuove idee sono PROPOSTA; non sono funzioni collaudate o requisiti già approvati.

## V11
15 estensioni pianificate (N01–N15), 75 ticket, 240 passaggi, 48 protocolli; nessuna modifica applicativa, nessun nuovo test funzionale superato e nessun gate chiuso. Il PDF conserva 198 pagine storiche più 16 nuove. Il conteggio storico V9/V10 non va usato come stato corrente.


## V12 — Stato storico
113 ticket, 430 passaggi, 86 protocolli, 109 comandi; nuove schede P01–P38 pianificate. Audit iniziale eseguibile e backend AABB piatto/arrange aggiunti. Nessuna UI Print nuova, integrazione slicer o profilo X2D verificato. Prove software correnti in VERIFICA_V12.txt; nessun gate chiuso. Le altre estensioni sono da implementare o verificare con protocolli dedicati. ECC runtime, Mac/Windows, GPU e stampa fisica restano NOT_RUN.

## V13 — Stato storico
127 ticket, 500 passaggi, 100 protocolli, 123 comandi. R01–R14 pianificati; implementata solo primitive heightfield backend con test unitari. Non disponibile come generatore UI; nessun nuovo motore CAD, DEM, interfaccia o meccanismo collaudato. Il registro canonico integra i moduli preesistenti senza duplicazioni. Gate aperti e G0-01 attivo. Prove in VERIFICA_V13.txt.

## V14 — Stato corrente
Solo organizzazione, strumenti di sviluppo e audit; codice app/legacy, PDF e 127 ticket invariati. Registro derivato con 100 schede, 500 passaggi, 100 protocolli, 123 comandi. 33 schede con associazioni parziali/storiche; 67 da ispezionare. Nessun nuovo protocollo approvato, G0-01 attivo. La grafica definitiva non è approvata. Dipendenze osservate Linux non equivalgono a lock. Prove della consegna in VERIFICA_V14.txt.

## V15
15 nuovi specialisti locali consultivi, 16 totali, routing per 127 ticket e skill morphix-specialists. Il codice applicativo, le specifiche prodotto e le prove storiche sono conservati. Configurazione ECC invariata. Runtime degli agenti e del plugin non provato; nessun gate approvato.

## V16 — Consegna di sole istruzioni
Codice, configurazioni, test, campioni, PDF master, registri canonici, dashboard e checkpoint V15 invariati. Aggiunti mandato, guida dei 127 ticket, modello rapporto e messaggio iniziale. Nessuna suite, audit esecutivo, delega o prova fisica eseguita in questa revisione. Nessun nuovo esito o avanzamento funzionale. Il checkpoint G0-01 e i gate aperti rimangono quelli precedenti.

## V17 — Sviluppo effettivo (stato corrente)
Prima consegna con codice nuovo dopo V9. **G0**: kernel 3D (manifold3d) dietro adapter, CSG, trasformazioni, cavità, rivoluzione, level set; validatore indipendente con gusci/cavità e intersezioni esatte; benchmark 81 casi, corpus golden, property testing, CI multi-OS configurata — evidenza software PASS su Linux, gate non approvato. **G1**: store progetti con revisioni, commit atomico, autosave, recovery, archivio .morphix, Project Doctor, migrazione V8; job annullabili per i generatori. **G5-05**: Procedural Engine con 6 ricette originali (vaso, ingranaggio, scatola+coperchio, cerniera print-in-place, reticolo giroide, terreno) visibili e utilizzabili nella UI, con controlli misurati e export bloccato su fallimento. Collaudo browser automatico (Chromium) eseguito; slicer, Bambu Studio e stampa fisica NOT_RUN. Vedere VERIFICA_V17.txt.
