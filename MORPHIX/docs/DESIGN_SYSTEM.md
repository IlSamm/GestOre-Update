# MORPHIX — Design system, requisiti minimi

La direzione visuale finale è **ancora aperta**. I concept viola/glow precedenti non sono approvati: l'utente ha chiesto semplicità e ha rinviato la grafica. Non trattare immagini di riferimento come layout da replicare. G1-01 e G7/P37 governano progettazione, prototipi e test.

## Principi
- Modello 3D protagonista, tema scuro neutro ma leggibile; pochi livelli visivi, niente neon o gradienti ornamentali obbligatori.
- Navigazione stabile, modalità Crea/Precisione, strumenti progressivi: mostrare solo ciò che è pertinente all'oggetto/attività; pannelli richiudibili e ridimensionabili. Non duplicare azioni nella barra, nella sidebar e nell'inspector.
- Controlli coerenti per unità, valori, slider/numero, colore, librerie visive reali, errori, caricamento, annullamento, stato salvataggio. Vietati pulsanti finti; funzioni non disponibili non devono apparire operative.
- Selezione viewport/gerarchia sincronizzata; comandi contestuali e tastiera; focus visibile e ordine logico. Stato errore distinto anche senza colore. Target WCAG 2.2 AA per UI applicabile (verificare contrasto, tastiera, zoom, etichette); non dichiarare conformità senza audit.
- Token semantici centralizzati: background, surface, border, text, muted, accent, selected, warning/error/success; spacing, radius, type scale e motion. Palette, font e logo da approvare con prove comparative, non imposti da questo documento.
- Preview progressiva senza blocco UI; stato di job, cancellazione, stale e recovery. Semplificazioni grafiche non cambiano geometria esportata.

## Criteri di verifica
Prototipo Home e viewport con task rappresentativi (importare, generare, modificare, esportare); confrontare numero di azioni, chiarezza e errori. Test con keyboard/mouse e trackpad, finestre desktop strette e larghe, zoom 200%; tablet/smartphone solo dopo definizione del supporto. Screenshot reali per regressioni con fixture/versione/browser/dimensione; nessun concept spacciato per implementazione. Benchmark target già presenti: 60 FPS, feedback ≤100 ms, generazione standard ≤3 s nel contesto dichiarato, da misurare. Preferenza reduced-motion rispettata. Nessuna approvazione visuale implicita; chiedere all'utente confronto prima di congelare identità grafica.
