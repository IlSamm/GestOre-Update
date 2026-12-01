# MORPHIX — Specifiche esecutive V7 | Uso personale

Questa revisione integra la specifica V6/G0.2 e il piano G0–G10, non sostituisce il codice né certifica funzioni future. In caso di conflitto prevalgono questi chiarimenti V7, poi le correzioni G0.2 e la V6; i risultati storici rimangono storici. Tutti i nuovi test sono da eseguire: le prove pregresse non chiudono automaticamente un gate. Un solo ZIP cumulativo; niente account obbligatorio, abbonamenti, negozi, marketplace o gestione commerciale. La provenienza dei componenti e delle dipendenze resta documentata.

## Sequenza vincolante
G0 kernel e validatore → G1 workspace e salvataggio → G2 import multiplo → G3 elaborazione → G4 vettori → G5 solidi → G6 STL/3MF e prova fisica → G7 editor avanzato → G8 clicker → G9 flexi → G10 altri generatori uno alla volta. La shell G1 include il viewport minimo necessario alle prove G5/G6; l’editor avanzato è G7. G10 non deve essere implementato in parallelo con il MVP. G10.09 Library/Print/Render amplia servizi minimi già utilizzati dai gate precedenti.

## Schermate e stati
- Home locale: apri/nuovo, recenti e recupero; nessun login. Empty state con import guidato, non demo fake. Impostazioni per cartella, tema e profilo stampa.
- Workspace desktop: top bar sottile, viewport 70–80% a pannelli aperti, dock contestuale non fisso se non necessario, inspector ridimensionabile a destra, asset tray inferiore richiudibile. Palette carbone #101116, superfici #191B23, accento #A6A0FF, testo #F1F1F5. Wordmark provvisorio; niente copia del sito di riferimento.
- Image workspace: thumbnails con stati, comparatore originale/elaborato, stack non distruttivo, maschere, layer e palette. Separare vista foto da composizione mm; accesso diretto ai problemi.
- Crea: modello protagonista, libreria di miniature generate da geometrie reali, categorie contestuali, controlli cromatici e dimensioni semplici. Precisione: stessi camera e selezione, proprietà numeriche, snap, booleane, misure e sezioni. Stampa: piatto, pose, materiali, report, export. Layout responsive: sotto 1280 px inspector a cassetto, niente toolbar duplicate; tablet touch, desktop priorità.
- Dialog export: formato, revisione, qualità, parti, unità, materiali, warnings, percorso; mostra stato preparazione/rilettura e risultato effettivo. Errori critici e controlli obbligatori mancanti impediscono export approvato. È possibile salvare il progetto in errore.
- Stati asincroni: queued → running → succeeded/failed/cancelling → cancelled; risultato stale se revisione diversa. Non mostrare percentuali inventate. Disabilitare solo azione incompatibile, preservare interazione camera. Undo invalida job vecchi; anteprima stale esplicitamente marcata. Nessun pulsante finto.

## Contratti implementativi (proposta, da congelare a G0/G1)
Trasporto locale iniziale: REST o bridge worker; non esporre il server in rete. Endpoint seguenti sono proposti, non presenti nel prototipo. POST /v1/projects crea progetto; GET /v1/projects/{id} legge manifest; POST /v1/projects/{id}/commands applica comando tipizzato con expectedRevision; POST /v1/projects/{id}/assets riceve file multipart e crea job; POST /v1/jobs/{id}/cancel annulla; GET /v1/jobs/{id} stato e report; POST /v1/projects/{id}/exports crea job snapshot. GET /v1/jobs/{id}/artifact restituisce file solo dopo successo. Risposte: 201 create, 202 job, 400 schema errato, 404 ID assente, 409 revisione stale, 413 limite, 415 formato non supportato, 422 vincolo geometrico, 507 spazio insufficiente, 500 imprevisto con codice tracciabile. Se bridge locale usa stessi codici semantici, non necessariamente HTTP. Comandi non idempotenti richiedono commandId deduplicato; salvataggio compare-and-swap su revisione. Mai fidarsi di percorsi ricevuti dal frontend.

Command {commandId,projectId,expectedRevision,type,entityIds,params}; Job {jobId,projectId,revisionId,stage,inputHashes,params,kernelVersion,quality}; Result {status,geometryRefs,diagnostics,boundsMm,metrics,elapsedMs}; Issue {code,severity,entityId,message,method,measurement,suggestedAction}. Severity error/warning/info; obbligatorietà del controllo distinta dall’esito. Errore non muta ultimo snapshot valido. JSON Schema allegato descrive manifest minimo, non dimostra compatibilità con il prototipo. Coordinate destrorse Z alto; matrici 4×4 row-major per il contratto serializzato, vettori colonna, parent×local; adapter converte esplicitamente in convenzione libreria. Parametri operazione per ogni comando devono essere definiti e versionati prima della sua implementazione; non accettare params arbitrari in produzione. Validazione semantica supplementare obbligatoria: ID unici, riferimenti esistenti, DAG senza cicli, numeri finiti, matrice non singolare, path confinati, hash asset, materiale e profilo compatibili. JSON Schema da solo non li garantisce.

## Formato di archivio e risorse
.morphix = ZIP con manifest.json, assets/original/<sha256>, assets/proxy/<sha256>, geometry/<hash>, journal/commands.jsonl, previews/ e report/. Cache eliminabile, originali e parametri indispensabili. Protezione path traversal, limite decompressi, riferimenti, verifica hash e backup. Nuovi formati o migrazioni richiedono fixture. Mesh reference, hardware e parti stampabili hanno ruoli distinti. I dati del progetto non sono G-code.

## Procedura di sviluppo per ciascun ticket
Leggere il gate; fissare contratto, input, parametri e dipendenze; creare fixture nominale e negativa; implementare un passaggio; eseguire test headless; se UI, provare comando e stati; se export, rileggere byte con parser distinto; se meccanico, passare slicer/stampa e misurare; registrare ambiente, commit, hash, risultati e difetti; aggiornare piano e documentazione; approvazione utente prima del gate successivo. Non saltare G0 per costruire nuove schermate.


## Schede esecutive


### K01 — Riproduzione e scelta del kernel (G0)

**Input:** Prototipo G0.2, Python e dipendenze; fixture esistenti; candidato Manifold con versione e piattaforma fissate.

1. Eseguire verifica.py in ambiente pulito e registrare versioni e tempi.
2. Implementare adapter headless createPrimitive, extrude, boolean, transform, tessellate, validate senza dipendere dal renderer.
3. Confrontare risultati sui 12 profili e tre solidi analitici, ripetere a scale 0,1× e 10×.
4. Misurare 20 job per fixture e RAM di picco; scegliere kernel con ADR, non in base alla sola velocità.
5. Integrare adapter mantenendo i 26 test attuali; fallimento conserva il backend di riferimento e blocca G0.

**Output:** ADR kernel, log, fixture, adapter e geometrie con unità mm.

**T-K01 — Accettazione:** Cubi 10 mm sovrapposti di 5 mm su X: unione 1500, differenza 500, intersezione 500 mm³; tolleranza max(0,01 mm³; 0,1%). Confrontare bounds ±0,05 mm; test trasformazioni e cavità.

**Blocco / limite:** Manifold non ancora collaudato; non promettere fillet BRep o STEP con kernel mesh.


### K02 — Validatore geometrico indipendente (G0)

**Input:** Mesh indicizzata in mm, ruoli dei gusci, bounds attesi, profilo precisione.

1. Verificare array, coordinate finite, indici e area triangoli > epsilon documentato.
2. Contare ogni spigolo orientato; verificare fan per vertice, componenti connesse e winding.
3. Costruire BVH; controllare coppie non adiacenti, inclusioni tra gusci e orientamento cavità; distinguere intersezione da contatto.
4. Controllare bounds, volume firmato, spessori critici e interpenetrazioni non ammesse; ripetere sui byte finali STL.
5. Emettere issue localizzate con misura e severità; bloccare approvazione se un controllo obbligatorio non è disponibile.

**Output:** Report con revisione, metodo, soglia, metriche, esito per controllo e triangoli coinvolti.

**T-K02 — Accettazione:** Fixture: tetraedro chiuso, faccia duplicata, triangolo collineare, vertice pinzato, guscio invertito, due cubi interpenetranti e STL troncato. Ciascun difetto critico deve essere rilevato, o test BLOCKED.

**Blocco / limite:** Controllo topologico G0.2 parziale; auto-intersezioni generali da implementare.


### K03 — Curve, CSG e riparazione conservativa (G0)

**Input:** Profilo con curve, tolleranza cordale e volumetrica; mesh sorgente; operazione booleana.

1. Selezionare qualità standard/fine e stimare segmenti per deviazione cordale e volume; nessuna semplificazione preview nell’export.
2. Eseguire CSG dopo validazione operandi; classificare contatti degeneri prima di unire.
3. Per riparare, duplicare sorgente, saldare solo entro epsilon concordato, rimuovere duplicati e degeneri; proporre chiusura dei buchi con confronto esplicito.
4. Rivalidare; mostrare delta volume, bounds e topologia prima di confermare.
5. Se fillet, shell o CAD non supportati dal kernel, rifiutare con diagnostica e aprire spike dedicato.

**Output:** Solido e mesh di produzione, rapporto modifiche o errore senza mutazioni.

**T-K03 — Accettazione:** Cerchi Ø5/30/100: deviazione cordale target 0,02 mm e errore volume ≤0,1%; punto tangente rifiutato come unione; foro intenzionale non chiuso dal repair.

**Blocco / limite:** La qualità superficiale digitale non dimostra accuratezza fisica.


### W01 — Progetto locale e recupero (G1)

**Input:** Nuovo progetto o archivio .morphix; UUID, versione schema, originali e journal.

1. Creare manifest e cartella/cache per hash; separare originale immutabile, parametri e dati rigenerabili.
2. Applicare comandi con revisione attesa; incrementare revisione solo a commit riuscito.
3. Autosave dopo 2 s di inattività come valore iniziale; scrivere temporaneo, rileggere hash, sostituire atomicamente dove supportato.
4. Mantenere ultimo commit valido; migrare su copia; validare percorsi, dimensione ZIP decompressa, riferimenti e hash.
5. Ripristinare dopo crash; distinguere salvataggio riuscito, pendente, errore e sola lettura.

**Output:** Archivio portabile, revisioni, backup e messaggi di recupero.

**T-W01 — Accettazione:** 5 asset e 3 revisioni; simulare interruzione scrittura, hash errato, path traversal, quota piena; ripristinare ultimo commit senza cambiare originali.

**Blocco / limite:** Scelta storage browser/desktop da decidere in ADR; nessun account obbligatorio.


### W02 — Workspace originale e macchina a stati (G1)

**Input:** Progetto, asset, selezione, job, revisione, preferenze visuali.

1. Top bar con progetto, Crea/Precisione, salvataggio e export; viewport dominante; dock contestuale; inspector e asset tray richiudibili.
2. Separare stato visuale da dominio; camera, griglia e vista esplosa non alterano il modello.
3. Stati progetto: vuoto, pronto, modificato, salva, salvato, errore, recupero; job: queued, running, cancelling, cancelled, succeeded, failed, stale.
4. Ogni feedback di job è misurato per fase; revision mismatch scarta risultato; mantenere ultima mesh valida con indicazione obsoleta.
5. Comandi reali o non disponibili esplicitamente; Esc annulla interazione, Ctrl/Cmd+Z undo, focus da tastiera.

**Output:** Shell navigabile, stato coerente, gestione errori e job annullabili.

**T-W02 — Accettazione:** 1280×720, 1440×900 e tablet; passare modalità preservando camera; modifiche rapide durante job; crash, undo e retry; niente clipping o comandi finti.

**Blocco / limite:** Layout ispirato alla semplicità del riferimento ma originale; logo tipografico provvisorio.


### I01 — Importazione multipla e decodifica (G2)

**Input:** 1–20 file PNG/JPEG/WEBP/SVG P0; P1 HEIC/HEIF, AVIF, BMP, TIFF, GIF frame scelto.

1. Picker/drop multiplo; controllare firma, MIME e limiti iniziali 25 MB/file, 150 MB/batch, 24 MP/file prima di allocare.
2. Hash bytes; deduplicare storage ma non istanze; originali immutabili.
3. Decode worker singolo; EXIF 1–8 una sola volta, profilo ICC verso sRGB, preservare alpha; SVG mantenuto vettoriale con parser senza script, entità o rete.
4. Generare thumbnail e proxy; non imporre proxy 256 px all’export; mostrare stato per asset, annulla/riprova.
5. Persistenza e riapertura; codec aggiuntivi solo con fixture e prova piattaforma.

**Output:** Asset record, originalPath, proxyPath, thumbnail, dimensioni e diagnostica per file.

**T-I01 — Accettazione:** 1/5/20 file; EXIF 1–8, trasparenza, SVG attivo, MIME errato, duplicato, oversize, cancel/retry, hash dopo riapertura. Un file guasto non annulla gli altri.

**Blocco / limite:** Appunti/fotocamera e codec variabili: UI espone solo capacità provate.


### I02 — Editor fotografico non distruttivo (G3)

**Input:** Originale normalizzato, stack operazioni, proxy, canvas in px e mm.

1. Crop in coordinate sorgente, rotazione 90° o libera, flip, omografia da 4 punti non degeneri; mantenere trasformazione 3×3.
2. Regolazioni in spazio definito: esposizione moltiplica canali lineari per 2^EV, contrasto rispetto al pivot esplicito, saturazione rispetto luminanza; clip solo nel formato di uscita.
3. Denoise/nitidezza configurabili e ordine registrato; rendering proxy durante drag e full-quality al commit.
4. Undo/redo per comando, confronto originale/elaborato, reset selettivo; batch per parametri compatibili e preview individuale.
5. Rigenerare a risoluzione dichiarata per scala in mm; cancellare cache dipendenti non originali.

**Output:** Edit stack versionato, immagine elaborata e misura di risoluzione effettiva.

**T-I02 — Accettazione:** Griglia 100×60 px: crop 50×30, rotazione 90°→30×50, flip doppio identico; omografia singolare rifiutata; undo riproducibile e hash sorgente invariato.

**Blocco / limite:** Filtri e interpolazione esatta da fissare con fixture; non dichiarare fedeltà assoluta.


### I03 — Maschere, sfondo e pennelli (G3)

**Input:** RGBA, alpha originale, colore selezionato, soglia e stroke in coordinate asset.

1. Mantieni alpha originale e maschera utente separati; soglia alpha per geometria dichiarata.
2. Per sfondo uniforme usa flood-fill 4-connesso dai bordi su distanza colore esplicita (es. ΔE76 in Lab); modalità globale solo su conferma.
3. Pennello add/subtract con raggio e durezza; salva stroke in coordinate sorgente, zoom non influenza risultato.
4. Morfologia con raggio in mm quando scala nota, preview differenza, conteggio fori e isole; non cancellare zone simili interne automaticamente.
5. Maschera vuota blocca vettorializzazione; IA locale opzionale in G10, fallback manuale sempre.

**Output:** Maschera binaria e alpha di preview, copertura, hash, warning.

**T-I03 — Accettazione:** Sfondo bianco con foro e soggetto bianco interno: flood-fill conserva zone non connesse; tutto trasparente produce errore; annulla stroke e confronto.

**Blocco / limite:** Fondo complesso senza segmentazione affidabile richiede correzione manuale.


### I04 — Composizione di immagini e batch (G3)

**Input:** Layer con assetId, transform2D, zOrder, face, mask, mapping materiali; preset batch.

1. Posizionare in canvas mm, allineare, duplicare, bloccare, nascondere; mantenere foto originali.
2. Per quota/faccia, risolvere regioni visibili in ordine: Ri=Si meno unione delle silhouette sovrastanti; in 3D eliminare interpenetrazioni tra materiali.
3. Distinguere opacità visiva da materiale stampabile; fronte/retro usa piano locale orientato sulla normale uscente.
4. Batch: applicare preset a ogni asset, generare risultati indipendenti; nomi univoci, retry per singolo elemento, manifest degli errori.
5. Foto dello stesso oggetto possono essere reference o ingresso fotogrammetria, mai fuse arbitrariamente in una geometria.

**Output:** Composizione con regioni non ambigue; batch con risultati separati.

**T-I04 — Accettazione:** Due quadrati 20×20 con sovrapposizione 10×20: area visibile totale 600 mm²; fronte/retro leggibili; 10 varianti con un errore isolato.

**Blocco / limite:** Layer opaco/alpha parziale richiede scelta esplicita di conversione.


### I05 — Palette e materiali (G3)

**Input:** Pixel soggetto mascherati, numero slot, base, colori protetti e seed.

1. Escludere sfondo; trasformare RGB in Lab; clustering deterministico, dithering off di default.
2. Associare regionId e materialId stabili; modificare colore, unire, remap, contagocce, HEX/RGB.
3. Conteggiare slot totali inclusa base; se 5 materiali e 4 slot, bloccare o proporre merge esplicito.
4. Eliminare micro-isole in base area mm² e larghezza mm, evidenziare quelle scartate, conservare trasparenza.
5. Riassegnare materiale senza rigenerare topologia se regioni non cambiano; invalidare geometria se cambiano confini.

**Output:** Palette, mappa esclusiva delle regioni, slotHint e diagnostica.

**T-I05 — Accettazione:** Quattro slot totali con base condivisa/diversa, cinque protetti, gradiente e foro; salvataggio e riapertura preservano mapping.

**Blocco / limite:** Colori RGB visuali non garantiscono resa cromatica del filamento.


### V01 — Vettorializzazione e topologia condivisa (G4)

**Input:** Label map e SVG sanitizzato, dimensione finale L, errore richiesto.

1. Scala s=L/max(W,H), Y invertito una volta; conservare curve SVG originali, viewBox, transform e fill rule; stroke convertito in outline.
2. Per raster estrarre confini con regola esplicita per diagonali/celle ambigue, creare grafo di archi comuni.
3. Approssimare Bézier o polilinee con corner preservati; semplificare ogni confine comune una volta.
4. Classificare anelli per contenimento, winding e fori; rilevare tangenti, self-intersection, punti ripetuti; mostrare riparazioni prima di applicarle.
5. Misurare Hausdorff campionato bidirezionale, area, numero fori e componenti; segnalare limite della risoluzione.

**Output:** Curve, regioni e grafo di topologia, report precisione.

**T-V01 — Accettazione:** SVG A/O/B, anello, isola nel foro, due colori adiacenti e diagonale; nessun foro perso, nessun gap/overlap oltre soglia dichiarata; target 0,05 mm su profili vettoriali semplici.

**Blocco / limite:** Raster non contiene informazione subpixel certa; non inventare dettagli.


### G01 — Basi e solidi parametrici (G5)

**Input:** Region graph, forma base, L/W/t, offset e fori; quote in mm.

1. Costruire cerchio, rettangolo, ovale, esagono, poligono o sagoma; offset con join/raggio scelto.
2. Applicare scala una volta, mantenere proporzioni se lock attivo; invertire l’offset negativo che annulla forma in errore.
3. Estrudere profilo chiuso tra z0 e z1; creare pareti dai contorni interni/esterni, triangolare senza attraversare fori.
4. Controllare t>0, spessori, isole, volume teorico A×h e bounds; verificare raccordi reali, non shading.
5. Rigenerare solo nodi dipendenti, conservare vecchia revisione se invalidità.

**Output:** Solido, mesh definitiva, quote e diagnostics.

**T-G01 — Accettazione:** Anello R10/r5/h2: volume 150π mm³; profilo con due fori; offset che elimina isola; rettangolo arrotondato con raggio fuori limite rifiutato.

**Blocco / limite:** Fillet 3D generale richiede kernel verificato.


### G02 — Rilievo, incisione, intarsio e modello senza base (G5)

**Input:** B=E(P,0,t), regioni Ri, altezza hi, profondità di, asse e materiale.

1. Rilievo: E(Ri,t,t+hi); base e materiali disgiunti in volume, unione esplicita per export monocolore.
2. Incisione: B meno E(Ri,t−di,t), 0<di<t salvo foro passante; intarsio: stessa sottrazione e inserto di altro materiale.
3. Inserto assemblabile separato: offset/gioco documentato e prova fisica, distinto dall’intarsio stampato insieme.
4. Senza base: estrudi regioni, conserva isole separate e segnala disconnessioni.
5. Fronte/retro: profondità combinate non devono perforare parete salvo comando; confermare quote, intersezioni e modello finale.

**Output:** Parti stampabili con ruoli, pose e materiali.

**T-G02 — Accettazione:** Base 40×20×2=1600 mm³; incisione 10×10×0,5→1550, intarsio totale 1600, rilievo +80→1680; verifica materiale e volume indipendente.

**Blocco / limite:** Contatti al solo punto/spigolo non accettati come solido unico.


### E01 — STL di produzione (G6)

**Input:** Snapshot revisione validata, mesh completa, trasformazioni, scelta parte/assemblaggio.

1. Applica trasformazione una sola volta; specchio inverte winding; esporta solo parti stampabili, non switch o riferimenti.
2. Serializza STL binario little-endian 80 byte header, uint32 N, N×50 byte; verifica finite float32 e lunghezza 84+50N.
3. Rileggi con parser distinto; confronta quote, volume, componenti, topologia e geometria campionata.
4. Scrivi temporaneo e promuovi solo dopo verifica; salvataggio vecchio file non sovrascritto da failure.
5. Per parti separate aggiungi manifest unità mm, pose e hash; STL non conserva materiale standard.

**Output:** File STL o ZIP di parti, QA report e revision/hash.

**T-E01 — Accettazione:** STL troncato, NaN/Inf, tangenti fuse, precisione float32, specchio, export dopo undo; nessun export approvato con difetto critico.

**Blocco / limite:** Un file chiuso può comunque avere self-intersection; validazione obbligatoria K02.


### E02 — 3MF, formati e preflight (G6)

**Input:** Snapshot, materiali, build/assembly pose, profilo stampante.

1. Genera pacchetto OPC con content types, relazioni e model XML; unit millimeter; risorse, ID unici, mesh, components, build e proprietà.
2. Verifica riferimenti, cicli, indici, matrici, materiali e zip entry; rileggi con implementazione distinta e test schema per estensioni usate.
3. Distingui assembly pose da disposizione piatto; controlla bounds, slot, spessori e componenti sospesi; warning non certificano stampa.
4. SVG vettoriale, OBJ/GLB visuali e STEP solo con adapter provato; nessuna conversione mesh→CAD dichiarata esatta.
5. Apri Bambu Studio, mappa filamenti se necessario, verifica slicing; OrcaSlicer secondo test, dopo P0.

**Output:** 3MF con report e anteprima, export secondari esplicitamente supportati.

**T-E02 — Accettazione:** 4 materiali totali, due parti con trasformazione, 3MF con ID invalido/ciclo e zip corrotto; confronto quote e materiali; slicing e foto reali prima del gate.

**Blocco / limite:** 3MF generico non è progetto slicer completo; mappatura AMS da verificare.


### U01 — Viewport 3D e camera (G7)

**Input:** Mesh della revisione valida, scene graph, selezione, camera, modalità.

1. Renderer WebGL/Three.js candidato; separa scene render da kernel, mapping ID entità→mesh.
2. Orbit/pan/zoom, fit, cubo vista, proiezione ortografica/prospettica, illuminazione studio, griglia, assi, isolamento e wireframe.
3. Raycast seleziona ID stabile; highlight e misura in coordinate mondo; clipping solo vista salvo comando taglio esplicito.
4. Vista esplosa interpola pose visuali; simulazione visuale non esporta pose non approvate.
5. Dispose texture e buffer; context loss ricrea scena dall’ultima revisione; LOD mai esportato.

**Output:** Viewport interattivo, stato camera e selezione persistenti tra modalità.

**T-U01 — Accettazione:** Selezionare parte nascosta/visibile, fit modello 1/100 mm, switch proiezione, clipping e explode senza alterare hash produzione; context loss e ripristino.

**Blocco / limite:** Performance e compatibilità WebGL da misurare su Mac/PC.


### U02 — Comandi di modellazione e misurazione (G7)

**Input:** Entity IDs, revisione attesa, trasformazione, pivot, snap, quote in mm.

1. Preview drag visuale e conferma singolo comando; validate parametri, matrice non singolare, bound e dipendenze.
2. Move/rotate/scale, duplicate, delete, group, align, mirror, array, booleane; scale modifica quote funzionali e richiede revalidazione.
3. Misura punto-punto in coordinate mondo, bounds e sezione; distanza minima non confusa con misura superficiale.
4. Undo/redo su stack deterministico; nuovo comando dopo undo elimina ramo redo salvo snapshot versionato.
5. Aggiorna inspector contestuale; libreria visuale con miniature della mesh reale, ricerca, filtro compatibilità.

**Output:** Comando con before/after e invalidazioni, revisione e preview coerenti.

**T-U02 — Accettazione:** Cubo 10 mm traslato 5 mm, scala 2×→20 mm, specchio mantiene volume positivo, undo ripristina hash geometria; delete asset referenziato chiede conferma.

**Blocco / limite:** Non rappresentare misurazioni approximate come quote esatte.


### M01 — Clicker: profilo switch e coupon (G8)

**Input:** Switch fisico misurato, datasheet se disponibile, corpo/clip/stelo/corsa e stampante reale.

1. Registrare misure nominali e almeno 3 letture delle quote critiche; orientare frame sullo stelo.
2. Definire cavità per dimensione misurata +2c per lato; ritenzione e aperture da geometria reale, non dimensione MX presunta.
3. Generare provini con giochi 0,15/0,20/0,25/0,30/0,35 mm per lato da adattare.
4. Stampare, misurare, inserire/estrarre switch, annotare forza qualitativa o misurata, danni e gioco.
5. Approvare profilo soltanto dopo ritorno libero e assemblaggio; registrare versione e materiale.

**Output:** SwitchProfile con quote, frame, corsa, tolleranze ed evidenza.

**T-M01 — Accettazione:** Coupon dimensionali: ingresso e ritenzione senza danni, switch estraibile secondo progetto, stelo libero; nessuna compatibilità universale.

**Blocco / limite:** Misure switch reali non disponibili nel documento; bloccare generazione approvata finché fornite.


### M02 — Clicker: base, pulsante e multi-switch (G8)

**Input:** SwitchProfile approvato, base B, immagine/testo/mesh, posizioni switch e corsa.

1. Costruire cavità con pareti minime, base e ritenzione; collegamento stelo e pulsante come parte separata.
2. Verificare posizione riposo/fondo, percorso della corsa con swept volume conservativo o campioni adattivi; distinguere contatto previsto da collisione.
3. Per STL importato: orienta, taglia con piano, verifica sezioni e pareti residue; se manca volume utile, blocca e suggerisci ingrandimento.
4. Per multi-switch ripeti per istanza, controlla intersezioni tra sedi e pulsanti; pulsanti indipendenti di default.
5. Esporta base/pulsanti separati, escludi switch acquistati; slicing e 1000 pressioni su configurazione campione.

**Output:** Assemblaggio, parti stampabili, lista hardware e report corsa.

**T-M02 — Accettazione:** Prima singolo validato, poi 2/3 switch; prova collisione intenzionale e cavità che perfora fondo; 1000 pressioni senza blocco/rottura come target interno.

**Blocco / limite:** Controllo digitale non sostituisce prova fisica; legacy isolato.


### M03 — Flexi: giunto e standard connettori (G9)

**Input:** Due parti, Connector {frame, axis, type, limits, clearance, validatedProfile}, posa stampa.

1. Scegli un giunto prigioniero print-in-place; genera due coupon con vincoli di appoggio e giochi per lato espliciti.
2. Allinea frame A e B con T_B=T_A×M×inv(F_B), dove M è accoppiamento registrato; verifica orientamento e limiti.
3. Calcola distanza tra superfici mobili e collisioni lungo moto; controlla cattura meccanica e zone di fusione.
4. Stampa serie giochi; stacca senza utensili pericolosi, verifica libertà e resistenza con protocollo concordato.
5. Dopo un giunto valido, passa a 3 segmenti; scala anatomia senza scalare automaticamente il clearance.

**Output:** Libreria giunto versionata e profilo fisico, limiti e posa.

**T-M03 — Accettazione:** Tre segmenti senza fusioni, rotazione entro intervallo previsto, nessuna separazione accidentale durante prova definita; verifica almeno tre campioni.

**Blocco / limite:** Non fissare geometria universale senza dimensioni e materiale; ball-joint e perni sono ticket distinti.


### M04 — Flexi: creature modulari e conversione (G9)

**Input:** Componenti originali con connettori, lunghezza, segmenti, accessori o mesh statica.

1. Seleziona testa/corpo/coda e segmenti; componi per connessioni compatibili, valuta ingombri e simmetrie.
2. Aggiungi occhi, orecchie, ali, zampe, corna, cappelli, colori, testo e accessori solo se posizione e vincolo validi.
3. Regola numero segmenti e dimensione; ricostruisci catena senza cambiare giochi validati; impedisci collisioni.
4. Conversione statica assistita: segmenta, posiziona piani e giunti, taglia e aggiungi connettori; mostra regioni non convertibili.
5. Simula, esplodi, export posa stampa e stampa creature campione prima di approvazione.

**Output:** Creatura parametrica, parti e joints, warning e anteprima.

**T-M04 — Accettazione:** Tre segmenti, animale 5/10 segmenti, accessorio incompatibile rifiutato; conversione mesh sottile fallisce esplicitamente; prove fisiche dei giunti.

**Blocco / limite:** Asset anatomici da modellare originali; nessuna promessa di conversione automatica qualsiasi STL.


### X01 — Keychain: portachiavi, QR e NFC (G10)

**Input:** Profilo/immagine/testo, dimensioni, foro D, parete minima w, optional misure tag NFC.

1. Genera base e decoro fronte/retro; determina foro con centro a distanza ≥ D/2+w da contorno, oppure asola esterna unita con area reale.
2. Controlla spessore residuo e raccordi, rinforza zona se necessario con conferma.
3. QR: codifica contenuto, mantieni quiet zone, dimensione modulo coerente col profilo ugello; prova scansione dopo slicing e stampa.
4. NFC: cavità da dimensioni reali, gioco e coperchio, segnala necessità inserimento; prova lettura dopo assemblaggio.
5. Batch da CSV con nomi univoci e output separati; clicker/giunto solo da profili G8/G9.

**Output:** STL/3MF, template e lista parti.

**T-X01 — Accettazione:** Foro D5 con w2: distanza centro-bordo ≥4,5 mm; foro troppo vicino rifiutato; 10 nomi, QR scansionabile, NFC letto; prova trazione con carico definito prima.

**Blocco / limite:** Carico di progetto e profilo NFC da definire, non certificare resistenza.


### X02 — Magnet: sedi e ritenzione (G10)

**Input:** Magneti misurati (D/H o L/W/H), inserimento a pressione/colla/coperchio, t parete.

1. Genera cavità cilindrica o rettangolare con gioco esplicito; profondità misurata, parete residua, accesso inserimento.
2. Definisci orientamento/polarità e posizione se più magneti; segnala interferenze con parti e viti.
3. Per inserimento durante stampa indica altezza di pausa da verificare nello slicer, non generare G-code automatico.
4. Per coperchio meccanico verifica cattura e montaggio; per colla lascia sede e istruzioni senza supporre tenuta.
5. Stampa coupon, misura, prova ritenzione e assemblaggio.

**Output:** Parti, posizione magneti come reference e profilo testato.

**T-X02 — Accettazione:** Magnete misurato Ø10 con gioco 0,2 mm/lato: sede nominale Ø10,4; parete insufficiente blocca; provare ritenzione secondo carico definito.

**Blocco / limite:** Piccoli magneti pericolosi se ingeriti; non destinare a bambini senza valutazione appropriata.


### X03 — Logo: font, insegne e luce (G10)

**Input:** SVG/testo, font, spessore, montaggio, LED solo da misure reali.

1. Shaping testo e outline dei glifi; gestisci fori, kerning, testo curvo e fallback font esplicito.
2. Genera rilievo/incisione/intarsio o lettere singole; base, distanziali e fori di fissaggio parametrizzati.
3. Se supera piatto, proponi tagli lontano da dettagli e connettori con quote; mantieni allineamento.
4. Per insegna luminosa: volume LED/cavo, diffusore, aperture e coperchio; controlla accesso e distanza dagli elementi.
5. Esporta sezioni e parti con ordine di montaggio, verifica leggibilità e incastri.

**Output:** Modello, layout segmenti, parti e quote.

**T-X03 — Accettazione:** Testo A/O/B conserva fori; insegna 300 mm su piatto 250 richiede segmentazione; montaggio campione e lettura fronte/retro.

**Blocco / limite:** Valutazione termica/elettrica e supporto font autorizzati separati; niente garanzia automatica.


### X04 — Figure: statuette e incastri (G10)

**Input:** Mesh anatomiche originali, pose predefinite, connettori, base, colori.

1. Componi testa, corpo, arti, capelli, accessori e pose compatibili; conserva origine e proporzioni.
2. Per parte intera verifica unione vera; per assemblaggio usa piani taglio e connettori con chiave antitorsione e gioco testato.
3. Valuta spessori, elementi sospesi e base di appoggio; orientamento di stampa distinto da posa esposta.
4. Per svuotamento solo kernel verificato e pareti minime; per generazione da foto mostra approssimazione e zone non osservate.
5. Export parte unica o assemblaggio, preview fedele e prove fisiche.

**Output:** Statuetta, componenti e report stabilità.

**T-X04 — Accettazione:** Due pose, testa sostituibile, base con incastro; prova di montaggio, nessuna parte sospesa inattesa in slicer.

**Blocco / limite:** Libreria originale da creare e validare; non copiare asset del riferimento.


### X05 — Fidget: meccanismi parametrici (G10)

**Input:** Tipo: ingranaggio, spinner, slider, infinity cube, meccanismo a scatto; componenti misurati.

1. Iniziare con un solo meccanismo. Per ingranaggi evolventi: modulo m>0, z intero, d=mz, distanza assi m(z1+z2)/2; verificare sottotaglio e gioco, non usare solo cerchi dentati.
2. Spinner: sede cuscinetto da misure, simmetria e massa; slider: guide, corsa e arresti, magneti opzionali.
3. Infinity cube: catena di cerniere, orientamenti e sweep; verificare movimento senza interferenze e prigionia.
4. Simula intervallo con limiti dichiarati, controlla pareti; genera pezzi e provini tolleranze.
5. Stampa e collauda ogni meccanismo indipendentemente; combina solo profili approvati.

**Output:** Meccanismo, distinta componenti, report moto e stampa.

**T-X05 — Accettazione:** Coppia ingranaggi m1 z20/30: distanza 25 mm; verifica rotazione senza incastro; slider finecorsa e cubo pieghevole testati fisicamente.

**Blocco / limite:** Profilo dente, pressione, backlash e durata richiedono spike/test dedicati.


### X06 — Art: bassorilievi, litofanie e pannelli (G10)

**Input:** Foto, mappa normalizzata f, hmin/hmax, forma piatta/curva, materiale.

1. Elabora foto con stack Image; genera h=hmin+(hmax−hmin)f, inverti per litofania se richiesto.
2. Calibra relazione luce/spessore con coupon del filamento; per litofania curva trasforma coordinate con raggio e angolo, verifica spessore normale.
3. Triangola adattivamente superficie, chiudi lati e fondo, segnala zone mancanti; non inventare retro fotografico.
4. Per quadri multilayer, quantizza per altezze e profilo materiale, indica cambi da configurare nello slicer.
5. Aggiungi cornice/supporti, suddividi pannelli e connettori; confronta immagine e stampa.

**Output:** Mesh solida, mappa altezza, cornice e report ottico.

**T-X06 — Accettazione:** Mappa costante h2 su 20×20→800 mm³; rampa min/max corretti; coupon trasmissione e pannello stampato; nessun foro non voluto.

**Blocco / limite:** Curva luce/filamento reale necessaria; colori non garantiti da RGB.


### X07 — Utility: organizer e sistemi modulari (G10)

**Input:** L/W/H, spessore t, numero scomparti, profilo sistema modulare, carico previsto.

1. Costruisci contenitore esterno meno cavità interna; pareti/fondo t espliciti, raccordi compatibili.
2. Dividi volume con setti parametrici, fori/passacavi e supporti, verifica che le cavità non invadano pareti.
3. Per Gridfinity o altro sistema usa profilo dimensionale verificato e versionato, non compatibilità nominale.
4. Coperchio e incastri su coupon, fori di fissaggio e supporti secondo misure; generazione multipla per misure diverse.
5. Verifica ingombri, orientamento e assemblaggio; prova carico definito dall’utilizzatore se necessario.

**Output:** Parti, quote interne/esterne, distinta e provini.

**T-X07 — Accettazione:** Box 60×40×30 t2 con fondo2 e aperto: interno 56×36×28; 2 divisori, coperchio e passacavo; prova di montaggio.

**Blocco / limite:** Nessuna garanzia di carico senza prova fisica e uso specifico.


### X08 — Engineering: scocche e componenti tecnici (G10)

**Input:** PCB e componenti misurati, ingombri, fori, connettori, pareti, viti, inserti.

1. Definisci coordinate PCB e keep-out, scocca, cavità e colonnine; viti/inserti da scheda o misura, coupon prima.
2. Genera aperture per porte, bottoni, display e cavi usando quote del componente; controlla accessibilità in assemblaggio.
3. Coperchio a vite/clip, cerniere, griglie, ventole e passacavi; controlla collisioni e pareti residue.
4. Seziona per ispezione, esplodi in ordine montaggio, conserva componenti elettronici come reference non stampabili.
5. STEP solo con kernel BRep idoneo e prova round-trip; altrimenti STL/3MF, documenta limiti.

**Output:** Scocca e coperchio, parti, forature, distinta e report.

**T-X08 — Accettazione:** PCB test 50×30 con fori noti: centri entro 0,05 mm digitale; inserto e porte montati sul campione; apertura interferente segnalata.

**Blocco / limite:** Non certificare sicurezza elettrica, termica o batterie automaticamente.


### X09 — Library, Print e Render (G10)

**Input:** Asset originali, geometria/revisione, profilo stampante, pose e materiali.

1. Catalogare asset con UUID, versioni, autore/provenienza, quote, connettori, compatibilità e validazione; miniature dal modello effettivo.
2. Search/filter per famiglia e profilo; importare su copia, conservare la versione usata dal progetto.
3. Print: piatto, orientamento, bounds, slot, parti; suggerimenti supporti e orientamento come euristiche; non sostituire slicer.
4. Render: camera, luci, sfondo, materiale visuale, ombre, PNG trasparente, JPG, turntable e vista esplosa; snapshot stessa revisione.
5. Verificare coerenza modello/render/export; distinguere accessori di scena da parti fisiche.

**Output:** Libreria offline, profilo stampa, immagini e manifest revisione.

**T-X09 — Accettazione:** Cambio asset non modifica progetti vecchi; render di modello a 4 parti mostra stessi ID/pose; pezzo fuori piatto segnalato; backup libreria ripristinabile.

**Blocco / limite:** Render estetico non dimostra resistenza o fedeltà cromatica.


### X10 — Ricostruzione 3D multi-foto (G10)

**Input:** Set foto dello stesso oggetto statico, camera/EXIF, misura nota e misure indipendenti.

1. Controlla nitidezza, copertura, sovrapposizione e duplicati; guida acquisizione con luce diffusa e viste multiple.
2. Spike locale COLMAP o equivalente: feature/matching, pose SfM, MVS, fusione, meshing; checkpoint e cancel, no upload automatico.
3. Scala s=Lreale/Lmesh; allinea assi, confronta quote indipendenti, riporta zone senza osservazione e accuratezza misurata.
4. Riparazione su copia: decimazione controllata, fori chiusi solo con consenso, texture/regioni materiali separate.
5. Produci reference OBJ/GLB e STL/3MF solo se mesh valida e modello adatto; fallimento esplicito su foto insufficienti.

**Output:** Mesh, pose, texture, metrica e diagnostica.

**T-X10 — Accettazione:** Oggetto misurato con 3 quote, 1 per scala e 2 per verifica; set insufficiente o riflettente con esito non garantito; verificare errori e copertura prima di export.

**Blocco / limite:** Pipeline candidata, hardware e qualità non ancora provati; una foto non ricostruisce fedelmente il retro.


### X11 — IA opzionale, offline e comandi validati (G10)

**Input:** Prompt, progetto, asset consentiti, libreria e schema comandi.

1. Interpretare testo in proposta di comandi tipizzati, mai scrittura diretta di geometria o file.
2. Mostrare anteprima, parametri e conferma; eseguire gli stessi validator e controlli di compatibilità dei comandi manuali.
3. Segmentazione e generazione immagini opzionali, distinguere asset sintetico da foto; locale per default e consenso per invio esterno.
4. Bloccare comandi non supportati, parametri fuori range e riferimenti inesistenti; annulla senza mutare originale.
5. Fallback manuale sempre disponibile, log delle scelte e del modello usato.

**Output:** Proposta di progetto modificabile, senza dichiarazioni di stampabilità automatica.

**T-X11 — Accettazione:** Prompt drago 150 mm 10 segmenti: comando validato o richiesta correzione; tentativo creare giunto non validato blocca; undo ripristina revisione.

**Blocco / limite:** Non richiesto per MVP; nessun servizio a pagamento obbligatorio.


### Q01 — Benchmark, collaudo e rilascio personale (G6/G7/G10)

**Input:** Fixture standard, hardware Mac/PC registrato, slicer e profilo reale, revision/hash.

1. Benchmark: scena 100k triangoli, orbita 30 s dopo warm-up, 20 job standard per generazione/export; misurare frame time e p95 input.
2. Stress: 20 foto, 50 aperture, modifiche rapide, cancel/stale, perdita contesto, quota piena; registrare RAM di picco e trend.
3. Target 60 FPS desktop, feedback p95 ≤100 ms, generazione 4 colori dopo vettori ≤3 s p95, export standard ≤5 s p95; investigare long task >50 ms e regressioni >20%.
4. Slicer: controlla quote/parti/materiali e layer, salva screenshot; stampa almeno forma semplice, foro, curva, multicolore e campioni meccanici pertinenti.
5. Verifica installazione pulita, backup/restore, migrazione; gate passa soltanto con evidenze e approvazione utente; distribuzione locale unica.

**Output:** Report prestazioni, test digitali/fisici e decisione di gate; archivio cumulativo.

**T-Q01 — Accettazione:** Nessun difetto critico o perdita dati; 3 ripetizioni per quote meccaniche; foto, calibro, materiale e profilo annotati; ogni target misurato o gate BLOCKED.

**Blocco / limite:** Nessun benchmark reale Mac/PC, Bambu Studio o stampa fisica in questa consegna.


## Scheda evidenza fisica e matrice di rilascio
Per ciascun test: ID, commit, hash file, data, OS/browser/kernel, fixture, parametri, unità, atteso, misurato, deviazione, stato PASS/FAIL/BLOCKED, file log, screenshot/foto, decisione, responsabile. Per stampa: stampante effettiva, slicer/versione, profilo, materiale, ugello, layer, orientamento, filamenti/slot, tempo, supporti, calibro e risoluzione; almeno tre misure per quote meccaniche, foto e difetti. Criteri di resistenza e carico devono essere concordati prima della prova specifica; non scegliere soglia dopo aver visto il risultato. PASS digitale ≠ PASS fisico. Per sicurezza elettrica/termica e piccoli magneti, dichiarare limiti. Non generare G-code automaticamente.

## Distribuzione e aggiornamenti
Python prototipo: seguire INIZIA_QUI. Per app definitiva dopo G7/G10 valutare desktop wrapper vs web locale tramite ADR; installer e versioni fissate, percorso dati separato dai binari, avvio/offline, migrazioni e backup prima di upgrade, rollback su copia, aggiornamento manuale locale. Collaudo su Mac e PC: installazione da zero, apri/salva, export, riavvio, aggiornamento, ripristino e disinstallazione senza perdere progetti. Nessun cloud obbligatorio. Non distribuire prerequisiti non verificati come già inclusi.

## File operativi
BACKLOG.csv collega i ticket originali alle schede; TASK_ELEMENTARI.csv elenca i passi ordinati; MATRICE_TEST.csv contiene test nuovi da eseguire; CATALOGO_COMANDI.csv indica precondizioni, comportamento ed errori; project.schema.json e project.example.json sono contratti proposti, non codice già integrato. I risultati effettivi restano nei log di verifica. Il file PDF master contiene questa revisione e conserva le 160 pagine precedenti come archivio cumulativo. Le pagine storiche non costituiscono requisiti prevalenti quando discordanti.

## Estensione V11 — Idee incluse nel piano su richiesta dell’utente

Queste 15 funzionalità sono requisiti pianificati, non implementazioni. Le schede N01–N15 prevalgono solo sulle estensioni qui definite. I prerequisiti espliciti si aggiungono all’ordine dei gate; nessun gate approvato.

### N01 — Mesh Doctor (G7)

**Ticket:** G7-06 · **Test:** T-N01 · **Origine:** IDEA-001 · **Priorità proposta:** ALTA

**Prerequisiti:** G0-04/G7-04.

**Input:** Mesh e revisione immutabile, report topologico, soglia di saldatura in mm.

1. Classificare bordi aperti, facce duplicate, triangoli degeneri, orientamento, intersezioni e contatti; restituire ID facce e coordinate.
2. Disegnare overlay selezionabile e zoom sulla regione; distinguere errore, avviso e controllo non disponibile.
3. Proporre riparazioni individuali su copia: deduplica, orientamento o chiusura solo di bordi confermati; preservare fori progettati.
4. Calcolare delta di volume, bounds, componenti e superficie; richiedere conferma per ogni modifica irreversibile.
5. Rivalidare il risultato e salvare una nuova revisione annullabile; bloccare export approvato se permane un errore.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Fixture: cubo aperto, faccia duplicata, foro intenzionale, guscio invertito, solidi interpenetranti; localizzare tutti i difetti attesi o segnalare controllo bloccato. Riparazione nominale: zero bordi aperti e nessun foro intenzionale chiuso; undo ripristina hash.

**Limiti:** Non promettere riparazione universale o resistenza fisica; una riparazione deve essere verificata indipendentemente.

**Stato:** PIANIFICATA / NOT_RUN.

### N02 — Tolerance Lab (G6)

**Ticket:** G6-08 · **Test:** T-N02 · **Origine:** IDEA-002 · **Priorità proposta:** ALTA

**Prerequisiti:** G6-04/G6-05.

**Input:** Profilo stampante, materiale, diametri nominali, tipo di accoppiamento e intervallo giochi.

1. Generare coupon numerati di fori, perni, slot, snap e giochi a intervalli configurabili in mm; evitare sovrapposizioni e pareti insufficienti.
2. Esportare STL/3MF per ogni serie, riportare quote nominali e revisione; allineare i provini sul piatto.
3. Registrare stampante, ugello, layer, materiale, orientamento, slicer, temperatura e numero di campioni.
4. Inserire misure con calibro e prove di inserimento; calcolare scostamento nominale/reale e dispersione su almeno 3 campioni per variante selezionata.
5. Salvare profili per tipo di accoppiamento con provenienza e incertezza; applicare solo dietro scelta esplicita; rendere disponibili a Clicker e Flexi.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Serie 0,15/0,25/0,35 mm (solo fixture digitale): differenze nominali corrette entro 0,05 mm; campioni reali documentati, profilo riaperto senza perdita; nessun valore fisico approvato senza misurazioni.

**Limiti:** I valori di esempio non sono tolleranze consigliate universali. Ripetere calibrazione se cambiano materiale o condizioni rilevanti.

**Stato:** PIANIFICATA / NOT_RUN.

### N03 — Printability Heatmap (G7)

**Ticket:** G7-07 · **Test:** T-N03 · **Origine:** IDEA-003 · **Priorità proposta:** ALTA

**Prerequisiti:** G6-04/G7-04.

**Input:** Solido, direzione stampa, profilo ugello e limiti di spessore/sbalzo.

1. Selezionare metodo geometrico per stima spessore; registrare risoluzione, errore stimato e regioni non valutabili.
2. Stimare spessore e inclinazione rispetto al piano; separare pareti sottili da sbalzi e possibili isole sospese.
3. Visualizzare overlay con scala in mm/gradi, legenda, tooltip e possibilità di isolare regioni.
4. Confrontare soglie del profilo e permettere suggerimenti di modifica, mai correzione automatica silenziosa.
5. Aggiornare il report per revisione e orientamento; non riusare risultati obsoleti.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Fixture con pareti 0,4/0,8/1,6 mm e facce a 30/45/60 gradi: stime di riferimento entro 0,10 mm per zone planari e 2 gradi; segnalare zone non affidabili; orientamento cambiato invalida overlay.

**Limiti:** Non è uno slicer, né un’analisi FEM o una garanzia di robustezza.

**Stato:** PIANIFICATA / NOT_RUN.

### N04 — Smart Assembly (G9)

**Ticket:** G9-06 · **Test:** T-N04 · **Origine:** IDEA-004 · **Priorità proposta:** MEDIA

**Prerequisiti:** G7-02/G9-01.

**Input:** Componenti con connettori tipizzati, trasformazioni, profili di gioco e vincoli.

1. Definire schema connettore: ID, tipo, posa locale, asse, ingombro, compatibilità e gradi di libertà.
2. Mostrare punti agganciabili e candidati compatibili; calcolare posa target da frame locale e frame destinazione.
3. Applicare snap in anteprima; controllare limiti, interferenze e collegamenti ciclici non supportati.
4. Confermare come comando atomico annullabile; aggiornare dipendenze e preservare i solidi sorgente.
5. Verificare pose esportate e, per giunti funzionali, stampare e assemblare campioni calibrati.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Connettori ruotati di 90 gradi: posizione entro 0,05 mm e orientamento entro 0,1 gradi; connettore incompatibile rifiutato; export mantiene pose; prove fisiche separate.

**Limiti:** Non simulare dinamica o resistenza non implementate; distinguere contatto intenzionale e collisione.

**Stato:** PIANIFICATA / NOT_RUN.

### N05 — Parametric Timeline (G7)

**Ticket:** G7-08 · **Test:** T-N05 · **Origine:** IDEA-005 · **Priorità proposta:** ALTA

**Prerequisiti:** G5-03/G1-02/G7-02.

**Input:** Grafo operazioni tipizzate, parametri, risorse e revisioni del progetto.

1. Definire nodi con input/output, parametri, versione algoritmo, hash e dipendenze esplicite.
2. Validare aciclicità e unità; ordinare topologicamente il grafo e costruire chiavi cache deterministiche.
3. Esporre timeline modificabile; aggiornare solo nodi dipendenti e annullare job obsoleti.
4. Gestire errore a metà rigenerazione con rollback all’ultima revisione valida e diagnostica sul nodo.
5. Persistenza e migrazioni: riaprire il grafo, confrontare rigenerazione incrementale e completa.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Cambiare altezza 3→5 mm in una catena estrusione/taglio: bounds e volume equivalenti alla rigenerazione completa entro soglia kernel; rifiutare ciclo, risorsa mancante e job stale; undo ripristina revisione.

**Limiti:** Non promettere modifica parametrica di mesh importate prive di storia; usare nodo importazione.

**Stato:** PIANIFICATA / NOT_RUN.

### N06 — Model Compare (G7)

**Ticket:** G7-09 · **Test:** T-N06 · **Origine:** IDEA-006 · **Priorità proposta:** MEDIA

**Prerequisiti:** G1-03/G7-04.

**Input:** Due revisioni con unità e pose note; modalità confronto scelta esplicitamente.

1. Leggere due snapshot immutabili, elencare parti aggiunte/rimosse e materiali cambiati.
2. Confrontare bounding box, volume e trasformazioni in coordinate comuni; allineamento manuale o dichiarato.
3. Campionare distanza bidirezionale tra superfici con metodo e densità registrati; non alterare geometrie.
4. Mostrare overlay, delta numerici e regioni interessate; consentire confronto visivo affiancato.
5. Salvare report con revisioni, unità, soglie e metodo; invalidare se cambia uno snapshot.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Due cubi da 10 mm e uno traslato di 1 mm: delta bounds noto e volume invariato; auto-confronto nullo entro 0,05 mm; rilevare cambio colore e parte rimossa; nessuna modifica sorgenti.

**Limiti:** Distanza campionata non è una certificazione della distanza massima assoluta.

**Stato:** PIANIFICATA / NOT_RUN.

### N07 — Material Studio (G10)

**Ticket:** G10-13 · **Test:** T-N07 · **Origine:** IDEA-007 · **Priorità proposta:** MEDIA

**Prerequisiti:** G3-04/G6-04/G10-09.

**Input:** Bobine locali, profili materiale/stampante e colori nominali o misurati.

1. Creare schema bobina, materiale, diametro, colore nominale o misurato, lotto opzionale e profili associati.
2. Gestire aggiunta/modifica/archiviazione e storico calibrazioni; permettere colori manuali senza inventare misure.
3. Associare materiali a parti e regioni, mostrare palette compatibile con configurazione filamenti.
4. Mappare materiale/colore nel profilo 3MF supportato e produrre report di associazione per lo slicer.
5. Verificare salvataggio, riapertura e aggiornamenti senza alterare progetti storici.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Tre bobine con due colori uguali ma materiali diversi: ID distinti, mapping 3MF e riapertura coerenti; bobina archiviata non perde riferimento; colore nominale marcato come tale.

**Limiti:** Il render non predice fedelmente il colore stampato; non è un sistema di gestione commerciale.

**Stato:** PIANIFICATA / NOT_RUN.

### N08 — Smart Split (G10)

**Ticket:** G10-14 · **Test:** T-N08 · **Origine:** IDEA-008 · **Priorità proposta:** MEDIA

**Prerequisiti:** G0-03/G6-04/G10-08.

**Input:** Modello valido, volume utile stampante, piano di taglio, parametri connettori.

1. Analizzare ingombro del modello e proporre piani candidati orientati evitando zone funzionali marcate.
2. Consentire spostamento/rotazione del piano e mostrare sezioni; dividere con booleane robuste.
3. Generare connettori maschio/femmina calibrabili, giochi, riferimenti di orientamento e numerazione.
4. Verificare solidi, pareti, collisioni e ingombri di ciascuna parte con orientamento dichiarato.
5. Esportare parti separate e guida assemblaggio; confrontare volumi prima/dopo al netto di materiale aggiunto/rimosso; stampa e assemblaggio.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Barra 300×20×10 mm su piatto utile 200×200 mm: ogni pezzo entro ingombro; bilancio volume entro 0,1% o soglia kernel documentata; rifiutare taglio che danneggia zona protetta; prova fisica.

**Limiti:** Non garantire resistenza del giunto; connettori e condizioni di carico devono essere testati.

**Stato:** PIANIFICATA / NOT_RUN.

### N09 — Reference Workspace (G7)

**Ticket:** G7-10 · **Test:** T-N09 · **Origine:** IDEA-009 · **Priorità proposta:** ALTA

**Prerequisiti:** G2-03/G3-03/G7-01.

**Input:** Più immagini immutabili, scala e posa dei piani di riferimento.

1. Importare e conservare gli originali tramite asset ID/hash; creare proxy solo per rendering.
2. Disporre immagini affiancate o su piani frontale/laterale/superiore orientabili.
3. Calibrare con due punti e distanza in mm; rifiutare distanza nulla e indicare prospettiva non calibrata.
4. Gestire visibilità, opacità, blocco e snapping esplicito; mantenere i riferimenti separati da solidi.
5. Persistenza e ripristino delle pose; escludere tutti i piani reference dall’export geometrico.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Tre immagini e segmento noto 50 mm: scala verificata entro 0,05 mm nel piano calibrato; hash originali identici dopo riapertura; nessuna faccia reference in STL/3MF.

**Limiti:** Non è fotogrammetria; non ricostruisce profondità o scala da foto non calibrate.

**Stato:** PIANIFICATA / NOT_RUN.

### N10 — Variant Generator (G10)

**Ticket:** G10-15 · **Test:** T-N10 · **Origine:** IDEA-010 · **Priorità proposta:** MEDIA

**Prerequisiti:** G5-03/G10-01.

**Input:** Progetto parametrico, range o CSV, regole di naming, limite risorse.

1. Validare colonne/parametri, unità, range e combinazioni prima di creare la coda; mostrare numero varianti.
2. Creare snapshot indipendenti con ID univoci e nomi sicuri; prevedere duplicati e limiti.
3. Eseguire generazione in coda annullabile con risultati per variante, senza mutare il master.
4. Validare ogni geometria; isolare fallimenti e consentire retry; export solo revisioni valide.
5. Salvare ricetta, parametri, hash, versione kernel e report di completamento.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** CSV con 3 altezze valide 2/3/4 mm e una negativa: tre varianti corrette, una respinta, zero sovrascritture; annullamento senza file parziali pubblicati; ripetizione coerente.

**Limiti:** Non generare combinazioni illimitate; impostare cap e budget RAM prima di accodare.

**Stato:** PIANIFICATA / NOT_RUN.

### N11 — Component Builder (G10)

**Ticket:** G10-16 · **Test:** T-N11 · **Origine:** IDEA-011 · **Priorità proposta:** MEDIA

**Prerequisiti:** G9-03/G10-09.

**Input:** Solido originale, parametri, connettori e metadati di provenienza.

1. Selezionare componenti stampabili e definire origine/assi locali; validare mesh e proprietà.
2. Definire connettori, range parametri e regole compatibilità; verificare ID univoci.
3. Generare miniatura dal modello reale e scheda misure, materiali e stato collaudo.
4. Salvare versione immutabile nella libreria locale; nuova modifica crea revisione distinta.
5. Inserire il componente in due progetti e testare aggiornamento esplicito o mantenimento versione precedente.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Componente con due connettori: riuso in due progetti, geometria e posa corrette; v1 immutata dopo v2; riferimento incompatibile rifiutato; miniatura corrisponde a geometria.

**Limiti:** Nessuna pubblicazione online o marketplace; non dichiarare compatibilità meccanica senza prove.

**Stato:** PIANIFICATA / NOT_RUN.

### N12 — Project Doctor (G1)

**Ticket:** G1-05 · **Test:** T-N12 · **Origine:** IDEA-012 · **Priorità proposta:** ALTA

**Prerequisiti:** G1-02/G1-03.

**Input:** Archivio progetto, schema versione, hash asset, journal e backup locali.

1. Leggere archivio in sola lettura con limiti ZIP; validare schema, hash, versioni e riferimenti.
2. Individuare asset mancanti/corrotti, path traversal, riferimenti ciclici e manifest incompatibili.
3. Mostrare diagnosi con gravità e opzioni di recupero; non riscrivere il file originale.
4. Ripristinare su copia da backup verificato o risorsa selezionata; invalidare cache derivata non affidabile.
5. Riaprire copia, verificare hash e journal, esportare report e consentire confronto prima di sostituire.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Fixture: asset mancante, byte alterato, path traversal e versione ignota; tutti rilevati/rifiutati; originale SHA-256 invariato; backup valido riaperto integralmente.

**Limiti:** Non scaricare asset sostitutivi da Internet senza consenso; perdita irreversibile va dichiarata.

**Stato:** PIANIFICATA / NOT_RUN.

### N13 — Export Inspector (G6)

**Ticket:** G6-07 · **Test:** T-N13 · **Origine:** IDEA-013 · **Priorità proposta:** ALTA

**Prerequisiti:** G6-01/G6-02/G6-03.

**Input:** Byte STL/3MF effettivi, revisione fonte, tolleranze digitali e profilo formato.

1. Rileggere STL binario/ASCII e 3MF con reader separato compatibile, limiti di decompressione e validazione riferimenti.
2. Normalizzare unità e trasformazioni, confrontare parti, bounds, volume, orientamento e difetti topologici.
3. Per 3MF confrontare materiali/colore e trasformazioni; per STL segnalare assenza standard dei materiali.
4. Visualizzare il modello riletto, report e confronto con snapshot; bloccare export approvato con errori critici.
5. Aprire campioni in Bambu Studio/OrcaSlicer quando disponibili; registrare risultati separati e conservare hash export.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Cubo 10 mm: bounds ±0,05 mm e volume entro 0,1%; STL troncato e 3MF con riferimento errato rifiutati; file di revisione diversa rilevato; lettura slicer e stampa registrate separatamente.

**Limiti:** Validazione interna del formato non dimostra interoperabilità con ogni slicer; niente claim AMS senza prova.

**Stato:** PIANIFICATA / NOT_RUN.

### N14 — Command Palette (G7)

**Ticket:** G7-11 · **Test:** T-N14 · **Origine:** IDEA-014 · **Priorità proposta:** MEDIA

**Prerequisiti:** G1-01/G7-02.

**Input:** Catalogo comandi registrati, contesto selezione, shortcut e stato del progetto.

1. Generare indice dai comandi implementati, con nome, alias, categoria, prerequisiti e scorciatoie.
2. Mostrare palette Ctrl/Cmd+K con ricerca, selezione tastiera, focus e chiusura Escape.
3. Filtrare per modalità, oggetto selezionato e disponibilità; spiegare disabilitazione.
4. Eseguire lo stesso comando tipizzato della UI senza duplicare logica; conferma per operazioni distruttive.
5. Misurare latenza e testare tastiera, focus, undo/redo e conflitti di shortcut.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Su catalogo fixture da 100 comandi ricerca p95 ≤100 ms sul dispositivo dichiarato; comando disabilitato non eseguibile; focus torna al viewport; comando sconosciuto assente.

**Limiti:** Non mostrare funzioni non implementate come azioni operative.

**Stato:** PIANIFICATA / NOT_RUN.

### N15 — AI Design Assistant (G10)

**Ticket:** G10-17 · **Test:** T-N15 · **Origine:** IDEA-015 · **Priorità proposta:** BASSA

**Prerequisiti:** G10-11.

**Input:** Richiesta utente, schema comandi consentiti, progetto e catalogo componenti.

1. Definire provider locale/opzionale, budget risorse e consenso esplicito per qualsiasi trasferimento esterno.
2. Interpretare richiesta in proposta strutturata di parametri e comandi ammessi; nessuna esecuzione di codice arbitrario.
3. Validare schema, compatibilità, revisioni, unità e dipendenze; mostrare alternative e limiti.
4. Generare anteprima su copia con il motore deterministico; far confermare le modifiche e permettere undo.
5. Validare e registrare proposta, comandi, modello finale e report; gestire timeout, rifiuti e provider assente.

**Output:** nuova revisione o report verificabile secondo i passaggi, senza alterare gli originali.

**Accettazione:** Tre richieste fixture: cambio colore, scala e componente non compatibile; prime due anteprimabili e annullabili, ultima respinta; nessun upload automatico; stessi controlli geometrici del flusso manuale.

**Limiti:** Non promettere generazione di qualunque modello o geometria meccanica valida dall’IA. Nessun servizio obbligatorio.

**Stato:** PIANIFICATA / NOT_RUN.


## V12 — Estensioni operative approvate

### P01 — Sketch Studio (G7)

**Ticket:** G7-12 · **Test:** T-P01 · **Origine:** IDEA-016 · **Priorità:** ALTA

**Prerequisiti:** G7-02/G7-08.

**Input:** Piano locale, punti, quote mm, vincoli e profili.

1. Creare entità linea/arco/Bezier con ID e piano di lavoro.
2. Risolvere vincoli coincidenza, parallelismo, perpendicolarità, tangenza e quote con residui espliciti.
3. Evidenziare gradi di libertà e vincoli incompatibili senza spostamenti silenziosi.
4. Convertire solo profili chiusi non autointersecanti in facce ed estrusioni.
5. Salvare vincoli, undo e rigenerare tutte le dipendenze..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Rettangolo quotato 40×20 estruso 5 mm: volume 4000 mm³ entro 0,1%, quote ±0,05 mm; vincoli contraddittori e profilo aperto rifiutati.

**Limiti:** Non promettere solver CAD generale prima dello spike; spline e vincoli avanzati incrementali.

**Stato:** PIANIFICATA / NOT_RUN.

### P02 — Sculpt Studio (G7)

**Ticket:** G7-13 · **Test:** T-P02 · **Origine:** IDEA-017 · **Priorità:** MEDIA

**Prerequisiti:** G7-01/G7-06.

**Input:** Mesh, pennello, raggio mm, intensità, simmetria.

1. Definire picking, topologia locale, spazio mondo e maschera.
2. Implementare pennelli inflate, smooth e grab con limite di spostamento.
3. Applicare remesh locale opzionale su copia preservando bordo e colori.
4. Controllare volume, normali e autointersezioni dopo stroke, con undo.
5. Separare anteprima GPU dal commit geometrico e misurare p95..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Su sfera fixture stroke deterministico, simmetria entro 0,05 mm e undo identico all'hash iniziale; mesh non valida non approvabile.

**Limiti:** Scultura libera non è CAD parametrico; remesh può perdere dettagli e richiede conferma.

**Stato:** PIANIFICATA / NOT_RUN.

### P03 — Surface Studio (G7)

**Ticket:** G7-14 · **Test:** T-P03 · **Origine:** IDEA-018 · **Priorità:** MEDIA

**Prerequisiti:** G0-05/G7-08/G7-12.

**Input:** Curve guida, sezioni, continuità, tolleranza tessellazione.

1. Selezionare backend B-rep o mesh e documentare capacità.
2. Implementare sweep, loft e rivoluzione con corrispondenza delle sezioni.
3. Controllare orientamento delle curve, cuspidi, twist e giunzioni.
4. Chiudere o ispessire superficie prima di esportare come solido.
5. Misurare deviazione tra superficie e mesh esportata..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Loft tra due cerchi di raggio 10 e 20 distanti 30 mm: volume tronco di cono entro 0,5%; profili incompatibili segnalati.

**Limiti:** NURBS e STEP solo se backend li rappresenta davvero; superficie aperta non è un solido.

**Stato:** PIANIFICATA / NOT_RUN.

### P04 — Model Modifier (G7)

**Ticket:** G7-15 · **Test:** T-P04 · **Origine:** IDEA-019 · **Priorità:** MEDIA

**Prerequisiti:** G7-02/G7-08.

**Input:** Mesh o solido, asse, origine, intervallo, funzione di deformazione.

1. Definire bend, twist e taper in coordinate locali con unità esplicite.
2. Applicare trasformazioni ai vertici o superfici sulla revisione di anteprima.
3. Proteggere punti di collegamento oppure rigenerarli con conferma.
4. Validare orientamento, volume e collisioni, controllare Jacobiano/deformazioni degeneri.
5. Commit non distruttivo, undo, ripetibilità e confronto versione..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Twist 0 restituisce geometria equivalente; twist 90° su barra fixture mantiene le sezioni previste e niente autointersezioni; annullamento ripristina la revisione.

**Limiti:** Nessuna deformazione meccanica fisica implicita; vietare pieghe singolari.

**Stato:** PIANIFICATA / NOT_RUN.

### P05 — Smart Hollow (G7)

**Ticket:** G7-16 · **Test:** T-P05 · **Origine:** IDEA-020 · **Priorità:** ALTA

**Prerequisiti:** G0-03/G7-06.

**Input:** Solido, spessore mm, zone protette e aperture.

1. Determinare metodo offset interno supportato dal kernel.
2. Sottrarre il volume interno preservando zone protette e pareti.
3. Aggiungere aperture di drenaggio/accesso solo se richieste.
4. Misurare spessore e cavità e segnalare zone irrisolvibili.
5. Rileggere export e verificare orientamento dei gusci interni..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Cubo 30 mm con cavità 26 mm: volume 9424 mm³ entro 0,1%; spessore 2 mm ±0,05; offset impossibile rifiutato.

**Limiti:** Spessore minimo non equivale a resistenza; cavità chiuse richiedono valutazione del processo di stampa.

**Stato:** PIANIFICATA / NOT_RUN.

### P06 — Pattern Studio (G7)

**Ticket:** G7-17 · **Test:** T-P06 · **Origine:** IDEA-021 · **Priorità:** MEDIA

**Prerequisiti:** G7-02/G7-08.

**Input:** Entità sorgente, conteggi, passo, asse o curva.

1. Definire pattern lineare, circolare, lungo percorso e orientamento tangente.
2. Generare trasformazioni deterministiche con ID persistenti.
3. Supportare istanze collegate e copie indipendenti.
4. Controllare sovrapposizioni, limiti di memoria e invalidità del percorso.
5. Commit parametrico e generazione delle geometrie reali per l'export..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Quattro fori equidistanti su cerchio R20 con distanza angolare 90° e centri ±0,05 mm; conteggio zero e percorso degenere rifiutati.

**Limiti:** Pattern non è fusione automatica; booleana esplicita se necessaria.

**Stato:** PIANIFICATA / NOT_RUN.

### P07 — Texture Studio (G7)

**Ticket:** G7-18 · **Test:** T-P07 · **Origine:** IDEA-022 · **Priorità:** MEDIA

**Prerequisiti:** G5-03/G7-06.

**Input:** Superficie selezionata, mappa altezza, passo, profondità e zone escluse.

1. Separare texture visiva da rilievo geometrico.
2. Mappare coordinate UV o proiezione locale e controllare distorsioni.
3. Generare dettagli reali con budget di triangoli e spessore minimo.
4. Rifinire transizioni ai bordi e proteggere sedi funzionali.
5. Validare solidi e misurare altezza/periodo sulla mesh riletta..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Su piastra 40×40 rilievo periodico 1 mm ±0,05 e passo 4 mm ±0,05; zone protette immutate; export include rilievi.

**Limiti:** Niente texture finta nello STL; dettaglio sotto risoluzione stampa segnalato.

**Stato:** PIANIFICATA / NOT_RUN.

### P08 — Reverse Engineering (G10)

**Ticket:** G10-18 · **Test:** T-P08 · **Origine:** IDEA-023 · **Priorità:** MEDIA

**Prerequisiti:** G7-02/G10-08/G10-20/G10-22.

**Input:** Foto, scansioni, misure reali, punti e piani di riferimento.

1. Definire riferimenti, unità, scale e incertezza delle misure.
2. Allineare asset e identificare primitive e sezioni.
3. Ricostruire feature quotate e collegarle alle misure confermate.
4. Mostrare residuo e zone mancanti, chiedere misure non osservabili.
5. Confrontare modello, originale e provino fisico..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Supporto fixture con 5 quote note e 2 non osservabili: quote note ±0,05 mm digitali, mancanti marcate non confermate; nessuna quota inventata.

**Limiti:** Foto singola senza riferimento non determina scala né retro; nessuna copia meccanica certificata.

**Stato:** PIANIFICATA / NOT_RUN.

### P09 — Parametric Templates (G7)

**Ticket:** G7-19 · **Test:** T-P09 · **Origine:** IDEA-024 · **Priorità:** ALTA

**Prerequisiti:** G1-03/G7-08.

**Input:** Progetto versionato, parametri pubblici, vincoli, risorse.

1. Selezionare parametri esposti, valori default, unità e intervalli.
2. Serializzare grafo dipendenze e hash asset in template versionato.
3. Creare istanza indipendente con ID nuovi e migrazione schema.
4. Rigenerare in modo deterministico e bloccare cicli/valori non validi.
5. Testare esportazione, condivisione locale e ripristino..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Due istanze 30 e 60 mm si rigenerano indipendentemente, template e asset originali invariati; ciclo e asset mancante rilevati.

**Limiti:** Template non contiene credenziali, percorsi assoluti o codice arbitrario.

**Stato:** PIANIFICATA / NOT_RUN.

### P10 — Photo to Figure (G10)

**Ticket:** G10-19 · **Test:** T-P10 · **Origine:** IDEA-025 · **Priorità:** MEDIA

**Prerequisiti:** G10-04/G10-10/G10-20.

**Input:** Foto autorizzate, maschere, posa, scala dichiarata.

1. Separare silhouette/relief 2.5D da ricostruzione volumetrica.
2. Allineare riferimenti multi-vista o scegliere generazione assistita marcata approssimata.
3. Ricostruire mesh e rifinire tratti, pose e parti non osservate manualmente.
4. Aggiungere base, spessori, separazioni e riparazioni non distruttive.
5. Verificare corrispondenza osservabile, quote, mesh e stampa campione..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Con foto di figura campione con scala nota: altezza entro 1% del riferimento; foto singola non etichettata come ricostruzione fedele; mesh chiusa verificata.

**Limiti:** Non garantire somiglianza o ricostruzione retro da una foto; consenso prima di servizio esterno.

**Stato:** PIANIFICATA / NOT_RUN.

### P11 — Scan Studio (G10)

**Ticket:** G10-20 · **Test:** T-P11 · **Origine:** IDEA-026 · **Priorità:** MEDIA

**Prerequisiti:** G10-10/G7-06.

**Input:** PLY/OBJ/nuvola punti o foto, metadati scanner, unità.

1. Importare con limiti punti e unità esplicite.
2. Filtrare outlier e registrare scansioni tramite riferimenti e ICP con residui.
3. Stimare normali e generare mesh secondo metodo scelto.
4. Riempire lacune soltanto su copia evidenziando aree inferite.
5. Confrontare distanza campione-superficie e validare geometria esportata..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Fixture di sfera campionata con rumore noto: errore mediano ≤0,2 mm e p95 ≤0,5 mm target; scala ignota e scansioni senza sovrapposizione bloccate.

**Limiti:** Scansioni riflettenti, trasparenti o incomplete non garantiscono ricostruzione accurata.

**Stato:** PIANIFICATA / NOT_RUN.

### P12 — Blueprint to 3D (G10)

**Ticket:** G10-21 · **Test:** T-P12 · **Origine:** IDEA-027 · **Priorità:** MEDIA

**Prerequisiti:** G7-02/G10-08/G7-12.

**Input:** Disegni PDF/PNG/SVG, viste, scala, quote confermate.

1. Importare viste con rotazione e calibrazione.
2. Estrarre linee, quote e simboli assistiti senza eseguire contenuto attivo.
3. Far confermare associazioni tra viste e feature mancanti.
4. Costruire sketch e operazioni parametriche dalla topologia confermata.
5. Confrontare proiezioni e quote con tavola, esportare modello e rapporto..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Tavola fixture con piastra 50×30×5 e foro Ø6: quote ±0,05 mm; conflitto tra viste o quota mancante segnalato prima del commit.

**Limiti:** OCR/IA non è fonte metrologica; conferma manuale obbligatoria.

**Stato:** PIANIFICATA / NOT_RUN.

### P13 — STL to Editable Model (G10)

**Ticket:** G10-22 · **Test:** T-P13 · **Origine:** IDEA-028 · **Priorità:** ALTA

**Prerequisiti:** G7-06/G10-08.

**Input:** STL binario/ASCII, scala mm e tolleranze.

1. Importare mesh e controllare struttura, unità e integrità.
2. Segmentare piani, cilindri e primitive con stima residui.
3. Ricostruire feature parametriche con punti di riferimento e quote confermate.
4. Preservare zone non riconosciute come mesh e distinguere ricostruzione da conversione esatta.
5. Confrontare bounds, volume e distanza superficie, salvare modello e originale..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Piastra STL con foro noto: recupero dimensioni ±0,05 mm e diametro ±0,1 mm target; superficie organica marcata non ricostruibile esattamente.

**Limiti:** STL non conserva storia CAD; non promettere recupero esatto né conversione STEP universale.

**Stato:** PIANIFICATA / NOT_RUN.

### P14 — Egg Maker (G10)

**Ticket:** G10-23 · **Test:** T-P14 · **Origine:** IDEA-029 · **Priorità:** MEDIA

**Prerequisiti:** G10-06/G10-08.

**Input:** Profilo uovo, altezza, diametro, spessore, chiusura.

1. Generare superficie assialsimmetrica o profilo parametrico.
2. Creare guscio superiore/inferiore e bordo con spessore controllato.
3. Aggiungere chiusura scelta e tolleranze da Tolerance Lab.
4. Applicare decorazioni geometriche senza invadere incastri.
5. Esportare parti separate e verificare assemblaggio fisico..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Uovo H80 Ø50 parete 2 mm: quote ±0,05 mm digitali; separazione senza collisione e chiusura testata fisicamente.

**Limiti:** Niente filettatura universale senza prove; parti piccole non certificate per bambini.

**Stato:** PIANIFICATA / NOT_RUN.

### P15 — Stamp Maker (G10)

**Ticket:** G10-24 · **Test:** T-P15 · **Origine:** IDEA-030 · **Priorità:** MEDIA

**Prerequisiti:** G10-01/G10-03.

**Input:** SVG/immagine, dimensioni, bordo, altezza e impugnatura.

1. Pulire profili e distinguere timbro da tagliapasta.
2. Specchiare il testo per impronta su richiesta, mantenendo anteprima del risultato.
3. Estrudere linee con spessore e bordo parametrico.
4. Generare impugnatura o piastra rinforzata e unire volumi compatibili.
5. Testare impronta/taglio reale e leggibilità, export valido..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Testo ASIMMETRICO produce impronta leggibile non specchiata; bordo 1,5 mm ±0,05 digitali; profilo aperto bloccato.

**Limiti:** Non dichiarare idoneità alimentare; materiale e igiene richiedono verifica separata.

**Stato:** PIANIFICATA / NOT_RUN.

### P16 — Lamp Maker (G10)

**Ticket:** G10-25 · **Test:** T-P16 · **Origine:** IDEA-031 · **Priorità:** MEDIA

**Prerequisiti:** G10-03/G10-06/G10-08.

**Input:** Profilo diffusore, dimensioni supporto LED, aperture e pareti.

1. Generare corpo cavo con profili e pattern.
2. Integrare sede per componente misurato e passaggio cavo.
3. Controllare spessore, fori, accesso e separazione delle parti.
4. Simulare solo illuminazione indicativa con geometria reale.
5. Verificare assemblaggio e richiedere misurazioni termiche/elettriche appropriate..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Diffusore fixture Ø100 H120 parete 2 mm: misure ±0,05 digitali e montaggio verificato a freddo; nessun claim sicurezza elettrica.

**Limiti:** Progettare per sorgenti compatibili; niente consigli su rete elettrica o certificazione termica automatica.

**Stato:** PIANIFICATA / NOT_RUN.

### P17 — Puzzle Maker (G10)

**Ticket:** G10-26 · **Test:** T-P17 · **Origine:** IDEA-032 · **Priorità:** MEDIA

**Prerequisiti:** G10-05/G9-06.

**Input:** Schema parti, movimenti ammessi, dimensioni e giochi.

1. Definire vincoli e sequenza di movimento di ogni parte.
2. Generare parti con connettori validati e giochi calibrati.
3. Verificare interferenze lungo percorsi e posizioni finali.
4. Esportare pezzi identificati e istruzioni, mantenere stato risolto.
5. Eseguire montaggio e risoluzione fisica ripetuta..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Puzzle scorrevole fixture: percorso noto raggiungibile, nessun attraversamento geometrico nella simulazione; 20 cicli fisici senza blocchi target.

**Limiti:** Simulazione campionata non prova assenza assoluta di collisioni; rischio piccole parti.

**Stato:** PIANIFICATA / NOT_RUN.

### P18 — Dock Maker (G10)

**Ticket:** G10-27 · **Test:** T-P18 · **Origine:** IDEA-033 · **Priorità:** MEDIA

**Prerequisiti:** G10-07/G10-08.

**Input:** Misure dispositivo, connettore, cavo, angolo e appoggio.

1. Definire inviluppo del dispositivo e zone di accesso.
2. Generare supporto parametrico con margini e passaggi cavi.
3. Controllare ingombri, stabilità geometrica e accessibilità.
4. Separare parti per stampa e aggiungere fissaggi validati.
5. Testare inserimento/rimozione e appoggio con dispositivo reale..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Fixture telefono 80×12 mm con gioco definito: sede digitale ±0,05 mm; inserimento e stabilità su piano collaudati.

**Limiti:** Non garantire resistenza a carichi o sicurezza di ricarica senza test.

**Stato:** PIANIFICATA / NOT_RUN.

### P19 — Box Maker (G10)

**Ticket:** G10-28 · **Test:** T-P19 · **Origine:** IDEA-034 · **Priorità:** MEDIA

**Prerequisiti:** G10-07/G10-08/G7-16.

**Input:** Dimensioni interne/esterne, pareti, coperchio, cerniera, fissaggi.

1. Generare guscio e scegliere riferimento interno o esterno.
2. Creare coperchio e giunto selezionato con gioco misurato.
3. Aggiungere divisori, aperture e sedi senza ridurre spessore minimo.
4. Simulare apertura e controllare collisioni.
5. Esportare parti e verificare apertura/chiusura fisica..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Scatola esterna 80×60×30 parete 2 mm: ingombro ±0,05, interno coerente; 50 cicli apertura/chiusura target senza rottura.

**Limiti:** Tenuta acqua, carico e resistenza a temperatura non certificati.

**Stato:** PIANIFICATA / NOT_RUN.

### P20 — Virtual Print Bed (G6)

**Ticket:** G6-09 · **Test:** T-P20 · **Origine:** IDEA-035 · **Priorità:** ALTA

**Prerequisiti:** G6-04.

**Input:** Profilo stampante, volume utile, zone escluse, bounds componenti.

1. Definire origine piatto e trasformazione da coordinate progetto.
2. Mostrare volume utile con quote e zone vietate.
3. Misurare bounds trasformati e segnare eccedenze XY/Z.
4. Appoggiare parti a Z=0 con trasformazione reale e undo.
5. Salvare profilo versionato e verificare export in coordinate concordate..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Piatto fixture 200×200×180 con margine 5: oggetto 190×190×180 centrato ammesso, 191 mm oltre margine respinto; profilo invalido rifiutato.

**Limiti:** Usare profili misurati o verificati, non presumere dimensioni X2D; bounds non sostituisce slicing.

**Stato:** PIANIFICATA / NOT_RUN.

### P21 — Auto Arrange (G6)

**Ticket:** G6-10 · **Test:** T-P21 · **Origine:** IDEA-036 · **Priorità:** ALTA

**Prerequisiti:** G6-04/G6-09.

**Input:** Ingombri o footprint, piatto utile, gap e orientamenti ammessi.

1. Calcolare footprint o bounding box conservativa in mm.
2. Ordinare elementi con algoritmo deterministico e rotazioni consentite.
3. Posizionare senza sovrapposizioni e fuori zone escluse.
4. Restituire piatti aggiuntivi o elementi non collocabili senza cambiare scala.
5. Validare le trasformazioni e confrontare export/slicer..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Quattro rettangoli 40×40 su piatto 100×100 con gap 5 e margine 5 entrano senza overlap; pezzo 101 mm non collocato; stesso input stesso layout.

**Limiti:** Prima versione rettangolare conservativa; non promette packing ottimo né sicurezza stampa sequenziale.

**Stato:** PIANIFICATA / NOT_RUN.

### P22 — Smart Orientation (G6)

**Ticket:** G6-11 · **Test:** T-P22 · **Origine:** IDEA-037 · **Priorità:** MEDIA

**Prerequisiti:** G6-04/G6-09.

**Input:** Mesh, superfici funzionali protette, profilo materiale.

1. Enumerare orientamenti candidati e normalizzare appoggio a Z0.
2. Calcolare area di contatto, quota massima e proxy overhang.
3. Valutare ingombro e punteggio con pesi dichiarati.
4. Mostrare alternative e vincoli, applicare trasformazione solo su conferma.
5. Verificare nello slicer e confrontare stime con risultato reale..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Cubo con faccia protetta: orientamenti che la appoggiano esclusi; candidato eccedente Z rifiutato; riproducibilità del ranking.

**Limiti:** Non predire automaticamente robustezza, supporti o durata reale.

**Stato:** PIANIFICATA / NOT_RUN.

### P23 — Support Analyzer (G6)

**Ticket:** G6-12 · **Test:** T-P23 · **Origine:** IDEA-038 · **Priorità:** ALTA

**Prerequisiti:** G6-04/G6-11.

**Input:** Mesh orientata, angolo limite, profilo e layer.

1. Calcolare normali facce e angolo rispetto al piano.
2. Identificare regioni rivolte verso basso e superfici sospese.
3. Separare ponti, contatti e zone potenzialmente supportate mediante euristiche dichiarate.
4. Visualizzare overlay e lista aree senza cambiare mesh.
5. Confrontare con slicing su fixture e annotare falsi positivi/negativi..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Fixture con tetto orizzontale sospeso rilevato e parete verticale non marcata a soglia standard; risultato stabile e misurato.

**Limiti:** È un avviso, non un generatore completo di supporti o prova stampabilità.

**Stato:** PIANIFICATA / NOT_RUN.

### P24 — Filament Manager (G10)

**Ticket:** G10-29 · **Test:** T-P24 · **Origine:** IDEA-039 · **Priorità:** MEDIA

**Prerequisiti:** G10-13.

**Input:** Bobine, materiale, colore, massa e profili.

1. Registrare ID bobina, peso lordo/tara e stato.
2. Aggiornare consumi manualmente o da file slicer confermato.
3. Gestire colore effettivo e profili compatibili con Material Studio.
4. Mostrare scorte e discrepanze senza valori negativi.
5. Salvare storico e import/export locale con validazione..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Bobina 1000 g, tara 250 g, consumo 100 g: residuo 650 g; doppio import non duplica consumo, massa invalida rifiutata.

**Limiti:** Stima consumo diversa da pesata reale; nessun servizio cloud obbligatorio.

**Stato:** PIANIFICATA / NOT_RUN.

### P25 — AMS Color Mapping (G10)

**Ticket:** G10-30 · **Test:** T-P25 · **Origine:** IDEA-040 · **Priorità:** ALTA

**Prerequisiti:** G3-04/G6-02/G10-13/G10-29.

**Input:** Palette modello, bobine/slot, compatibilità e file 3MF.

1. Associare colori a materiali e slot mediante distanza cromatica e vincoli.
2. Consentire override manuale e riduzione palette con anteprima.
3. Segnalare slot mancanti o materiali incompatibili.
4. Conservare mappatura e distinguere dati core 3MF da profilo slicer.
5. Importare in Bambu Studio e verificare assegnazioni effettive..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Palette 4 colori e 3 slot: mancato slot visibile e nessuna assegnazione falsa; override persistente; verifica slicer registrata.

**Limiti:** Non presumere numero di slot o supporto API della stampante; nessun comando diretto senza interfaccia verificata.

**Stato:** PIANIFICATA / NOT_RUN.

### P26 — Print History (G10)

**Ticket:** G10-31 · **Test:** T-P26 · **Origine:** IDEA-041 · **Priorità:** MEDIA

**Prerequisiti:** G10-09.

**Input:** Progetto, hash export, profilo slicing, data ed esito.

1. Creare record immutabile di job con ID e revisione.
2. Importare durata e consumo da risultati slicer o input manuale marcato.
3. Registrare foto, misure e esito fisico associati al campione.
4. Consentire filtri, confronto e nuova stampa da revisione conservata.
5. Backup locale e verifica hash del file di riferimento..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Due stampe stesso modello con revisioni diverse restano distinte; file mancante evidenziato; nessuna modifica retroattiva al record.

**Limiti:** Nessun monitoraggio live non autorizzato; dati locali per default.

**Stato:** PIANIFICATA / NOT_RUN.

### P27 — Print Calibration (G6)

**Ticket:** G6-13 · **Test:** T-P27 · **Origine:** IDEA-042 · **Priorità:** ALTA

**Prerequisiti:** G6-08.

**Input:** Provini, quote nominali/misurate, materiale, orientamento e profilo.

1. Generare provini misurabili o usare Tolerance Lab.
2. Acquisire misure ripetute e calcolare errore per asse con dispersione.
3. Proporre compensazione scalare o offset separato con ambito esplicito.
4. Applicare a copia e mostrare quote modificate senza cambiare originale.
5. Stampare provino di verifica e invalidare profilo a cambio materiale/configurazione..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Nominale 20, misurato 19,8: fattore 20/19,8; misure zero/incoerenti rifiutate; verifica fisica separata.

**Limiti:** Non correggere universalmente tutti i fenomeni con fattore unico; non confondere accuratezza digitale e fisica.

**Stato:** PIANIFICATA / NOT_RUN.

### P28 — Failure Lab (G10)

**Ticket:** G10-32 · **Test:** T-P28 · **Origine:** IDEA-043 · **Priorità:** MEDIA

**Prerequisiti:** G10-09/G10-31.

**Input:** Job fallito, foto, misure, parametri e osservazioni.

1. Classificare difetto e conservare contesto della stampa.
2. Separare cause osservate da ipotesi.
3. Proporre una variazione alla volta e provino di controllo.
4. Collegare tentativi, risultati e condizioni operative.
5. Archiviare lezioni con evidenza e confronto prima/dopo..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Due tentativi con una variabile modificata e risultato tracciato; cause non confermate etichettate ipotesi; privacy locale.

**Limiti:** Nessuna diagnosi certa da foto sola; non alterare automaticamente impostazioni stampante.

**Stato:** PIANIFICATA / NOT_RUN.

### P29 — Assembly Guide (G10)

**Ticket:** G10-33 · **Test:** T-P29 · **Origine:** IDEA-044 · **Priorità:** MEDIA

**Prerequisiti:** G9-06/G10-09.

**Input:** Parti, connettori, ordine assemblaggio, hardware misurato.

1. Estrarre BOM con ID, quantità e misure confermate.
2. Costruire sequenza di montaggio da vincoli o conferma utente.
3. Generare viste esplose dal modello reale con orientamento e ID.
4. Indicare inserimenti, controlli, attrezzi e avvertenze pertinenti.
5. Esportare guida e verificarla tramite assemblaggio fisico..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Fixture 3 parti + 4 viti: quantità/ID corretti, sequenza riproducibile; parti mancanti bloccano guida approvata.

**Limiti:** Nessuna istruzione di sicurezza certificata o coppia di serraggio inventata.

**Stato:** PIANIFICATA / NOT_RUN.

### P30 — MORPHIX Intelligence (G10)

**Ticket:** G10-34 · **Test:** T-P30 · **Origine:** IDEA-045 · **Priorità:** BASSA

**Prerequisiti:** G10-17/G6-13.

**Input:** Richiesta, modello aperto, comandi consentiti, misure e calibrazioni.

1. Analizzare metadati e report geometrici del progetto senza invio automatico.
2. Proporre correzioni, dimensioni, meccanismi compatibili e varianti tramite comandi tipizzati.
3. Interpretare riferimenti tecnici e distinguere quote confermate da ipotesi.
4. Confrontare alternative con simulazioni e calibrazioni registrate, proporre senza eseguire azioni arbitrarie.
5. Mostrare diff e anteprima, consenso, undo e log della verifica deterministica..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Fixture comando dimensione, variante e connettore incompatibile: prime due validate e annullabili, terzo respinto; nessun trasferimento senza consenso.

**Limiti:** Estende AI Design Assistant N15; non duplicare provider o motore; niente apprendimento occulto, codice arbitrario o garanzie meccaniche IA.

**Stato:** PIANIFICATA / NOT_RUN.

### P31 — Riproducibilità e lock multipiattaforma (G0)

**Ticket:** G0-07 · **Test:** T-P31 · **Origine:** IDEA-046 · **Priorità:** ALTA

**Prerequisiti:** G0-01/G0-06.

**Input:** Interprete, OS, CPU, dipendenze e wheel disponibili.

1. Inventariare dipendenze dirette/transitive e licenze.
2. Fissare versioni e hash per piattaforma dopo installazione pulita.
3. Eseguire suite su macOS arm64, Windows e Linux target.
4. Registrare lock, incompatibilità e istruzioni rollback.
5. Attivare CI senza credenziali o permessi aggiuntivi..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Due ambienti puliti target riproducono suite e versioni, hash corrispondenti; mismatch bloccante esplicito.

**Limiti:** Snapshot Linux non è lock multipiattaforma; non inventare hash o esiti OS non provati.

**Stato:** PIANIFICATA / NOT_RUN.

### P32 — Golden Geometry Corpus (G0)

**Ticket:** G0-08 · **Test:** T-P32 · **Origine:** IDEA-047 · **Priorità:** ALTA

**Prerequisiti:** G0-04/G0-06.

**Input:** Fixture sintetiche, formule, tolleranze e hash.

1. Creare solidi analitici, fori, concavità, tangenti e casi degeneri.
2. Definire oracolo indipendente per quote, volume e topologia.
3. Conservare file e metadata immutabili con revisione.
4. Confrontare export e versione precedente con soglie esplicite.
5. Ampliare corpus per ogni regressione reale..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Almeno 20 fixture con aspettative numeriche, campione corrotto rifiutato; hash e risultati riproducibili.

**Limiti:** Non assumere corpus completo; prove slicer e fisiche distinte.

**Stato:** PIANIFICATA / NOT_RUN.

### P33 — Property Testing geometrico (G0)

**Ticket:** G0-09 · **Test:** T-P33 · **Origine:** IDEA-048 · **Priorità:** ALTA

**Prerequisiti:** G0-04/G0-06.

**Input:** Seed, generatori profili e vincoli numerici.

1. Generare profili validi e degeneri con seed registrato.
2. Verificare proprietà volume, bounds, trasformazioni e round-trip.
3. Limitare tempo/memoria e riprodurre failure con fixture minimizzata.
4. Registrare differenze di kernel e classificare errori reali.
5. Integrare regressioni senza indebolire soglie..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Almeno 100 semi per suite base, replay identico; casi non validi rifiutati, failure genera riproduzione.

**Limiti:** Test casuali non dimostrano assenza di tutti i difetti.

**Stato:** PIANIFICATA / NOT_RUN.

### P34 — Offline e diagnostica (G1)

**Ticket:** G1-06 · **Test:** T-P34 · **Origine:** IDEA-049 · **Priorità:** ALTA

**Prerequisiti:** G1-04/G1-05.

**Input:** Progetto locale, eventi, coda, log, stato rete.

1. Inventariare funzioni base e dipendenze di rete.
2. Testare import, modifica, salvataggio, export in rete disabilitata dopo installazione.
3. Registrare errori strutturati, tempi e versioni senza foto/segreti.
4. Creare report diagnostico esportabile con anteprima e redazione.
5. Verificare recupero, timeout e fallimento dipendenza opzionale..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Flusso locale nominale senza richieste esterne; diagnosi riproducibile e assenza token/foto nel report; provider remoto assente non blocca base.

**Limiti:** Prima installazione e aggiornamenti possono richiedere rete; integrazioni opzionali dichiarate.

**Stato:** PIANIFICATA / NOT_RUN.

### P35 — Crash Recovery e aggiornamenti (G1)

**Ticket:** G1-07 · **Test:** T-P35 · **Origine:** IDEA-050 · **Priorità:** ALTA

**Prerequisiti:** G1-03/G1-05.

**Input:** Revisioni, manifest, backup, migrazioni e stato processo.

1. Scrivere salvataggio atomico con file temporaneo e fsync dove supportato.
2. Simulare interruzione durante scrittura e recuperare ultima revisione valida.
3. Progettare migrazioni versionate con backup e rollback.
4. Verificare spazio, compatibilità schema e hash prima di aggiornare.
5. Documentare installazione disinstallazione e ripristino senza perdere progetti..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Crash prima/dopo rename conserva almeno una versione valida; migrazione incompatibile rifiutata e backup riapribile; nessun aggiornamento automatico distruttivo.

**Limiti:** Nessuna garanzia su guasto disco senza backup esterno; test OS reali separati.

**Stato:** PIANIFICATA / NOT_RUN.

### P36 — End-to-end stampa e regressione (G6)

**Ticket:** G6-14 · **Test:** T-P36 · **Origine:** IDEA-051 · **Priorità:** ALTA

**Prerequisiti:** G6-05/G6-06.

**Input:** Immagini fixture, profili, export, slicer e stampante.

1. Automatizzare pipeline import fino a file riletto e confrontare snapshot.
2. Verificare misure, colori e organizzazione parti.
3. Aprire in slicer supportato e conservare versione/progetto slicing.
4. Stampare provini e misurare con configurazione annotata.
5. Ripetere dopo cambi kernel o exporter e registrare differenze..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Almeno 5 fixture nominali e 5 negative; STL/3MF validi, slicer senza riparazione obbligatoria per casi approvati; stampa e misure separate.

**Limiti:** CI senza stampante non assegna PASS fisico; stime non sostituiscono slicing.

**Stato:** PIANIFICATA / NOT_RUN.

### P37 — Regressione grafica e performance (G7)

**Ticket:** G7-20 · **Test:** T-P37 · **Origine:** IDEA-052 · **Priorità:** ALTA

**Prerequisiti:** G7-01/G7-05.

**Input:** Scene standard, hardware dichiarato, browser e baseline screenshot.

1. Definire scene e dimensioni viewport riproducibili.
2. Automatizzare screenshot con camera fissa e tolleranza antialias.
3. Misurare p50/p95 frame, latenza, CPU/GPU/RAM e durata generazione.
4. Testare cambio contesto, crash GPU, annullamento e memory leak.
5. Confrontare prima/dopo e bloccare regressioni oltre soglia approvata..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Target 60 FPS scene standard, p95 input ≤100 ms e generazione ≤3 s secondo fixture; nessuna crescita RAM persistente >10% dopo 20 cicli target.

**Limiti:** Software rendering e GPU reale distinti; screenshot non verifica geometria.

**Stato:** PIANIFICATA / NOT_RUN.

### P38 — API contracts e plugin locali (G10)

**Ticket:** G10-35 · **Test:** T-P38 · **Origine:** IDEA-053 · **Priorità:** MEDIA

**Prerequisiti:** G10-16/G0-07.

**Input:** Schema API, manifest plugin, versioni, capability e test.

1. Documentare endpoint reali, richieste/risposte/errori e revisioni.
2. Generare schema e verificare compatibilità con client attivo.
3. Definire manifest generatori locali con API versionata e permessi minimi.
4. Validare plugin, isolare fallimenti e rifiutare incompatibilità.
5. Testare disattivazione, migrazione, regressione e documentazione automatica..

**Output:** Revisione o report verificabile, originale immutato; errori espliciti e risultati non collaudati marcati NOT_RUN.

**Accettazione:** Plugin fixture dichiarato compatibile espone generatore reale; manifest incompatibile rifiutato; disabilitazione non perde progetto; schema API verificato contro runtime.

**Limiti:** Nessuna esecuzione automatica di codice terzo non fidato; sandbox e trust da progettare.

**Stato:** PIANIFICATA / NOT_RUN.


### R01 — Procedural Engine condiviso (G5)

**Ticket:** G5-05 · **Test:** T-R01 · **Origine:** IDEA-054 · **Priorità:** ALTA

**Prerequisiti:** G0-03/G0-04/G1-02/G5-03/G5-04.

**Input:** Parametri tipizzati in mm, seed, versione algoritmo, profilo e grafo dei nodi.

1. Definire contratto di generatore con ID stabile, versione, schema, limiti, seed e validazione prima di ogni job.
2. Adattare primitive, estrusioni, sweep e loft, raccordi, CSG e tessellazione al kernel scelto, riusando l’adapter G0.
3. Definire DAG con parametri dipendenti, socket locali e materiali; rilevare cicli e input non validi prima del calcolo.
4. Implementare rigenerazione deterministica, caching per hash, cancellazione, budget e commit atomico su revisione corrente.
5. Esporre parti con ID, trasformazioni, connettori, BOM, warnings e mesh validate; integrare registrazione generatori e test regressione.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Stesso schema/seed/versione produce stesso risultato canonico su fixture; cambio parametro aggiorna solo dipendenze; ciclo, NaN e input fuori budget rifiutati; export riletto e confronto volume/dimensioni.

**Limiti:** Non promettere CSG, loft, qualità CAD o determinismo tra piattaforme senza prova; nessuna seconda pipeline parallela.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R02 — Pattern & Lattice — estensione Pattern Studio (G7)

**Ticket:** G7-21 · **Test:** T-R02 · **Origine:** IDEA-055 · **Priorità:** ALTA

**Prerequisiti:** G5-05/G7-17/G7-06.

**Input:** Solido, cella, passo, spessore minimo, dominio, seed e profilo stampa.

1. Riutilizzare Pattern Studio e definire celle reticolari, alveolari e Voronoi con parametri fisici.
2. Generare reti 2D/3D e limitare il numero di celle prima di allocare memoria.
3. Intersecare con dominio, unire nodi e mantenere spessori/giunti; distinguere reticolo interno, superficie e traforo.
4. Mostrare preview LOD e mappe spessori; supportare undo e ripristino senza alterare originale.
5. Verificare mesh chiuse, nodi, volume, pareti e export; stampare coupon di almeno tre tipi.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Fixture cubo con 3 tipi di cella e 3 passi: quote nominali, nessun frammento indesiderato, limiti memoria e pareti minime verificati; coupon fisici con esito registrato.

**Limiti:** Voronoi non garantisce resistenza; analisi strutturale separata e profilo ugello/materiale obbligatorio.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R03 — Libreria procedurale originale e moduli anatomici (G9)

**Ticket:** G9-07 · **Test:** T-R03 · **Origine:** IDEA-056 · **Priorità:** ALTA

**Prerequisiti:** G5-05/G9-03/G9-04/G9-06.

**Input:** Ricette geometriche, socket, profili anatomici, metadati licenze e miniature.

1. Catalogare archetipi originali di teste, occhi, corpi, arti, ali, code, corna e accessori; usare primitive/sweep o asset con licenza verificata.
2. Definire coordinate locali, proporzioni, punti di attacco, classi compatibilità, simmetria e regole di scala.
3. Generare varianti riproducibili e registrare hash, origine, licenza, autore e versione per ogni ricetta o mesh.
4. Riutilizzare connettori G9 e Component Builder; preview generata dalla geometria effettiva, non foto decorativa.
5. Verificare combinazioni nominali/incompatibili, forme chiuse e incastri con provini; conservare esempi originali.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Almeno 3 archetipi, 3 teste, 3 corpi, 3 code, 3 accessori con combinazioni compatibili misurate e rifiuto degli attacchi incompatibili; evidenza di provenienza per tutti gli asset.

**Limiti:** Nessuna copia di asset proprietari o scraping; licenze non verificate = asset non distribuibile.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R04 — Popping Maker (G10)

**Ticket:** G10-36 · **Test:** T-R04 · **Origine:** IDEA-057 · **Priorità:** ALTA

**Prerequisiti:** G5-05/G8-05/G9-07/G10-04/G10-28.

**Input:** Personaggio, contenitore, tipo attuatore (manuale/pressione), corsa, guide, tolleranze.

1. Creare famiglie originali di contenitori e personaggi con socket; scegliere un meccanismo per MVP.
2. Generare cavità, guida antirotazione, finecorsa, ritenzione e accesso per assemblaggio/riparazione.
3. Configurare corsa e giochi con profili misurati, collisioni lungo il percorso e stabilità.
4. Integrare varianti estetiche, materiali separati, vista esplosa, lista componenti e istruzioni.
5. Esportare parti reali; slicing e collaudo del ciclo di apertura/chiusura su campioni fisici.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** 3 configurazioni con corsa nominale verificata entro 0,2 mm digitale, nessuna collisione nella corsa utile; target 1000 cicli fisici senza blocchi o distacchi, da registrare.

**Limiti:** Molle/switch reali solo con misure; parti piccole e pizzicamento segnalati; non certificato come giocattolo.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R05 — Mold Maker (G10)

**Ticket:** G10-37 · **Test:** T-R05 · **Origine:** IDEA-058 · **Priorità:** ALTA

**Prerequisiti:** G5-05/G7-06/G7-16/G10-22.

**Input:** Mesh o solido, piano divisione, offset, materiale colata, canali e perni.

1. Validare originale e scegliere piani di separazione; individuare sottosquadri e zone non estraibili.
2. Generare blocchi e cavità mediante CSG, compensazione e spessore esterno.
3. Creare perni anti-inversione, canali di colata/sfiato, flange e chiusure parametriche.
4. Mostrare sezione, estrazione assistita e collisioni; supportare più parti con ID stabili.
5. Verificare volumi, allineamento, rilettura export e prova di colata con materiale dichiarato.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Fixture sfera e pezzo asimmetrico: cavità e pareti misurate ±0,1 mm digitali; perni accoppiati, sottosquadro fixture segnalato, prova colata e separazione registrate.

**Limiti:** Nessuna garanzia di uso alimentare, termico o a pressione; compatibilità materiali e sformatura fisica da provare.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R06 — Kinetic Maker — estensione Fidget (G10)

**Ticket:** G10-38 · **Test:** T-R06 · **Origine:** IDEA-059 · **Priorità:** MEDIA

**Prerequisiti:** G5-05/G9-06/G10-05/G10-08.

**Input:** Schema cinematico, ingranaggi, camme, leve, alberi, cuscinetti e profili hardware.

1. Definire libreria di giunti, ingranaggi a evolvente e camme con parametri e limiti validi.
2. Generare supporti, trasmissioni, albero e arresti, riusando Engineering e Smart Assembly.
3. Implementare cinematica con vincoli, rapporti, fase e collisioni lungo il ciclo, indicando risoluzione e limiti.
4. Integrare geometrie originali decorative, accessori, regolazioni, BOM e vista esplosa.
5. Collaudare rapporti, ingombri, export e moto manuale dei prototipi fisici.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Due coppie di ingranaggi con rapporti attesi, una camma con corsa misurabile e un manovellismo; collisioni fixture rilevate; 100 cicli fisici target per ciascun meccanismo approvato.

**Limiti:** Non certifica durata, coppia o portata; materiali e lubrificazione secondo profilo reale.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R07 — Terrain Maker (G10)

**Ticket:** G10-39 · **Test:** T-R07 · **Origine:** IDEA-060 · **Priorità:** MEDIA

**Prerequisiti:** G5-05/G6-01/G6-02/G7-06/G10-06.

**Input:** Griglia quote, DEM/heightmap con unità/CRS, dimensioni, scala verticale, base e risoluzione.

1. Importare griglia locale e poi DEM documentati; gestire NoData, proiezione, datum, ritaglio e licenze.
2. Generare solido a griglia triangolata con base chiusa e scala in mm; riusare primitive terrain_solid dopo audit.
3. Aggiungere cornici, etichette, rilievi, livelli, divisione piatto e varianti; edifici solo con dati dedicati.
4. Controllare bounds, volume, pareti e risoluzione; distinguere altezza reale, esagerazione e dati mancanti.
5. Integrare UI e export STL/3MF; fixture analitiche e campione geografico con misure e slicer.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Piano/rampa/griglia rettangolare con volume analitico e bounds ±0,05 mm, determinismo STL, NoData rifiutato o gestito esplicitamente; campione DEM con CRS documentato e stampa.

**Limiti:** Backend V13 copre solo griglia locale non negativa rettangolare; niente DEM, georeferenziazione, edifici, UI o collaudo fisico.

**Stato:** PARZIALE — primitive heightfield e 6 test locali; protocollo completo NOT_RUN.


### R08 — Automata Maker — modalità di Kinetic Maker (G10)

**Ticket:** G10-40 · **Test:** T-R08 · **Origine:** IDEA-061 · **Priorità:** MEDIA

**Prerequisiti:** G9-07/G10-38/G10-04.

**Input:** Personaggio modulare, sequenza movimento, albero/camme, base, limiti e fasi.

1. Definire movimenti originali semplici (oscillazione, salita, rotazione) e punti di attacco dei personaggi.
2. Riutilizzare trasmissioni Kinetic e convertire profilo movimento in camme/leveraggi parametrizzati.
3. Sincronizzare più elementi, controllare fasi, arresti, collisioni e interferenze sul ciclo.
4. Generare struttura, carter accessibile, manovella, parti decorative e istruzioni di assemblaggio.
5. Validare traiettorie digitali e 100 cicli manuali target con misure, foto e difetti.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Due automi originali con almeno due movimenti sincronizzati; traiettoria/escursione confrontate con fixture, zero collisioni non previste; prova manuale documentata.

**Limiti:** Non è simulazione dinamica completa; evitare parti accessibili pericolose e motorizzazione non testata.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R09 — Modifica universale mesh — estensione editor (G7)

**Ticket:** G7-22 · **Test:** T-R09 · **Origine:** IDEA-062 · **Priorità:** ALTA

**Prerequisiti:** G0-03/G7-06/G7-13/G7-15/G7-18.

**Input:** Mesh importata, selezione, operazione, tolleranza e revisione.

1. Mappare selezione regioni/superfici e rilevare feature riconoscibili con confidence.
2. Integrare cancellazione, foro, chiusura, taglio, fusione e levigatura con validazione.
3. Aggiungere modifica facce riconoscibili, morphing, proiezione, incisione su curve e inserimento connettori.
4. Mostrare delta e preservare dettagli; undo/redo e annullamento su copia.
5. Collaudare mesh nominali, aperte, degenerate e non riconoscibili; rilettura export.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Fixture con foro e taglio a misura, fusione senza facce interne, limite deviazione levigatura dichiarato; nessuna promessa di recupero CAD da mesh arbitraria.

**Limiti:** Non tutte le mesh sono riparabili o parametriche; dettagli mancanti non inventati come misure reali.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R10 — Color Painting e separazione geometrica (G7)

**Ticket:** G7-23 · **Test:** T-R10 · **Origine:** IDEA-063 · **Priorità:** ALTA

**Prerequisiti:** G3-04/G5-02/G7-01/G7-18/G6-02.

**Input:** Mesh, palette, selezione di facce, maschere e materiali.

1. Implementare pennello, riempimento regioni, selezione, maschere e texture importate.
2. Persistenza del colore per faccia o regione su revisione; conservare colore originale.
3. Separare materiali in volumi stampabili dove geometricamente fattibile; controllare contatti e spessori.
4. Collegare Material Studio e mapping AMS esistente, distinguendo colore visivo da filamento.
5. Validare 3MF, parti, colori e undo; verificare slicer con profilo reale.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Fixture multicolore con mapping corretto e nessun gap/overlap oltre soglia dichiarata; round-trip 3MF e slicer con colori verificati.

**Limiti:** Texture grafica non equivale a geometria o colore stampabile; mapping slicer non garantito.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R11 — Engineering Lab — estensione meccanica (G10)

**Ticket:** G10-41 · **Test:** T-R11 · **Origine:** IDEA-064 · **Priorità:** ALTA

**Prerequisiti:** G6-08/G6-13/G7-07/G9-06/G10-08/G10-38.

**Input:** Assemblaggio, profili hardware, densità/materiali, vincoli e condizioni di carico.

1. Riutilizzare fit checker, clearance, motion e thickness; definire profili hardware misurati con versioni.
2. Calcolare volume, massa e baricentro per densità dichiarata; verificare proiezione su base di appoggio.
3. Integrare verifiche d’ingombro, traiettorie, interferenze e mappe gioco/spessore.
4. Definire eventuale analisi strutturale preliminare con ipotesi, discretizzazione, condizioni al contorno e confronto analitico.
5. Validare fixture e provini reali; separare stima, simulazione e certificazione.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Baricentro cubo e composito verificati analiticamente, fixture instabile rilevata, giochi misurati; benchmark strutturale se solver disponibile, altrimenti NOT_RUN.

**Limiti:** Nessuna certificazione strutturale, elettrica o termica; resistenza anisotropa richiede dati/prove.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R12 — Conversione e riparazione universale file (G10)

**Ticket:** G10-42 · **Test:** T-R12 · **Origine:** IDEA-065 · **Priorità:** ALTA

**Prerequisiti:** G2-02/G2-05/G6-03/G7-06/G10-22.

**Input:** STL, 3MF, STEP/STP, OBJ, FBX, GLB/GLTF, PLY, DXF, SVG, PDF, HEIC/HEIF, raster.

1. Inventariare codec/kernel e licenze; dichiarare capacità reali per import/export e formato.
2. Rilevare firma, limiti, unità, materiali, scene, risorse esterne e contenuti non fidati.
3. Integrare conversione mesh/CAD/2D con report perdita di feature e risoluzione; PDF solo estrazione assistita.
4. Riutilizzare Mesh Doctor ed Export Inspector, preservare originale/hash e revisione.
5. Fixture nominali e negative per ciascun formato supportato; round-trip e parser indipendente.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Matrice capacità per tutti i formati elencati, esiti e limiti per ciascuno; round-trip dimensioni entro soglia dichiarata e materiali quando rappresentabili; formati non supportati rifiutati.

**Limiti:** STEP solo con kernel CAD idoneo; STL non recupera feature parametriche originali; no codec presunti.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R13 — Produzione batch e ottimizzazione — estensione Print (G10)

**Ticket:** G10-43 · **Test:** T-R13 · **Origine:** IDEA-066 · **Priorità:** MEDIA

**Prerequisiti:** G6-10/G6-14/G10-15/G10-30/G10-31/G10-33.

**Input:** Varianti, profili, piatti, job slicing disponibili, materiali e BOM.

1. Riutilizzare Variant Generator e Auto Arrange per batch con manifest e ID per revisione.
2. Implementare export atomico multiplo, annullamento, retry e risultati separati per variante.
3. Usare dati slicing effettivi per layer, materiale, tempi e scarti; non inventare stime come risultati.
4. Integrare coda locale, checklist parti, manuale illustrato, qualità e prototipi fisici con versioni.
5. Testare batch di almeno 20 varianti, fallimento parziale, annullamento e ripristino; confronto slicer.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** 20 varianti distinte con export coerente, nessun file stale, errori isolati, misure e dati layer/materiale confrontati con sorgente slicer quando disponibile.

**Limiti:** Nessuna stampa automatica o upload a stampante senza interfaccia autorizzata; valori mancanti NOT_RUN.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.


### R14 — MORPHIX Builder — generatore di generatori (G10)

**Ticket:** G10-44 · **Test:** T-R14 · **Origine:** IDEA-067 · **Priorità:** ALTA

**Prerequisiti:** G5-05/G7-19/G9-07/G10-16/G10-35/G10-42.

**Input:** Ricetta versionata, grafo parametri, componenti, socket, vincoli, controlli UI e fixture.

1. Definire schema dichiarativo con ID, input tipizzati, min/max, default, dipendenze e output; niente eval o codice arbitrario.
2. Collegare nodi procedurali esistenti e componenti importati; validare DAG, socket, unità e budget.
3. Generare automaticamente pannello contestuale con soli controlli pertinenti, anteprima e rollback.
4. Salvare/versionare ricette locali, migrazioni, miniature dalla mesh e libreria; importare solo manifest convalidati.
5. Creare due generatori fixture (supporto parametrico e personaggio modulare), rigenerare varianti e collaudare export, reload e incompatibilità.

**Output:** Revisione o rapporto verificabile, parti e riferimenti stabili, errori espliciti; originale immutato.

**Accettazione:** Due generatori creati senza codice utente, almeno 3 varianti ciascuno, round-trip progetto con seed e hash, ciclo/parametro invalido bloccati, nessuna esecuzione arbitraria.

**Limiti:** Non è un ambiente per script non fidati; estensioni native seguono contratto plugin e revisione separata.

**Stato:** NOT_RUN — specifica V13; nessun collaudo completo.
