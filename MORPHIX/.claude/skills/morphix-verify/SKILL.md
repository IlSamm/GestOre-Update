---
name: morphix-verify
description: Verifica una modifica MORPHIX con test di regressione, revisione, export e criteri di gate. Usa dopo modifiche al codice o alle configurazioni.
---
- Identifica ticket e artefatti, esegui test mirati, poi `python verifica.py` e `python scripts/verify_development.py`. Usa l'interprete del progetto. Per JS esegui `node --check app/web/app.js`. Se manca una dipendenza, esito BLOCCATO, non PASS.
- Se disponibili, invoca ecc:verification-loop e il reviewer più adatto (ecc:python-reviewer o ecc:code-reviewer; ecc:security-reviewer per file/API/input). Il reviewer riceve diff, requisiti e test, non l'intero master. Per geometrie usa anche morphix-geometry-auditor se serve revisione specialistica.
- Verifica la matrice T-* applicabile; per export rileggi byte e confronta unità, bounds, parti e volume. Se richiesto usa browser, slicer e stampa fisica con prove separate; non simulare esiti.
- Registra comando, versioni, fixture, misure, PASS/FAIL/BLOCCATO/NOT_RUN e log. Il successo della suite non chiude il gate; serve approvazione esplicita.

Applicare `/morphix-specialists` e `docs/development/SPECIALIZED_AGENTS.md`: routing PLAN prima del codice e REVIEW dopo prove, verificare catalogo effettivo ECC e specialisti, registrare NOT_RUN quando non esposti. Nessuna delega inventata; rispettare autorizzazioni e prerequisiti.
