# Mappa implementazione — V14

La mappa completa per ID è `FEATURE_REGISTRY.json`, derivata dalle tabelle e da `IMPLEMENTATION_EVIDENCE.json`. Le associazioni sono candidate da verificare, non protocolli superati. Le schede senza associazione sono **DA_ISPEZIONARE**, non automaticamente assenti. Per ogni ticket l'audit mostra file, simboli e test rilevati, limiti, prerequisiti e prossimo passo. Leggere il codice e ripetere il protocollo dedicato prima di cambiare stato.

| Area | Implementazione osservata | Test disponibili | Limite |
|---|---|---|---|
| Kernel / QA | `app/forma/engine.py`, `geometry_qa.py` | `test_g0.py` | estrusioni/profili, non kernel CSG generale |
| Immagini | `image_lab.py`, `studio.py` | `test_image_lab.py`, `test_studio.py` | raster e composizione prototipali |
| Generatori | `studio.py:build` | `test_studio.py` | cinque modi sperimentali |
| Export | `engine.py:stl/three_mf`, `export_qa.py:read_export` | `test_export_qa.py`, `test_g0.py` | profilo limitato, slicer non verificato |
| Workspace | `app/server.py`, `app/web/` | `verifica.py`, test browser storici | persistenzа e interfaccia non definitive |
| Piatto | `print_layout.py:Bed/arrange` | `test_print_layout.py` | AABB, no UI o slicing |
| Terreno | `procedural.py:terrain_solid` | `test_procedural.py` | heightfield, no UI o DEM |
| Clicker | `legacy_clicker/` | `legacy_clicker/tests/test_engine.py` | storico, non implementazione attiva |

Aggiornare la mappa dopo ispezione e test: per scheda, percorsi, simboli reali, test e limite. I log specifici devono essere collegati ai ticket nel BACKLOG e ai protocolli nella MATRICE_TEST. Non riutilizzare un PASS generale per approvare più ticket. Non introdurre stati paralleli nella mappa: lo stato di workflow è quello canonico del backlog/checkpoint.
