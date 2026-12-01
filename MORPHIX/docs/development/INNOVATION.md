# MORPHIX — Innovazione continua V11

`IDEAS.csv` è il registro persistente delle proposte, separato dal backlog vincolante. Le 15 idee iniziali ChatGPT (IDEA-001–015) sono state incluse nel piano su richiesta dell’utente e sono ora requisiti pianificati, non implementazioni. La relazione tra idea, ticket, scheda, test e prerequisiti è in `IDEAS_IMPLEMENTATION.csv`. Alcune approfondiscono requisiti esistenti: in tal caso estendere il ticket pertinente anziché duplicarlo. Le specifiche master e le decisioni approvate restano vincolanti.

## Regola per tutti gli agenti (Claude, Codex, ECC e altri)
Durante pianificazione, revisione e collaudo, valutare se esistono soluzioni più precise, semplici, robuste, fluide o utili. Proporre attivamente idee concrete quando c'è una lacuna reale; non inventare novità obbligatorie a ogni sessione. Leggere solo le idee attinenti al ticket corrente, deduplicare rispetto al backlog e alle specifiche, e registrare le idee nuove senza cambiare il ticket attivo. Se ECC è disponibile, usare planner/architect pertinenti per alternative e revisione; verificare gli strumenti realmente esposti, senza fingere deleghe. Il responsabile del prodotto decide l'approvazione delle estensioni.

## Flusso
1. Rilevare il bisogno con evidenza, problema, utenti o scenario d'uso; confrontare il codice e i requisiti esistenti.
2. Registrare ID IDEA univoco, descrizione, origine, ticket correlati, priorità proposta, accettazione misurabile. Distinguere difetti già in scope (da correggere nel ticket) da nuove funzionalità (proposte). Se manca un ticket correlato, registrare `DA_ASSEGNARE` e motivarlo nella descrizione.
3. Valutare beneficio, costo, complessità, impatto su geometria/UX/risorse, dipendenze e rischio. Aggiungere l'analisi alla descrizione; proporre alternativa più semplice. Non scegliere nuove dipendenze senza prova tecnica.
4. Presentare al responsabile solo le idee pertinenti e prioritarie. Stati ammessi: PROPOSTA, IN_ANALISI, APPROVATA, RIFIUTATA, RINVIATA, INTEGRATA. PRIORITA: ALTA/MEDIA/BASSA è un suggerimento, non un permesso a saltare gate.
5. Solo con approvazione esplicita, aggiornare specifica, backlog, passaggi, matrice test, eventuale ADR e stima; documentare approvazione, ID ticket e test nella descrizione. Non modificare retroattivamente risultati storici. Non segnare INTEGRATA prima del collaudo pertinente. Un solo ticket attivo.
6. Al checkpoint, conservare eventuali ID di idee nuove nel SESSION_LOG. Non inserire tutto il registro nel prompt iniziale; recuperare solo i riferimenti utili. Il registro è condiviso tra agenti e tra sessioni.

## Vincoli invariati
Uso personale, local-first, nessun abbonamento, marketplace o account obbligatorio. UI originale scura e viewport dominante; nessuna copia del riferimento. Geometrie reali, precisione misurabile, test digitali e fisici distinti. Nessuna aggiunta estetica che mascheri problemi tecnici. Nessun cambio architetturale invasivo o ampliamento dello scope senza approvazione; non ritardare il gate corrente per idee opzionali.

## Valutazione delle priorità
ALTA: migliora direttamente qualità geometrica, affidabilità, recupero o flusso essenziale. MEDIA: migliora produttività o personalizzazione. BASSA: sperimentale, richiede infrastruttura o dipendenze non ancora validate. La priorità si rivaluta in funzione delle prove e delle dipendenze; non è una promessa di realizzazione.


## V12
IDEA-016–053 integrate come requisiti pianificati su richiesta utente. Le estensioni già sovrapposte a Image, Engineering, Print, AI, Library e QA ampliano il modulo canonico: non crearne una copia. Registro, ticket e specifica restano distinti da implementazione e prova.
