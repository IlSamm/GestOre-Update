# Roadmap operativa

Stati: IMPLEMENTATO = codice presente; TESTATO AUTO = fixture riuscite; DA VALIDARE = manca prova esterna/fisica; PIANIFICATO = non implementato. Nessuna stima di calendario finché non misuriamo lo sforzo reale.

| ID | Attività | Stato | Accettazione |
|---|---|---|---|
| CORE-01 | Motore a strati, triangolazione, mesh | TESTATO AUTO | fixture chiuse, volume positivo e dimensioni coerenti |
| CORE-02 | Raster -> rilievi 2.5D | TESTATO AUTO | immagine campione con più parti e colori |
| CORE-03 | Viewer, salvataggio JSON, API locale | IMPLEMENTATO | smoke test UI, progetto riaperto |
| CORE-04 | STL / 3MF | TESTATO AUTO | struttura valida e STL leggibili; slicer ancora da verificare |
| CLICK-01 | Base e sede MX approssimativa | DA VALIDARE | misurazione reale, campioni tolleranza, ritenzione switch |
| CLICK-02 | Pulsante, corsa, assenza interferenze | DA VALIDARE | montaggio e 1000 pressioni sul campione |
| CLICK-03 | Bambu Studio / AMS | DA VALIDARE | import reale, due oggetti, assegnazione colori, slice e stampa |
| CLICK-04 | Rimozione sfondo avanzata, SVG, curve | PIANIFICATO | fixture trasparenti, buchi, contorni fedeli, output valido |
| CLICK-05 | Switch multipli e posizionamento | PIANIFICATO | minimo due pulsanti indipendenti testati |
| CORE-05 | Kernel 3D arbitrario / WebGL | PIANIFICATO | import mesh, booleani validi, profilo prestazionale |
| FLEX-01 | Giuntura print-in-place | PIANIFICATO | coupon articolati con tolleranze e stampa verificata |
| FLEX-02 | Connettori e libreria originale | PIANIFICATO | 3 teste, 2 corpi, 2 code combinabili |
| FLEX-03 | Editor Flexi | PIANIFICATO | configurazione esportabile e 3 animali stampati |
| APP-01 | Account, cloud e sicurezza | PIANIFICATO | isolamento utenti, ripristino, controllo upload |
| APP-02 | Abbonamenti e licenze | PIANIFICATO | test sandbox, gestione diritti e cancellazione |
| EXP-01 | Keychain, Magnet, Logo, Fidget, Art, Figure, Utility, Engineering | PIANIFICATO | release singole con test per ogni generatore |
| BIZ-01 | Costi, render, negozi e marketplace | PIANIFICATO | validazione prodotto e legale |
| AI-01 | Assistente parametrico / AI design | PIANIFICATO | output verificato dal kernel, costi controllati |

Priorità immediata: CLICK-01/02/03 prima di espandere l'editor. Non partire da account, branding definitivo o marketplace. Rischi principali: robustezza delle geometrie, profilo switch, stampa multicolore, prestazioni con raster complessi, licenze asset. Mitigazioni: fixture, campioni fisici, test slicer, limiti computazionali, asset originali.
