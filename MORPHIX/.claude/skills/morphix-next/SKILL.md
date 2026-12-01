---
name: morphix-next
description: Avvia o riprende il prossimo ticket MORPHIX, con dipendenze, test e routing ECC. Usa quando l'utente chiede di proseguire, implementare o correggere il progetto.
---
1. Leggi AGENTS.md, `docs/development/STATE.json`, `STATO_REALE.md` nella stessa cartella. Controlla `git status` se esiste un repository e non sovrascrivere modifiche altrui.
2. Esegui `python scripts/ticket_context.py` per il contesto compatto del ticket attivo (oppure specifica l’ID); cerca il ticket in BACKLOG.csv; leggi i suoi passaggi in TASK_ELEMENTARI.csv, protocollo in MATRICE_TEST.csv e scheda in SPECIFICHE_V7.md. Verifica dipendenze nel piano. Non avanzare a un gate non autorizzato.
3. Verifica disponibilità ECC tramite gli strumenti effettivamente esposti. Usa architect per decisioni architetturali, planner solo se serve un piano complesso; non entrambi senza motivazione. Usa tdd-guide e tdd-workflow per la modifica. Se ECC manca, applica il ciclo AGENTS manualmente e registra il limite.
4. Riproduci il difetto o baseline, scrivi prove, implementa il ticket senza modifiche laterali. Non nascondere difetti critici o introdurre funzioni fittizie.
5. Richiedi revisione mirata, esegui `/morphix-verify`; aggiorna il checkpoint tramite `/morphix-checkpoint`. Se il ticket resta bloccato registra la causa, non saltare il gate.

6. Se emergono opportunità non comprese nel ticket, registrale secondo `docs/development/INNOVATION.md` (skill morphix-ideas quando pertinente). Correggi i difetti in scope; non avviare nuovi lavori senza approvazione.


7. Se è la prima sessione di questa consegna o manca audit attuale, usare morphix-audit (o il relativo script) prima del ticket. Verificare se la funzionalità è già operativa, parziale, assente o bloccata con prove specifiche; non duplicare implementazioni.

Applicare `/morphix-specialists` e `docs/development/SPECIALIZED_AGENTS.md`: routing PLAN prima del codice e REVIEW dopo prove, verificare catalogo effettivo ECC e specialisti, registrare NOT_RUN quando non esposti. Nessuna delega inventata; rispettare autorizzazioni e prerequisiti.
