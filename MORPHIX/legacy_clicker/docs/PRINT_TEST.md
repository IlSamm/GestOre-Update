# Protocollo di stampa — Clicker 001

NON ESEGUITO: questa scheda è per il collaudo con Bambu X2D. Lo switch MX generico è un'ipotesi dimensionale, non una specifica certificata.

1. Scegliere e registrare marca/modello switch. Misurare corpo, clip, spessore piastra previsto, stelo, pin e corsa con calibro; annotare datasheet. Confrontare cavità (16,8 + 2×t mm), foro piastra (14 + 2×t mm), spessore piastra 1,5 mm e croce (4,1 × 1,25 mm + 2×t sulle dimensioni), profondità 3,7 mm.
2. Generare più basi/pulsanti con t = 0,10 / 0,15 / 0,20 / 0,25 mm. Aprire 3MF in Bambu Studio, verificare unità, parti, materiali; annotare versione slicer. In alternativa aprire STL. Sistemare orientamento e supporti in base all'anteprima slice; verificare che non ostruiscano clip/croce. Non presumere print-in-place o assenza di supporti.
3. Stampare un campione con PLA, ugello 0,4 mm, layer 0,2 mm come punto di partenza, documentando profilo e condizioni. Non forzare lo switch: controllare ritenzione, gioco e interferenze. Verificare che il pulsante raggiunga e ritorni dalla corsa prevista.
4. Misurare le quote reali, fotografare pezzi e montaggio, annotare 1000 pressioni senza cedimenti per il campione scelto. Valutare separatamente la resistenza dell'asola. Se fallisce, aggiornare profilo parametrico e ripetere.

| Campione | Tolleranza | Materiale | Slicer | Fit base | Fit cap | Pressioni | Esito |
|---|---|---|---|---|---|---|---|
| 01 | 0,10 | | | | | | |
| 02 | 0,15 | | | | | | |
| 03 | 0,20 | | | | | | |
| 04 | 0,25 | | | | | | |

Piccoli componenti e magneti (futuri) non sono giocattoli certificati; valutare sicurezza e conformità prima di vendere.
