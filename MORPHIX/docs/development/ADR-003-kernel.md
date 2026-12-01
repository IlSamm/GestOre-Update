# ADR-003 — Kernel geometrico 3D: manifold3d 3.5.5

| Campo | Valore |
|---|---|
| Data | 2026-12-01 |
| Ticket | G0-02, G0-03, G0-04, G0-05 (schede K01–K03) |
| Stato | **PROPOSTA** — evidenze software PASS su Linux; approvazione del responsabile e matrice macOS/Windows (CI) richieste |
| Sostituisce | ADR-003 "Aperta" in DECISIONS.md |

## Problema
Il prototipo G0.2 genera solo estrusioni 2.5D di profili shapely (`image_lab.extrude`, `engine.layered`). Mancano CSG 3D generale, cavità, trasformazioni, rivoluzioni, campi impliciti e un validatore di autointersezioni. Tutti i generatori successivi (G5–G10) ne dipendono.

## Alternative valutate
| Opzione | Pro | Contro | Esito |
|---|---|---|---|
| **manifold3d 3.5.5** (Apache-2.0, wheel Linux/macOS/Windows) | CSG robusto garantito manifold, veloce, `level_set` (organico/lattice), `min_gap` (collisioni/tolleranze), hull, Minkowski, split, revolve, deterministico | Solo mesh: niente BRep, fillet storici, STEP | **Scelto** |
| OpenCascade (build123d / cadquery-ocp) | BRep, STEP, fillet/shell | Wheel >100 MB, tessellazione da validare, più lento | Rinviato a spike dedicato quando servono STEP/fillet (K03.5) |
| trimesh boolean | Già in dev | Delega a manifold; strato superfluo | Scartato |
| Backend 2.5D di riferimento | Già validato G0.2 | Nessuna booleana 3D | **Conservato** come riferimento e fallback esplicito (non silenzioso) |

## Evidenze (Linux x86_64, Python 3.13.18)
- `app/tests/test_kernel.py`: T-K01 (cubi sovrapposti 1500/500/500 mm³ a scala 0,1×/1×/10×, bounds ±0,05 mm, trasformazioni, specchiatura, cavità con 2 gusci), T-K02 (tetraedro, faccia duplicata, triangolo collineare, vertice pinzato, guscio invertito, cavità invertita, cubi interpenetranti, contatti faccia/spigolo/punto, STL troncato/vuoto, NaN), T-K03 (cerchi Ø5/30/100 ≤0,02 mm cordale e ≤0,1% area, unione tangente rifiutata, repair che non chiude fori). Tutti PASS.
- `scripts/benchmark_kernel.py --jobs 20` → `docs/development/benchmarks/KERNEL_BENCHMARK.json`: 81 casi (12 profili G0.2 × 3 scale × 2 backend + 3 solidi analitici × 3 scale), tutti approvati dal validatore indipendente, volume entro max(0,01 mm³; 0,1%), deterministici (SHA-256 identico su 20 job), STL riletto con trimesh watertight. p50 mediano manifold 0,47 ms vs riferimento 0,93 ms; p95 massimo 183 ms (sfera forata, 12k triangoli, dominato dalla serializzazione Python). Picco RSS ~111 MB.
- Difetto trovato e corretto dal benchmark: la sfera di Manifold perde ~23/n² di volume; con la formula dei cerchi l'errore era 0,33% (>0,1%). Ora i segmenti soddisfano anche un budget di volume verificato sul risultato.
- Corpus golden (23 fixture) e property testing (≥120 esempi Hypothesis derandomizzati, replay identico): PASS.

## Decisione
Un solo modulo (`app/forma/kernel.py`) importa manifold3d. Contratto: `Solid` immutabile, sempre chiuso e orientato; primitive, estrusione con fori, rivoluzione, hull, level_set; union/difference/intersection; translate/rotate/scale/mirror/transform; `to_mesh()` in float64; `report()`. Errori tipizzati `KernelError`, mai risultati parziali. I contatti degeneri sono classificati da MORPHIX prima della booleana (Manifold li risolverebbe silenziosamente per perturbazione simbolica). Il validatore (`geometry_qa.inspect`) è indipendente dal kernel: predicati orient3d esatti (filtro statico + fallback razionale), gusci, annidamento e cavità.

## Limiti dichiarati
Nessuna superficie CAD, nessun STEP, nessun fillet storico. Le pieghe complanari tra triangoli che condividono uno spigolo non sono classificate. L'equivalenza degli hash tra piattaforme non è un criterio di accettazione (FP/TBB); i volumi lo sono.

## Rollback
Rimuovere `manifold3d` dai requisiti; i generatori 2.5D restano sul backend di riferimento. I generatori che richiedono CSG 3D restituiscono un errore esplicito.
