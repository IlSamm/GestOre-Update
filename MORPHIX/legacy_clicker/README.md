# FORMA Studio — Alpha 0.1.0

Piattaforma locale per generare prodotti 3D. Primo vertical slice: Clicker Studio da immagine a geometria, con base, pulsante e rilievi colorati. Nome provvisorio, nessuna verifica marchio.

## Avvio (Mac, Windows, Linux)

Richiede Python 3.10+ (consigliato 3.12). Apri il terminale nella cartella estratta:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python server.py
```

Windows PowerShell: `py -m venv .venv`, poi `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` e `.\.venv\Scripts\python.exe server.py`. Non serve Node né un account. Apri http://127.0.0.1:8000. Per un iPad sulla stessa rete fidata: avvia `python server.py --host 0.0.0.0`, apri `http://IP_DEL_COMPUTER:8000`; non esporre pubblicamente il server. Per l'accesso da un altro dispositivo può servire autorizzare il firewall. Le immagini sono elaborate localmente e non archiviate dal server.

## Funzioni implementate
- Import PNG/JPEG/WEBP, quantizzazione (2–6 colori), trasparenza e rimozione opzionale del colore del pixel in alto a sinistra; non è segmentazione IA.
- Forma rettangolare arrotondata, cerchio e sagoma da immagine; misure, colori, rilievo, tolleranza, portachiavi.
- Base con cavità e sede switch, pulsante con sede a croce cieca; profilo MX sperimentale.
- Solidi costruiti con operazioni poligonali Shapely e triangolazione vincolata; visualizzatore canvas 3D ortografico con orbita e zoom; viste assemblata, esplosa e piatto illustrative.
- Esportazione 3MF con materiali e due elementi nel build, e pacchetto STL separati; progetto JSON salvabile e riapribile.
- Esempio originale `examples/face.png` e modello esportato di prova.

## Verifica

```bash
python -m pip install -r requirements-dev.txt
python -m unittest discover -s tests -v
```

Le prove automatiche verificano i casi campione, solidi chiusi, orientamento facce, volume positivo, dimensioni, struttura ZIP/XML e STL. Non verificano tutte le immagini possibili né stampabilità fisica. Non è stato provato in Bambu Studio. Il 3MF usa materiali base standard: l'assegnazione effettiva AMS va controllata nello slicer. Non promette supporti zero. Il profilo switch deve essere misurato e calibrato sul componente reale. La preview assemblata non simula lo switch né la corsa. I rilievi sono separati e adiacenti al pulsante, con un piccolo margine tra zone; gli STL non conservano colori. La sagoma e la risoluzione raster sono limitate. Il server non è adatto alla produzione (assenza auth, rate limiting, HTTPS, code di lavoro). Non sono presenti Flexi, marketplace, cloud, pagamenti o IA.

Vedi `docs/ARCHITECTURE.md`, `docs/ROADMAP.md`, `docs/PRINT_TEST.md`, `AGENTS.md`. Per inizializzare un repository locale: `git init && git add . && git commit -m "FORMA alpha 0.1"`. Nessun repository remoto creato.
