# MORPHIX / Image Lab — documentazione storica G0.2 (sperimentale)

**Nota V9:** questo README descrive il flusso storico a immagine singola. Per il Personal Workshop attivo leggere `../docs/IMPLEMENTAZIONE_V8.md` e `../docs/development/STATO_REALE.md`.

Prima fase indipendente: immagine raster → geometria piatta 3D multicolore. Non sostituisce il prototipo Clicker 0.1; lo prepara. Nessuna funzione futura simulata.

## Avvio (Mac / Linux)
Richiede Python 3.11+ (versioni recenti consigliate).

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python server.py
```
Aprire http://127.0.0.1:8000 nel browser. Usare un esempio o caricare PNG/JPG/WEBP; generare, personalizzare e rigenerare. Esportare 3MF o STL. Il server è solo locale, non destinato a pubblicazione Internet.

## Cosa contiene
- Palette da 1–8 colori, quantizzata sui soli pixel del soggetto; rimozione dello sfondo con trasparenza o colore dominante connesso ai bordi.
- Sagoma ritagliata al soggetto, risoluzione di lavoro massima 256 px per lato; semplificazione parametrica, filtro delle isole piccole, preservazione di fori trasparenti.
- Base e strato colorato uniforme con dimensioni in mm. Ogni regione ha una mesh propria, con controllo degli spigoli orientati. STL monocolore senza suddivisioni, 3MF con parti a origine comune.
- Anteprima ortografica interattiva Canvas 2D delle mesh, non un renderer WebGL generale. Modifica della palette e dimensioni, esportazione disabilitata per parametri non rigenerati.

## Correzioni G0.2
- Rifiuto di profili invalidi, quote non finite o altezza non positiva.
- Rifiuto dei contatti degeneri fra isole nel solido estruso; `extrude_separate` permette separazione esplicita a livello API Python. Non è ancora integrata nell'interfaccia.
- Funzione `circle` con budget cordale e volumetrico; raccordi 2D del modulo legacy usano il nuovo budget. Non ricostruisce curve fotografiche.
- Controlli strutturali della mesh e rilettura binaria dello STL, dopo conversione float32. Un file non valido viene rifiutato. 3MF: controllo strutturale per oggetto prima della scrittura.
- Non vengono ancora validate tutte le intersezioni fra triangoli, le cavità arbitrarie, le collisioni o le unioni CSG 3D.

## Test
`python -m pip install -r requirements-dev.txt`

`python -m unittest discover -s tests -v`

## Limiti
Non è un generatore di solidi a partire da fotografie in prospettiva. Non esegue segmentazione IA o vettorializzazione Bézier. Immagini sfumate/antialias complesse possono creare contorni invalidi e venire rifiutate; ridurre il numero di colori o semplificare l'immagine. Rimozione sfondo adatta a fondi uniformi. Il filtro elimina isole piccole, ma non certifica spessore minimo o stampabilità. Le isole disconnesse non hanno una base comune. Controlli topologici non equivalgono a una validazione completa delle collisioni o della stampa. Non sono stati verificati Bambu Studio, Safari, stampa fisica e mappatura AMS. Nessun clicker, switch, articolazione, abbonamento o account in questo modulo.

## Gate successivo
Prima di iniziare il modulo switch: ampliare i test con immagini reali, verificare esportazioni su Bambu Studio e stampare un campione multicolore. Poi introdurre un profilo meccanico calibrato per uno switch reale.

V13: `forma.procedural.terrain_solid` è una primitive backend sperimentale per griglie di altezze locali; test in `tests/test_procedural.py`. Non è un generatore accessibile dalla UI.
