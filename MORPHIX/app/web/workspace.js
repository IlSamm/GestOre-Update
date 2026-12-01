'use strict';
/* MORPHIX workspace extension (G1 + G5-05 UI).
   Loaded after app.js and reuses its globals (p, change, renderUI, setMeshes,
   status, field, draw, revision, model, busy, generated...).
   Adds: procedural generators driven by the server catalog, cancellable jobs
   with phase feedback, geometric checks panel, export gate, local project
   store with revisions, 2 s autosave and recovery. No simulated results. */
let catalog = [], job = null, project = null, autosaveTimer = null, saveState = 'Nuovo progetto';
const baseRender = renderUI, baseUpdate = updateButtons, baseGenerate = generate, baseChange = change;
const isRecipe = () => p.mode === 'recipe' && catalog.some(r => r.id === p.recipe);
const recipeOf = () => catalog.find(r => r.id === p.recipe);

async function api(path, data) {
  const r = await fetch(path, data === undefined ? {} : {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify(data)});
  const kind = r.headers.get('Content-Type') || '';
  const body = kind.includes('json') ? await r.json() : await r.blob();
  if (!r.ok) { const e = Error(body.error || 'Errore'); e.code = r.status; e.conflict = !!body.conflict; throw e; }
  return body;
}

/* ------------------------------------------------------------ catalog ---- */
async function loadCatalog() {
  try { catalog = await api('/api/recipes'); } catch (e) { status('Catalogo generatori non disponibile: ' + e.message, true); return; }
  const rail = document.querySelector('.rail'), bottom = rail.querySelector('.railbottom');
  const title = document.createElement('span'); title.textContent = 'GENERATORI'; rail.insertBefore(title, bottom);
  const icons = {Art: '❖', Engineering: '⚙', Utility: '▣', Mechanism: '⟲', 'Pattern & Lattice': '⌗', Terrain: '⛰'};
  for (const r of catalog) {
    const b = document.createElement('button'); b.dataset.recipe = r.id; b.title = r.summary;
    b.append(document.createTextNode((icons[r.category] || '◇') + ' '));
    const s = document.createElement('span'); s.textContent = r.title; b.append(s);
    b.onclick = () => change(() => { p.mode = 'recipe'; p.recipe = r.id; p.rparams = Object.fromEntries(r.params.map(x => [x.key, x.default])); }, true);
    rail.insertBefore(b, bottom);
  }
  renderUI();
}

/* ------------------------------------------------------------- render ---- */
renderUI = function () {
  document.querySelectorAll('[data-recipe]').forEach(b => b.classList.toggle('active', p.mode === 'recipe' && b.dataset.recipe === p.recipe));
  if (!isRecipe()) { if (p.mode === 'recipe') p.mode = 'image'; baseRender(); renderChecks(); return; }
  const r = recipeOf();
  $('images').hidden = true; $('palettePanel').hidden = true;
  $('heading').textContent = r.summary; $('modeName').textContent = r.category.toUpperCase(); $('panelTitle').textContent = r.title; $('name').value = p.name;
  document.querySelectorAll('[data-mode]').forEach(b => b.classList.remove('active'));
  const q = $('parameters'); q.replaceChildren();
  for (const x of r.params) {
    const label = x.label + (x.unit ? ` (${x.unit})` : ''), val = p.rparams[x.key] ?? x.default;
    const set = v => change(() => { p.rparams[x.key] = v; });
    if (x.kind === 'choice') field(q, x.key, label, val, 'select', 0, 0, 0, set, x.choices);
    else if (x.kind === 'bool') field(q, x.key, label, val, 'checkbox', 0, 0, 0, set);
    else if (x.kind === 'color') field(q, x.key, label, val, 'color', 0, 0, 0, set);
    else field(q, x.key, label, val, 'number', x.min, x.max, x.step, v => set(x.kind === 'number' ? v : Math.round(v)));
  }
  const seed = r.params.find(x => x.kind === 'seed');
  if (seed) {
    const b = document.createElement('button'); b.textContent = '⟳ Nuovo seed'; b.type = 'button';
    b.onclick = () => change(() => { p.rparams[seed.key] = Math.floor(Math.random() * 2 ** 31); }, true);
    q.append(b);
  }
  renderChecks(); updateButtons();
};

function renderChecks() {
  let box = $('checks');
  if (!box) {
    const sec = document.createElement('section'); sec.innerHTML = '<div class="sectiontitle">Controlli geometrici</div><div id="checks" class="checks" aria-live="polite"></div>';
    $('parts').closest('section').after(sec); box = $('checks');
  }
  box.replaceChildren();
  const res = model && model.checks !== undefined ? model : null;
  if (!res) { box.textContent = isRecipe() ? 'Genera per misurare il modello.' : 'Controlli strutturali eseguiti dal motore Studio.'; return; }
  const row = (ok, name, value) => { const d = document.createElement('div'); d.className = 'check ' + (ok ? 'ok' : 'ko');
    d.textContent = (ok ? '✓ ' : '✕ ') + name + (value !== undefined ? ' — ' + value : ''); box.append(d); };
  for (const part of res.parts) row(part.approved, part.part, `${part.volume_mm3.toFixed(1)} mm³ · ${part.triangles.toLocaleString('it-IT')} tri` + (part.issues.length ? ' · ' + part.issues.join('; ') : ''));
  for (const c of res.checks) row(c.ok, c.name, `${c.value} (atteso ${c.threshold})`);
  for (const w of res.warnings || []) { const d = document.createElement('div'); d.className = 'check warn'; d.textContent = '⚠ ' + w; box.append(d); }
  const t = document.createElement('div'); t.className = 'check muted';
  t.textContent = 'Tempi: ' + (res.phases || []).map(ph => `${ph.name} ${ph.ms} ms`).join(' · '); box.append(t);
}

updateButtons = function () {
  baseUpdate();
  if (isRecipe()) $('generate').disabled = busy;
  if (model && model.approved === false) for (const k of ['stl', 'three', 'partsZip']) $(k).disabled = true;
  const c = $('cancelJob'); if (c) c.hidden = !job;
  if (!busy) $('state').textContent = saveState + ' · ' + $('state').textContent;
};

/* --------------------------------------------------------------- jobs ---- */
generate = async function () {
  if (!isRecipe()) return baseGenerate();
  if (busy) return;
  busy = true; const rev = revision; updateButtons();
  try {
    job = await api('/api/jobs', {recipe: p.recipe, params: p.rparams}); updateButtons();
    let j = job;
    while (['queued', 'running', 'cancelling'].includes(j.state)) {
      status(j.state === 'cancelling' ? 'Annullamento in corso…' : `Elaborazione: ${j.phase || 'in coda'}… (Esc per annullare)`);
      await new Promise(ok => setTimeout(ok, 150)); j = await api('/api/jobs/' + job.id);
    }
    if (j.state === 'cancelled') { status('Generazione annullata. Ultimo modello valido conservato.'); return; }
    if (j.state === 'failed') throw Error(j.error);
    if (rev !== revision) { status('Risultato superato: parametri cambiati durante il calcolo. Rigenera.'); return; }
    model = {...j.result, phases: j.phases}; generated = rev; activePart = -1; exploded = false;
    setMeshes(model.meshes); $('empty').hidden = true; $('composition').hidden = true;
    $('metrics').textContent = model.stats.dimensions.join(' × ') + ' mm · ' + model.stats.triangles.toLocaleString('it-IT') + ' triangoli';
    const parts = $('parts'); parts.replaceChildren();
    model.meshes.forEach((m, i) => { const b = document.createElement('button'), s = document.createElement('span'); s.className = 'swatch'; s.style.background = m.color;
      b.append(s, document.createTextNode(m.name)); b.onclick = () => { activePart = activePart === i ? -1 : i; Array.from(parts.children).forEach((x, k) => x.classList.toggle('active', k === activePart)); draw(); }; parts.append(b); });
    renderChecks();
    status(model.approved ? `Controlli superati · ${model.stats.total_ms} ms · export disponibile` : 'Controlli NON superati: export bloccato. Vedi pannello Controlli.', !model.approved);
  } catch (e) { status(e.message, true); generated = -1; }
  finally { busy = false; job = null; updateButtons(); }
};
$('generate').onclick = () => generate();
$('sample').onclick = async () => {
  if (isRecipe()) return generate();
  try { const b = await (await fetch('studio-sample.png')).blob(); await addFiles([new File([b], 'studio-sample.png')]); generate(); } catch (e) { status(e.message, true); }
};

async function cancelJob() { if (!job) return; try { await api(`/api/jobs/${job.id}/cancel`, {}); status('Annullamento richiesto…'); } catch (e) { status(e.message, true); } }
{
  const c = document.createElement('button'); c.id = 'cancelJob'; c.textContent = 'Annulla'; c.hidden = true; c.onclick = cancelJob;
  $('generate').before(c);
}
document.addEventListener('keydown', e => {
  const mod = e.ctrlKey || e.metaKey, tag = (e.target.tagName || '').toLowerCase(), typing = ['input', 'select', 'textarea'].includes(tag);
  if (e.key === 'Escape' && job) { e.preventDefault(); cancelJob(); }
  else if (mod && e.key.toLowerCase() === 's') { e.preventDefault(); saveProject(); }
  else if (mod && e.key.toLowerCase() === 'z' && !typing) { e.preventDefault(); (e.shiftKey ? $('redo') : $('undo')).click(); }
  else if (mod && e.key === 'Enter') { e.preventDefault(); generate(); }
});

/* ------------------------------------------------------------ project ---- */
function uiState() { const s = structuredClone(p); s.assets = s.assets.map(({data, ...rest}) => rest); return s; }
function toDocument() {
  const doc = structuredClone(project.document); doc.name = p.name || 'Progetto senza titolo';
  doc.assets = p.assets.filter(a => a.asset).map(a => a.asset);
  doc.operations = doc.operations.filter(o => o.id !== 'ui-state');
  doc.operations.push({id: 'ui-state', type: isRecipe() ? 'recipe.' + p.recipe : 'studio.' + p.mode, inputIds: doc.assets.map(a => a.id), params: uiState(), version: 1});
  return doc;
}
async function uploadAssets() {
  for (const a of p.assets) {
    if (a.asset) continue;
    const mime = (a.data.match(/^data:([^;]+);/) || [])[1] || 'application/octet-stream';
    a.asset = await api(`/api/projects/${project.document.id}/assets`, {data: a.data, mime, width: 1, height: 1});
  }
}
async function saveProject() {
  clearTimeout(autosaveTimer);
  try {
    if (!project) project = {document: await api('/api/projects', {name: p.name || 'Progetto senza titolo'})};
    await uploadAssets();
    project.document = await api(`/api/projects/${project.document.id}/commit`, {document: toDocument(), expectedRevision: project.document.revision});
    saveState = `Salvato · rev ${project.document.revision}`; status('Progetto salvato in modo atomico (revisione ' + project.document.revision + ').');
  } catch (e) {
    saveState = 'Errore di salvataggio';
    status(e.conflict ? 'Conflitto: il progetto è stato modificato altrove. Riapri per non perdere dati.' : e.message + ' · ultima revisione salvata conservata', true);
  } finally { updateButtons(); }
}
function scheduleAutosave() {
  clearTimeout(autosaveTimer);
  if (!project) { saveState = 'Non salvato'; return; }
  saveState = 'Modifiche non salvate';
  autosaveTimer = setTimeout(async () => {
    try { await uploadAssets(); await api(`/api/projects/${project.document.id}/autosave`, {document: toDocument(), baseRevision: project.document.revision}); saveState = 'Bozza salvata'; }
    catch (e) { saveState = 'Bozza non salvata: ' + e.message; } finally { updateButtons(); }
  }, 2000);
}
change = function (fn, render = false) { baseChange(fn, render); scheduleAutosave(); updateButtons(); };

async function readAsset(pid, meta) {
  const blob = await api(`/api/projects/${pid}/assets/${meta.asset.sha256}`);
  return new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(r.result.replace(/^data:[^;]*;/, `data:${meta.asset.mime};`)); r.onerror = no; r.readAsDataURL(blob); });
}
async function openProject(pid) {
  const {document: doc, state} = await api('/api/projects/' + pid);
  let source = doc, draft = false;
  if (state.draft && !state.draft.damaged && confirm('Esiste una bozza salvata automaticamente dopo l’ultima revisione. Ripristinarla?')) {
    source = await api(`/api/projects/${pid}/draft`); draft = true;
  }
  const op = source.operations.find(o => o.id === 'ui-state'), ui = op ? op.params : {};
  const assets = [];
  for (const meta of ui.assets || []) if (meta.asset) assets.push({...meta, data: await readAsset(pid, meta)});
  project = {document: doc}; history = []; future = [];
  p = {...structuredClone(defaults), ...ui, assets, name: source.name};
  selected = -1; revision++; model = null; generated = -1;
  saveState = draft ? 'Bozza ripristinata, non salvata' : `Salvato · rev ${doc.revision}` + (state.recovered ? ' (recuperato)' : '');
  renderUI(); setMeshes([]); $('empty').hidden = false;
  status(state.recovered ? `Manifest danneggiato: recuperata la revisione ${state.recoveredRevision}.` : 'Progetto aperto. Genera per ricostruire le geometrie.');
}

function projectDialog() {
  let d = $('projectDialog');
  if (!d) {
    d = document.createElement('dialog'); d.id = 'projectDialog'; d.className = 'dialog'; d.setAttribute('aria-labelledby', 'projectDialogTitle');
    d.innerHTML = '<h2 id="projectDialogTitle">Progetti locali</h2><div id="projectList" class="plist"></div><div class="actions"><button id="importFile">Importa file…</button><button id="closeDialog">Chiudi</button></div>';
    document.body.append(d); $('closeDialog').onclick = () => d.close(); $('importFile').onclick = () => { d.close(); $('projectFile').click(); };
  }
  const list = $('projectList'); list.textContent = 'Caricamento…'; d.showModal();
  api('/api/projects').then(items => {
    list.replaceChildren();
    if (!items.length) list.textContent = 'Nessun progetto salvato. Usa Salva (Ctrl/Cmd+S) per crearne uno.';
    for (const it of items) {
      const b = document.createElement('button'); b.className = 'pitem';
      b.textContent = `${it.name} · rev ${it.revision ?? '?'}` + (it.hasDraft ? ' · bozza' : '') + (it.damaged ? ' · danneggiato' : '');
      b.onclick = async () => { d.close(); try { await openProject(it.id); } catch (e) { status(e.message, true); } };
      list.append(b);
    }
  }).catch(e => { list.textContent = e.message; });
}
$('save').onclick = saveProject;
$('open').onclick = projectDialog;
$('projectFile').accept = '.json,.morphix';
const baseImport = $('projectFile').onchange;
$('projectFile').onchange = async () => {
  const f = $('projectFile').files[0];
  if (f && /\.morphix$/i.test(f.name)) {
    try {
      const data = await new Promise((ok, no) => { const r = new FileReader(); r.onload = () => ok(r.result); r.onerror = no; r.readAsDataURL(f); });
      const doc = await api('/api/projects/import', {data}); await openProject(doc.id);
    } catch (e) { status(e.message, true); } finally { $('projectFile').value = ''; }
    return;
  }
  project = null; saveState = 'Importato, non salvato'; return baseImport();
};

/* -------------------------------------------------------- print bed ---- */
async function setupPlate() {
  let list = [];
  try { list = await api('/api/printers'); } catch (e) { return; }
  const box = document.querySelector('.export'), row = document.createElement('div'); row.className = 'platerow';
  const sel = document.createElement('select'); sel.id = 'printer'; sel.setAttribute('aria-label', 'Profilo stampante');
  for (const x of list) { const o = document.createElement('option'); o.value = x.id; o.textContent = `${x.name} · ${x.width}×${x.depth}×${x.height}`; sel.append(o); }
  try { const saved = localStorage.getItem('morphix.printer'); if (saved && list.some(x => x.id === saved)) sel.value = saved; } catch (e) {}
  sel.onchange = () => { try { localStorage.setItem('morphix.printer', sel.value); } catch (e) {} };
  const b = document.createElement('button'); b.id = 'plateBtn'; b.textContent = 'Piatto 3MF'; b.disabled = true;
  b.title = 'Dispone le parti approvate sul piatto del profilo scelto (slicer non eseguito)';
  b.onclick = async () => {
    if (!model || !model.id || generated !== revision) return;
    const rev = revision, token = model.id;
    try {
      const res = await api('/api/plate', {id: token, printer: sel.value});
      const blob = await api('/api/export', {id: res.id, format: 'plate'});
      if (rev !== revision || model.id !== token) { status('Piatto annullato: revisione cambiata.', true); return; }
      download(blob, (p.name || 'morphix').replace(/[^\w -]/g, '_') + '_piatto.' + res.format);
      const r = res.report, n = r.plates.reduce((k, pl) => k + pl.length, 0);
      model.plate = r; renderChecks();
      status(`${r.printer}: ${n} parti su ${r.plates.length} piatt${r.plates.length > 1 ? 'i' : 'o'}` + (r.unplaced.length ? ` · ${r.unplaced.length} fuori volume` : '') + ' · slicing da verificare in Bambu Studio', !!r.unplaced.length);
    } catch (e) { status(e.message, true); }
  };
  row.append(sel, b); box.querySelector('div').after(row);
}
const baseUpdate2 = updateButtons;
updateButtons = function () { baseUpdate2(); const b = $('plateBtn'); if (b) b.disabled = !(model && model.approved && model.checks !== undefined && generated === revision && !busy); };
const baseChecks = renderChecks;
renderChecks = function () {
  baseChecks();
  if (!model || !model.plate) return;
  const r = model.plate, d = document.createElement('div'); d.className = 'check ' + (r.unplaced.length ? 'ko' : 'ok');
  d.textContent = `Piatto ${r.printer}: ` + r.plates.map((pl, i) => `#${i + 1} ` + pl.map(q => `${q.part} @(${q.x.toFixed(0)}, ${q.y.toFixed(0)})${q.rotation_deg ? ' ↻90°' : ''}`).join(', ')).join(' · ')
    + (r.unplaced.length ? ' · fuori volume: ' + r.unplaced.map(u => u.part).join(', ') : '');
  $('checks').append(d);
};

loadCatalog();
setupPlate();
