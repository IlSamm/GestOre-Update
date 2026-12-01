# Dipendenze e riproducibilità

Fonti attuali: `requirements-dev.txt`, `app/requirements*.txt`, `legacy_clicker/requirements*.txt`. I vincoli esistenti restano invariati. `DEPENDENCIES.observed.json` è una fotografia dell'ambiente di verifica V14, **non un lock installabile né una garanzia di compatibilità**.

G0-01/P31: creare ambienti puliti Python supportati su macOS arm64 e Windows x64 (Linux CI separato); risolvere anche dipendenze transitive, controllare wheel/architettura e licenze, registrare hash e versioni; rieseguire suite e fixture. Solo dopo produrre lock per target e verificare installazione da zero, senza upgrade impliciti. Python/Node/ECC e kernel richiedono registrazione versioni effettive. Non congelare il kernel prima della scelta G0. Non eseguire installazioni globali o bypass permessi. Le prove locali V14 non sostituiscono la matrice multipiattaforma.
