# Modello di rapporto da compilare dal ricevente durante lo sviluppo

Non è un rapporto già eseguito. Compilare con fatti osservati, non con valori presunti. Non duplicare permanentemente lo stato canonico; collegare backlog, log e artefatti. Separare le prove non applicabili motivate da quelle non eseguibili.

## Identificazione
- Ticket / scheda / protocollo: [da compilare]
- Revisione sorgente, commit o hash: [da compilare]
- Requisito e prerequisiti canonici: [da compilare]
- Stato iniziale: presenza, evidenza, blocchi, parti riutilizzabili
- Obiettivo limitato e contratto input/output, unità, precisione, errori e rollback
- PLAN: specialisti effettivamente invocati, versione e sintesi; eventuale fallback NOT_RUN

## Realizzazione
- Alternative considerate, decisione, motivazione e rischio
- File e simboli modificati; migrazioni e compatibilità
- Fixture nominali, negative e limiti; criteri canonici non alterati
- Ambiente reale, versioni, comando e log per ciascuna prova

| Criterio / prova | Fixture e soglia | Misura osservata | Esito | Evidenza / limite |
|---|---|---|---|---|
| [da compilare] | [da compilare] | [da compilare] | NOT_RUN | [da compilare] |

Categorie separate se pertinenti: unità e integrazione software, topologia/quote/volume, parser indipendente e round-trip export, UI e persistenza, prestazioni hardware, slicing reale, stampa fisica, funzionamento meccanico e compatibilità piattaforma. Non attribuire PASS a una categoria sulla base dell'esito di un'altra. Non utilizzare valori sintetici spacciandoli per misure.

## Revisione e uscita
- REVIEW/QA: ruolo effettivo, diff e prove consultate, difetti e correzioni; fallback esplicito
- Regressioni e controlli ripetuti dopo correzioni
- Lacune residue e motivi di NOT_RUN / FAIL / BLOCKED
- Stato proposto per il ticket, prove necessarie per la chiusura
- Approvazione del responsabile, se effettivamente concessa
- Prossimo passo e file di stato/log da aggiornare

## Scheda di disponibilità specialisti/strumenti
Per ogni risorsa valutata: nome, origine, URL ufficiale, versione/commit, capacità pertinente, compatibilità, licenza, permessi e dati trasmessi, verifica effettiva di disponibilità, alternativa, decisione e motivazione. Registrare separatamente definizione locale presente, client che la carica e delega realmente avvenuta. Non installare senza autorizzazione.
