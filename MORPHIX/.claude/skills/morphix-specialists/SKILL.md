---
name: morphix-specialists
description: Seleziona e coordina specialisti di geometria, CAD, stampa 3D, meccanica, rendering e QA MORPHIX per il ticket corrente.
---
Leggi AGENTS.md e docs/development/SPECIALIZED_AGENTS.md. Esegui `python scripts/agent_route.py` (oppure passa l'ID del ticket). Verifica i ruoli effettivamente esposti dal client, ECC e gli strumenti specialistici già installati. Cerca alternative ufficiali affidabili se manca una capacità, senza installarle automaticamente. Invoca gli specialisti PLAN prima del codice e REVIEW dopo test reali, con contesto circoscritto. Se non disponibili, usa checklist locali e registra NOT_RUN per la delega; mai simulare una review. Registra evidenze e limiti nel checkpoint; nessun avanzamento automatico.
