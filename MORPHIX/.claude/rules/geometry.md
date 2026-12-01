---
paths:
  - "app/forma/**/*.py"
  - "app/tests/**/*.py"
---
# Controlli specifici per geometria
- Separare sorgente parametrica, mesh di visualizzazione e tessellazione finale; preservare quote e revisione. Verificare precisione cordale e volumetrica separatamente.
- Testare contatti per vertice/spigolo, fori, gusci, orientamento, triangoli degeneri, float32 e input non finiti. La topologia strutturale non equivale a controllo di auto-intersezione.
- Per il 3MF distinguere il profilo core supportato da import/export generale. Controllare unità, componenti, colori, risorse, riferimenti e byte riletti. Registrare i controlli non disponibili.
- Prima di introdurre un kernel: adapter, casi analitici, benchmark, ADR e regressioni del backend di riferimento. Nessun fallback geometrico silenzioso.
