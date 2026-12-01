# Checklist rilascio personale

Non è la checklist di consegna ZIP: è il criterio per dichiarare il software utilizzabile. Tutti i punti aperti alla V14.

- [ ] G0–G10 approvati esplicitamente, ordine rispettato, ticket e protocolli specifici con evidenze (non basta la suite).
- [ ] Kernel scelto, fixture golden, property testing, import ostile, precisione e regressioni verificati.
- [ ] Installazione pulita, dipendenze bloccate per OS/architettura, licenze registrate, avvio locale e core offline, rollback aggiornamento.
- [ ] Progetti salvati/riaperti, migrazioni, backup/restore, crash recovery e annullamento provati.
- [ ] Pipeline reale import→editing→vettori→mesh→STL/3MF→slicer; unità, colori e geometrie indipendentemente riletti.
- [ ] Meccanismi provati con coupon, materiale, ugello, misure e stampa fisica; limiti espliciti.
- [ ] UI approvata dall'utente, nessun comando finto, tastiera/focus/accessibilità, regressione visuale e benchmark dichiarati.
- [ ] Test Mac/Windows e GPU reali, compatibilità Bambu Studio/AMS, evidenze archiviate.
- [ ] Nessun difetto critico aperto; limiti residui accettati esplicitamente; manuale, esempi e diagnosi coerenti.
- [ ] Manifest completo, sorgenti e registri sincronizzati, pacchetto unico verificato dopo estrazione.

Per ogni voce registrare ticket, commit/hash, ambiente, comando/procedura, soglia, esito, log e revisore. NOT_RUN/BLOCKED non equivalgono a PASS. Nessun rilascio automatico.
