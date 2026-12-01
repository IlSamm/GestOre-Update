# MORPHIX Procedural Engine — contratto e integrazione V13

**Stato:** contratto pianificato; unica primitive anticipata `app/forma/procedural.py:terrain_solid`. Tutte le funzioni avanzate richiedono implementazione e collaudo. Il checkpoint G0-01 rimane attivo. Non creare schermate o generatori finti, non usare asset proprietari senza diritto di utilizzo.

## Architettura prevista

`UI contestuale → parametri/schema/versione → grafo DAG/ricetta → job annullabile → adapter kernel G0 → parti/mesh e connettori → QA → commit revisione → preview/export esistenti`.

Un registro condiviso associa ID stabili a ricette e capacità; non caricare codice non fidato. Parametri numerici finiti, unità mm, Z verticale, coordinate destrorse, seed esplicito, schema e versione algoritmo; hash input canonico, riferimenti asset per hash, chiavi cache comprendenti versione del kernel. Ogni risultato include ID stabili per parti, trasformazioni, metadati materiali, socket (origine e assi locali, classe, dimensioni e giochi), avvisi e prove. Il renderer non è fonte di verità; le stesse geometrie validate servono a preview ed export. I nodi dichiarano dipendenze e costo stimato; budget di triangoli, memoria e tempo fissati su fixture; rilevare cicli e riferimenti mancanti, rifiutare input fuori limite. Stale job non può salvare né esportare una revisione sostituita. Cancellazione e undo conservano il progetto precedente.

## Registro canonico: ampliare, non duplicare

| Strumento | Casa canonica e ticket | Strategia |
|---|---|---|
| Procedural Engine | G5-05 | Servizio condiviso, non schermata separata |
| Libreria originale | G9-07/G9-03/G10-16 | Ricette anatomiche e socket modulari |
| Popping Maker | G10-36 | Nuovo generatore; riusa Clicker, Flexi, Figure e Box |
| Mold Maker | G10-37 | Nuovo generatore; riusa CSG/Engineering/Mesh Doctor |
| Terrain Maker | G10-39 | Nuovo generatore; riusa Art/Export |
| Kinetic Maker | G10-38/G10-05 | Modalità Fidget; riusa Engineering e Smart Assembly |
| Automata Maker | G10-40/G10-38 | Modalità Kinetic, non secondo motore cinematico |
| Pattern & Lattice | G7-21/G7-17 | Estensione Pattern Studio |
| Mechanism/SnapFit/Thread/Connector | G10-05/G10-08/G9-01/G9-06/G10-41 | Estendere meccanismi, incastri, filetti e adattatori esistenti |
| Brick / Stand | G10-07/G10-27 | Aggiungere moduli a Utility/Dock; standard connettori |
| Miniature | G10-04/G9-07/G10-39 | Figure e terreni, asset originali |
| LED | G10-03/G10-25 | Logo/Lamp, passaggio cavi, diffusori, profili hardware misurati |
| Mosaic | G10-06/G7-21/G10-15 | Art, pattern modulari e varianti |
| Puzzle | G10-26/G10-14 | Puzzle Maker esistente; divisione e incastri |
| Modifica mesh, colori | G7-22/G7-23 | Editor condiviso, non editor separati |
| Conversione, produzione | G10-42/G10-43 | Import/Export/Print esistenti |
| MORPHIX Builder | G10-44/G10-16/G10-35 | Ricette dichiarative sopra motore comune |

I moduli Brick, SnapFit, Miniature, LED, Thread, Connector, Mosaic e Stand non hanno nuovi generatori separati: il mapping è vincolante. Quando si sviluppano i ticket canonici, verificare i sottocasi (mattoncini con passo e prova di accoppiamento; snap fit e filetti con coupon reali; stand con dimensioni e stabilità; LED con ingombro, cavo e diffusore, non certificazione termica; mosaico con celle identificabili; miniatura con parti e scala; adattatori con compatibilità). Se un requisito non è coperto dal protocollo corrente, aggiungere fixture e criteri al ticket pertinente prima di approvarlo. Non sostituire una funzione già valida solo per uniformare il nome.

## Asset e libreria

Per ciascun asset/ricetta registrare identificatore, versione, autore, origine o URL quando esistente, licenza e obblighi di distribuzione, modifiche, hash, unità, connettori e compatibilità. Originali preferiti; font, mappe DEM e librerie open source solo previa verifica effettiva di licenza, compatibilità e attribuzione. Nessuna dipendenza nuova necessaria per `terrain_solid`. Non includere risorse a licenza ignota. Le miniature sono render della stessa revisione della geometria. Per forme organiche, realizzare una base originale modulare (sweep/loft/sculpt controllati), non ricostruzioni immaginarie spacciate per misure; impiegare librerie verificate solo dove utili.

## Sequenza di sviluppo

Prima audit (`python scripts/audit_project.py --run-tests`), poi G0-01 e gate in ordine. Non lavorare su R01–R14 prima dei prerequisiti. Per ogni modulo confrontare ticket, codice, parametri e comportamento, marcare assente/parziale/duplicato/bloccato/verificato con prova dedicata; preservare il codice valido. Pianificare tramite ECC se disponibile; verificare con agente geometrico locale e test indipendenti. La pipeline generale non è prova di funzionamento di ciascun generatore. Misure, test digitali, UI, slicer e prova fisica sono categorie di evidenza distinte. Registrare esiti in matrice e checkpoint; nessun gate chiuso automaticamente.

## Primitive implementata V13

`terrain_solid(heights, width_mm, depth_mm, base_mm=2.0, vertical_scale=1.0)` restituisce un `Mesh` deterministico: matrice rettangolare 2–128 per asse; valori non negativi in mm, larghezza/profondità 1–1000 mm; base positiva; altezza totale <=1000 mm. Triangoli superiori e inferiori con bordi verticali chiusi; rifiuto input invalidi; validatore strutturale esistente. Test su piano, rampa, griglia rettangolare, determinismo STL e input errati. Non import DEM, niente UI, 3MF dedicato, simulazione geografica o prova fisica. Il validatore non copre in generale auto-intersezioni e gusci annidati. Il modulo non seleziona il kernel finale e non chiude G5/G10.
