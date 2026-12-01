---
name: morphix-ideas
description: Valuta e registra idee concrete per migliorare MORPHIX; usa quando si chiede di proporre miglioramenti, valutare alternative o riesaminare un modulo.
---
1. Leggi AGENTS.md e `docs/development/INNOVATION.md`; consulta soltanto il ticket corrente e le righe pertinenti di `IDEAS.csv`.
2. Distingui bug o requisito mancante in scope da nuova proposta. Cerca duplicati; non creare un nuovo ticket se quello esistente copre il problema.
3. Formula proposte con problema, valore, rischio, dipendenze, alternativa più semplice, criterio di accettazione e priorità proposta. Se disponibili, usa gli agenti ECC pertinenti per un secondo parere; non simulare risultati.
4. Registra le idee in `IDEAS.csv` con ID univoco, origine e stato PROPOSTA; mantieni il ticket attivo. Chiedi approvazione prima di cambiare requisiti, architettura o ordine dei gate.
5. Solo dopo approvazione esplicita, aggiorna i registri vincolanti e i test. Registra gli ID nel SESSION_LOG, senza gonfiare il checkpoint. Non dichiarare implementata una proposta.
