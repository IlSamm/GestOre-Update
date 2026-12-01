# Architettura 0.1

## Decisioni
Python + Shapely 2.1 per il primo motore 2.5D, Pillow per raster; HTTP locale standard library; HTML/CSS/JS e canvas con proiezione ortografica, senza CDN. Scelto per rendere il prototipo riproducibile, con poche dipendenze. Non è una scelta vincolante per produzione. Valutare Three.js/WebGL e Manifold WASM per mesh arbitrarie, React/TS per editor complesso, worker e code per elaborazioni. Valutare licenze e prestazioni prima di integrare.

## Pipeline
Raster RGBA -> limite 80 px per lato -> quantizzazione -> unione di rettangoli per colore -> sagoma/offset -> sezioni poligonali a livelli Z -> triangolazione vincolata di superfici e pareti -> mesh indicizzate -> viewer / STL / 3MF.

`forma/engine.py`: funzioni pure principali, schema p con width,height,shape,clearance,relief,colors,keyring,baseColor,capColor,removeBg,image (data URL); `build` restituisce mesh e warning. Ogni mesh: name,color,vertices [x,y,z],faces [a,b,c]. I colori del pulsante sono parti indipendenti con origine comune; la base è separata. Nessuna collision detection generale.

API POST `/api/build`: JSON parametri -> geometrie. `/api/3mf`: file 3MF. `/api/export`: ZIP di STL e 3MF. HTTP 400 per parametri invalidi, 500 per errori interni. Nessuna persistenza server. Progetto JSON con versione schema 1.

## Evoluzione
Separare core da plugin generatori. Ogni plugin espone schema parametri, build, metadati e validatori. Componenti modulari con connettori nominati, origine, orientamento, inviluppi, licenze e revisione. Creare fixture per joint print-in-place, verificare sovrapposizioni, spessori e distanza minima tra parti. Introdurre export multi-materiale verificato in più slicer. Un sistema 3D generico richiede un kernel diverso dal presente approccio a strati; non usare la versione 0.1 per promettere CAD arbitrario.

## Produzione futura
Frontend statico/CDN, API autenticata e isolata, database progetti, object storage, limiti upload, job queue, log strutturati, rate limiting, backup, HTTPS, cancellazione dati. Pagamenti e licenze dopo validazione prodotto. Nessuna chiave incorporata nel frontend.
