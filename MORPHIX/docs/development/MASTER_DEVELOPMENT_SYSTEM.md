# MORPHIX — Master Development System / ECC

Questo documento è operativo e parte del repository. `AGENTS.md` è la politica comune a Codex e Claude; `CLAUDE.md` la importa e aggiunge il routing Claude. Le regole tecniche esistenti rimangono in PDF/schede/piano. Non duplicare le regole ECC e non installare contemporaneamente plugin nativo e copia manuale completa. Nessun abbonamento o modulo commerciale.

## 1. Avvio di una sessione
Aprire la cartella radice del progetto in Claude Code. Il caricamento di `.claude/settings.json` richiede un client compatibile e fiducia nella cartella. Il marketplace ECC ufficiale è dichiarato con `affaan-m/ECC` e il plugin `ecc@ecc` è abilitato a livello progetto. Manifest upstream consultato: 2.2.3; il riferimento GitHub non è fissato a un commit e non equivale a una versione effettivamente installata. Prima di ogni aggiornamento controllare release/diff e registrare versione/commit realmente caricati; non installare da mirror. Conservare le configurazioni locali esistenti; se ECC è già installato in un altro scope, controllare con `/plugin` e risolvere conflitti senza disinstallare configurazioni globali automaticamente. Il percorso nativo prevede gli hook propri di ECC; non copiarne altri.

Prima verifica nel client: `/plugin` (Installed, `ecc@ecc`), `/agents` (nomi effettivi), elenco skill, `/hooks` (hook MORPHIX una sola volta), `/doctor` e controllo di eventuali conflitti. Se plugin non installato dopo la fiducia, usare `/plugin marketplace add https://github.com/affaan-m/ECC` e `/plugin install ecc@ecc` scegliendo scope progetto se richiesto e riavviare. Se già presente, non registrarlo due volte. Node 18+, Git e Claude Code compatibile con plugin; non è necessario avviare il software MORPHIX per consegnarlo all'agente. Non usare `--dangerously-skip-permissions`. Le preferenze effettive del client e le policy gestite possono prevalere. Il profilo hook ECC minimal limita attività accessorie; il cap del contesto ECC è 2000 caratteri, non un limite ai token totali. Non modificare hooks globali, MCP o credenziali. Nessun collegamento automatico a servizi esterni aggiunto dal progetto; il plugin di terzi richiede fiducia e revisione delle sue capacità.

## 2. Agenti e skill ufficiali ECC — routing selettivo
I seguenti nomi sono documentati dal repository ufficiale, non copie locali. Invocare solo se esposti dalla versione installata; le skill sono preferibilmente on-demand. Per ogni delega fornire ticket, file, contratto, casi nominali/negativi, limiti e formato di output; non caricare PDF integrale o dati privati. Nessuna catena multi-agente per fix banali.

| Fase | ECC ufficiale | Uso MORPHIX / output |
|---|---|---|
| Pianificazione complessa | ecc:planner | Dipendenze, piano breve e test |
| Decisione strutturale | ecc:architect | ADR kernel/schema/revisioni; non sempre insieme a planner |
| Implementazione | ecc:tdd-guide; ecc:tdd-workflow | RED-GREEN-refactor, fixture, codice reale |
| Revisione generale | ecc:code-reviewer | Findings riproducibili, regressioni |
| Revisione Python | ecc:python-reviewer | Contratti, numeri, sicurezza, prestazioni |
| Revisione sicurezza | ecc:security-reviewer | Upload/decoder, SVG, ZIP, XML, API e percorsi |
| Verifica | ecc:verification-loop | Comandi, risultati, limiti; non sostituisce prove MORPHIX |
| Contesto | ecc:strategic-compact | Compattazione su confini di fase dopo checkpoint |

Specialista locale `morphix-geometry-auditor`: revisione in sola lettura di mesh e meccanismi; non fa parte di ECC. Skill locali `morphix-next`, `morphix-verify`, `morphix-checkpoint` integrano processo e persistenza. Non invocare agenti di pagamento, marketing o infrastruttura cloud per questo progetto personale. Non usare nomi di skill ipotetici; se non disponibili, registrare il limite e procedere con ciclo locale senza dichiarare delega. Non assegnare a due agenti gli stessi file contemporaneamente.

## 3. Sequenza di sviluppo e gate
`STATE.json` identifica un solo ticket attivo; `BACKLOG.csv` è il registro completo. Prima leggere `PIANO_OPERATIVO.md`, poi filtrare tabelle CSV per quel ticket e i suoi ID K*/T-*. Il comando `python scripts/ticket_context.py [ID]` restituisce solo il ticket, i suoi passaggi, il protocollo e la scheda; senza ID usa il checkpoint. La scheda V7 definisce input, 5 passaggi, output, accettazione e blocchi. Se manca un contratto di parametro, definirlo e testarlo prima del codice; non introdurre una seconda API senza migrazione. Scegliere un ticket aperto in ordine di dipendenza. Nessun gate avanza solo perché è presente un prototipo V8.

- Pianificazione: riproduzione, decisione minima, fixture, strategia rollback e prestazioni. Registro ADR per cambi di kernel o schema; misurare precisione e tempi.
- Implementazione: test negativo prima o insieme al fix; codice piccolo, tipizzato dove utile, errori espliciti. Nessuna funzione finta; non eliminare test esistenti.
- Revisione: agente differente se disponibile, limitata a diff e requisiti; findings con riproduzione, priorità e file. Correggere CRITICAL/HIGH pertinenti. Analisi di import ostili, risorse e sicurezza in locale.
- Verifica: `python verifica.py`, `python scripts/verify_development.py`, `node --check app/web/app.js`, test specifici; i protocolli T-* richiedono prove aggiuntive. Test fisici, slicer, GPU e compatibilità piattaforme vanno registrati separatamente come NOT_RUN/BLOCKED se assenti.
- Uscita: evidenza immutabile o log con data/ambiente/hash, documento, regressioni, esito; ticket in revisione prima di approvazione, gate solo se tutti i criteri e approvazione esplicita. Non cancellare problemi conosciuti. Se bloccato mantenere il ticket, non aggirare il gate.

## 4. Stato persistente e contesto
`STATE.json` è un checkpoint breve, portabile e non contiene transcript. Il hook SessionStart in `.claude/hooks/session-start.cjs` legge solo quel file (max 12 KB) e restituisce al client un contesto limitato; nessuna scrittura, chiamata di rete o auto-installazione. Funziona anche a seguito di resume/compact, se il client carica il hook. Fallback: leggere STATE.json direttamente. Prima di /compact o di concludere, eseguire la skill di checkpoint: stato, file interessati, risultati veri, ostacolo, prossimo passo; registrare le prove in SESSION_LOG e backlog. Non ricaricare il PDF intero, né tutti gli agenti: cercare l'ID, leggere la scheda, acquisire solo file pertinenti. Non promettere risparmio quantitativo di token senza benchmark. Le sessioni ECC gestite dal plugin possono conservare dati propri: controllare impostazioni e non inserire dati sensibili; il checkpoint MORPHIX è indipendente dalla loro disponibilità.

## 5. Configurazioni, prove e manutenzione
`settings.json` usa le chiavi documentate `enabledPlugins`, `extraKnownMarketplaces`, `env`, `hooks`. Il test locale controlla struttura, riferimenti, nomi delle skill/agent, hook effettivamente eseguito con fixture valide/invalide e tracciabilità. Non valida il runtime Claude Code assente; non sostituisce `/doctor`. Non aggiungere permessi wildcard, comandi distruttivi, MCP remoti o auto-update. Il workflow CI esegue suite locale su Linux quando il repository sarà pubblicato/attivato su GitHub; non è un CI già eseguito. Le informazioni di versioni, limiti e risultati della consegna sono nei log VERIFICA_V*.txt (V14 per la consegna corrente). Prima di nuova consegna, rigenerare `MANIFEST.sha256`, testare archivio unico includendo dotfiles. Non distribuire zip separati.

## 6. Fonti ufficiali consultate
- https://github.com/affaan-m/ECC — installazione nativa, compatibilità e workflow.
- https://github.com/affaan-m/ECC/blob/main/.claude-plugin/marketplace.json — identificatore e manifest.
- https://github.com/affaan-m/ECC/blob/main/rules/common/agents.md — agenti e routing.
- https://github.com/affaan-m/ECC/blob/main/skills/tdd-workflow/SKILL.md
- https://github.com/affaan-m/ECC/blob/main/skills/verification-loop/SKILL.md
- https://github.com/affaan-m/ECC/blob/main/skills/strategic-compact/SKILL.md
- https://github.com/affaan-m/ECC/blob/main/hooks/README.md — profili e cap del contesto.
- https://code.claude.com/docs/en/settings — scope e fiducia.
- https://code.claude.com/docs/en/hooks — SessionStart e additionalContext.
- https://code.claude.com/docs/en/memory — istruzioni e memoria.

## 7. Miglioramento continuo (V10)
Il processo `INNOVATION.md` e il registro `IDEAS.csv` aggiungono la valutazione proattiva delle proposte, senza modificare i requisiti approvati. La skill locale `morphix-ideas` è la quarta skill MORPHIX; la configurazione ECC nativa rimane invariata. Applicare la regola durante pianificazione e revisione, consultando soltanto le proposte pertinenti. Prima di integrare un'idea ottenere approvazione esplicita, definire i test e aggiornare il backlog. I ticket e i gate esistenti restano vincolanti; il numero corrente è nel registro.

## V11 — Estensioni approvate per pianificazione
Le 15 proposte iniziali sono integrate nei 75 ticket; `IDEAS_IMPLEMENTATION.csv` mappa i prerequisiti. Il contesto compatto include queste dipendenze, senza leggere il PDF integrale. Non modificare il checkpoint per anticipare nuove funzioni; G0-01 invariato. ECC propone ulteriori idee tramite il registro, non le attiva senza approvazione.


## V12 — Audit di ingresso e ampliamento
Usare la quinta skill morphix-audit e il comando `python scripts/audit_project.py --run-tests`; l’audit scrive report locali, non modifica stato dei gate. I protocolli specifici devono essere eseguiti individualmente, anche quando la suite generale è verde. Leggere P01–P38 solo quando pertinenti. Verificare le dipendenze; consolidare le nuove richieste in moduli esistenti e non duplicare il kernel. G0-01 rimane il primo ticket. Nuove idee continuano a seguire INNOVATION.md.

## V13 — Procedural Engine
Il contratto canonico è `docs/specifiche_esecutive/PROCEDURAL_ENGINE.md`. Prima di ogni ticket R confrontare le funzioni esistenti e riutilizzarle; licenze, ricette versionate, seed, parametri, socket, revisione e prove separate obbligatori. ECC non sostituisce validazione e collaudo.

## V14 — Registro derivato e audit
MASTER_INDEX.md definisce la precedenza delle fonti. Usare registry/dashboard per cercare, non per modificare stati. Il mapping parziale è manuale, il controllo percorsi/simboli è automatico; il report non deduce la semantica del codice. `scripts/build_registry.py --check` verifica la freschezza; rigenerare dopo aggiornamenti a CSV, checkpoint, mappa o simboli. Il ticket_context include evidenze candidate. ADR e Known Issues persistono, release checklist resta aperta. Le dipendenze osservate non sono un lock multipiattaforma. Il master PDF storico è immutato.

## V15 — Dominio 3D
Il routing specialistico di SPECIALIZED_AGENTS.md e AGENT_ROUTING.json è vincolante. Integratore unico, PLAN specialistico prima del codice, REVIEW specialistico dopo prove, QA indipendente dove disponibile. Ricerca di strumenti e skill pertinenti secondo procedura e nessun download automatico. Registrare NOT_RUN per runtime non disponibile. Non modificare gate, backlog o criteri di accettazione in base alla sola opinione di un agente.

## V16 — Modalità di consegna documentale
Il mandato alla radice chiarisce la separazione fra preparazione del pacchetto e futura esecuzione. La guida dei ticket è una vista documentale derivata dalla V15; non modificarla per aggiornare lo stato di lavoro. Il ricevente usa i registri canonici, completa il rapporto con evidenze reali e segue i passaggi di verifica solo durante lo sviluppo autorizzato. Non richiedere all’utente di avviare il prototipo prima della consegna. I comandi storici restano istruzioni operative, non attività svolte nella V16.
