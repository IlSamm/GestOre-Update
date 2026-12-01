# Registro decisioni (ADR)

| ID | Stato | Decisione e motivo | Fonte / revisione |
|---|---|---|---|
| ADR-001 | Vincolo | Uso personale locale, niente account obbligatorio/mercato; riduce dipendenze e protegge dati | AGENTS, piano |
| ADR-002 | Accettata | Codice attivo separato dal Clicker storico; preservare prototipo senza farlo diventare kernel | AGENTS, V8–V13 |
| ADR-003 | Aperta | Kernel definitivo: confrontare Manifold e alternative con precisione, CSG, licenza, prestazioni; nessuna selezione ancora | G0-02–05 |
| ADR-004 | Vincolo | mm, Z verticale, coordinate destrorse; revisione come fonte di verità | AGENTS, K01, W01 |
| ADR-005 | Accettata per piano | ECC nativo dichiarato, nessuna copia manuale; runtime non verificato | CLAUDE, V9 |
| ADR-006 | Accettata per piano | Motore procedurale e registro condivisi; Kinetic/Automata e Lattice estendono moduli esistenti | R01–R14, V13 |
| ADR-007 | Aperta | Palette, tipografia, logo e layout finale: semplificare, validare con utente; concept precedenti non approvati | G1-01, DESIGN_SYSTEM |
| ADR-008 | Aperta | Lock multipiattaforma e packaging desktop dopo riproduzione; non imporre snapshot Linux | G0-01/P31 |
| ADR-009 | Accettata per processo | Registri derivati da CSV, una sola fonte di stato; dashboard non muta ticket | V14 |

Nuovo ADR: ID, data, ticket, problema, alternative e trade-off, evidenze, scelta, stato (proposta/accettata/sostituita), approvazione, migrazione/rollback. Non cambiare una decisione approvata senza nuova voce; collegare requisito e test. Le voci storiche riassumono vincoli documentati, non attribuiscono approvazioni tecniche non registrate.

## V15 — Routing specialistico
Decisione: agenti locali read-only complementari a ECC, un integratore responsabile; routing esplicito per ticket e fallback documentato. Motivazione: precisione di dominio e revisione senza conflitti di scrittura. Nessun nuovo plugin, permesso o dipendenza. Verifica runtime aperta.
