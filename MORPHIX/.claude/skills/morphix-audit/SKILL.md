---
name: morphix-audit
description: Audit iniziale del repository, test locali, lacune e prove prima di riprendere MORPHIX.
---
1. Leggere AGENTS.md, STATE.json e STATO_REALE.md. Verificare git status se presente; non sovrascrivere lavoro altrui.
2. Eseguire `python scripts/audit_project.py --run-tests` dopo aver verificato dipendenze in ambiente isolato. Consultare `docs/development/local_audit/REPORT.json` e solo log pertinenti. In assenza di dipendenza o permesso registrare BLOCKED, non fingere risultati.
3. Distinguere PASS delle suite generali da esecuzione dei protocolli T-*. Ispezionare implementazione effettiva del ticket, UI, file esportati e test. Non approvare un gate automaticamente. Se un requisito è già soddisfatto, registrare prova specifica e proporre revisione; non riscrivere inutilmente. Se parziale, definire lacuna misurabile; se assente, implementare in ordine; se duplicato, riusare il modulo canonico.
4. Verificare disponibilità reale ECC e agenti pertinenti, eseguire revisione indipendente. Non scaricare automaticamente codice esterno né bypassare permessi.
5. Aggiornare checkpoint e registro con evidenze; procedere con morphix-next. Le prove fisiche e runtime non disponibili restano NOT_RUN.

6. Consultare MASTER_INDEX.md e il report V14: `candidate_evidence` rileva file e simboli, `gaps` elenca prove mancanti. Questi non costituiscono un giudizio semantico. Verificare manualmente i candidati del ticket; aggiornare IMPLEMENTATION_EVIDENCE.json se necessario. Rigenerare registro e dashboard dopo modifiche canoniche.

Applicare `/morphix-specialists` e `docs/development/SPECIALIZED_AGENTS.md`: routing PLAN prima del codice e REVIEW dopo prove, verificare catalogo effettivo ECC e specialisti, registrare NOT_RUN quando non esposti. Nessuna delega inventata; rispettare autorizzazioni e prerequisiti.
