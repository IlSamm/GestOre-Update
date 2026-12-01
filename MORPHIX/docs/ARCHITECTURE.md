# MORPHIX — Architettura di riferimento V14

Stato: **proposta architetturale operativa**, non nuova implementazione. Vincoli derivati da schede e AGENTS; scelta kernel, persistenza e tecnologia desktop rimangono da validare. Non spostare file funzionanti prima di un ticket autorizzato.

## Oggi
`app/server.py` (HTTP loopback) → `app/forma/studio.py`, `image_lab.py`, `engine.py` → `geometry_qa.py` / `export_qa.py` → STL/3MF. UI in `app/web/`. `print_layout.py` e `procedural.py` sono primitive backend anticipate; `legacy_clicker/` è isolato. La mappa di implementazione distingue evidenza parziale da assenza di evidenza.

## Target e confini
| Strato | Responsabilità | Ticket / schede | Divieti |
|---|---|---|---|
| Shell e workspace | progetti, selezione, inspector, Crea/Precisione | G1 / W01–W02; G7 / U01–U02 | nessuna geometria autorevole nel renderer |
| Application | comandi tipizzati, transazioni, undo/redo, job, cancel/revisioni | W01–W02, N05, P38 | nessun commit stale, effetti espliciti |
| Dominio progetto | asset immutabili, unità mm, ID, schema e migrazioni | G1, W01, N12, P35 | nessuna perdita di originali |
| Import/Image/Vector | decoder limitato, editing non distruttivo, contorni condivisi | I01–I05, V01, R12 | no I/O esterno implicito |
| Geometria | adapter kernel, CSG, tessellazione, controllo indipendente | K01–K03, G01–G02 | non dipendere dalla UI; non scegliere kernel per decreto |
| Procedurale | DAG, ricette, seed/versione, socket, componenti | R01–R08, R14 | unico registro, niente motori duplicati |
| Editor e meccanica | mesh/solidi, vincoli, misure, assemblaggio, colore | U02, M01–M04, R09–R11, P01–P09 | collisioni/forze solo con evidenza |
| Output | revisione validata, formati e preflight, piatto, slicing esterno | E01–E02, P20–P29, R13, Q01 | nessun export approvato se QA obbligatorio manca |
| Infrastruttura locale | storage, workers, cache, log, profili e plugin autorizzati | P31–P38 | rete/credenziali e script non fidati esclusi |

Direzione dipendenze: UI → application → dominio/contratti → adapter. I servizi di dominio non importano HTTP/rendering. L'adapter converte tipi e precisione; QA indipendente legge l'output effettivo. Una revisione associa parametri, input asset hash, versione schema/kernel/ricetta, mesh/parti e avvisi. Preview e export derivano dalla stessa revisione; errori e cancellazione non invalidano l'ultimo salvataggio valido. Cache ricostruibile, non fonte autorevole. Confini per job costosi: budget memoria/tempo, progresso e cancellazione cooperativa; nessun trasferimento automatico in cloud.

## Evoluzione sicura
G0: spike e decisione kernel, validazione numerica/negativa e lock per piattaforma. G1: schema, transazioni e UI minima. G2–G6: pipeline import→vettori→solidi→export. G7: strumenti editor e QA visuale. G8–G9: meccanismi misurati. G10: generatori e servizi integrati. Il piano canonico conserva l'ordine esatto. Migrazioni incrementali con adapter e test, non riscrittura totale. Nuove cartelle/moduli solo quando il ticket lo richiede, documentando confini e aggiornando la mappa. Nessun servizio commerciale.
