---
name: morphix-checkpoint
description: Salva lo stato persistente del lavoro MORPHIX prima di compattare, terminare la sessione o consegnare una modifica.
---
Aggiorna `docs/development/STATE.json` (schemaVersion 1, activeTicket, status, lastResult, nextAction, blocker, evidence). Lo stato è operativo, non approva gate. Aggiorna solo i ticket verificati in BACKLOG.csv e annota nel log `docs/development/SESSION_LOG.md` la modifica, i test con esito, limiti e prossimo passo. Non inserire transcript, immagini personali o segreti. Mantieni il checkpoint sotto 12 KB, breve e specifico. Usa `python scripts/verify_development.py` per validare. Prima di /compact richiama questa skill, poi ECC strategic-compact se disponibile. Dopo compattazione il hook ricarica lo stato. Se nessun cambiamento, non inventare una nuova prova.
