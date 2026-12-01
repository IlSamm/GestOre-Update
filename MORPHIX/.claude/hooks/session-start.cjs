'use strict';
// Read-only project checkpoint. No transcript, global state, network or shell.
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '../..');
function clean(v, limit) {
  if (typeof v !== 'string') throw new Error('field must be a string');
  return v.replace(/[\u0000-\u001f\u007f]/g, ' ').slice(0, limit);
}
function context() {
  const file = path.join(root, 'docs/development/STATE.json');
  if (fs.statSync(file).size > 12000) throw new Error('oversize checkpoint');
  const s = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (s.schemaVersion !== 1 || !/^G(?:10|[0-9])-\d{2}$/.test(s.activeTicket) || !['OPEN','IN_PROGRESS','BLOCKED','READY_FOR_REVIEW'].includes(s.status)) throw new Error('invalid checkpoint');
  return [
    'MORPHIX: checkpoint locale, da verificare contro backlog e codice; non è una prova di completamento.',
    `Ticket: ${s.activeTicket} | ${s.status}.`,
    `Ultimo risultato: ${clean(s.lastResult, 400)}`,
    `Prossimo passo: ${clean(s.nextAction, 500)}`,
    `Blocco: ${clean(s.blocker, 300)}`,
    `Evidenza: ${clean(s.evidence, 240)}`,
    'Leggi STATE.json e la scheda del ticket; usa /morphix-next. Nessun gate si chiude da questo hook.'
  ].join('\n');
}
let output;
try { output = context(); }
catch { output = 'MORPHIX: checkpoint assente o non valido. Leggere docs/development/STATE.json, PIANO_OPERATIVO.md e BACKLOG.csv; non assumere PASS.'; }
process.stdout.write(JSON.stringify({hookSpecificOutput:{hookEventName:'SessionStart',additionalContext:output}})+'\n');
