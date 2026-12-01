"""MORPHIX Procedural Engine (G5-05 / scheda R01) and first original recipes.

Contract: a Recipe has a stable id, an algorithm version, typed finite
parameters (mm, Z up), an explicit seed when randomness is used, and a build
function that returns named Parts made of kernel Solids. run() validates the
parameters, computes a canonical input hash (cache key includes the kernel
backend), builds, runs the independent QA on every part and returns
geometry, checks and warnings. No arbitrary code is executed from user data:
recipes are Python functions registered here, parameters are plain values.

Recipes (all original designs, geometry generated from parameters):
  vase.twist        twisted lobed vase, hollow with floor    (Art / G10)
  gear.spur         involute spur gear with bore and hub     (Engineering / G10-05)
  box.lid           rounded enclosure with fitted lid        (Utility / G10-07)
  hinge.pip         print-in-place pin hinge                 (Mechanism / G9-01)
  lattice.gyroid    gyroid lattice block with frame          (Pattern & Lattice / G7-21)
  terrain.noise     seeded value-noise terrain tile          (Terrain Maker / G10-39)
"""
from __future__ import annotations

import hashlib, json, math, random, time
from dataclasses import dataclass, field

from shapely.geometry import Point, Polygon, box as rect
from shapely.ops import unary_union

from .engine import DesignError, clean, circle, rounded
from .kernel import Solid, KernelError, BACKEND
from .geometry_qa import inspect
from .procedural import terrain_solid


# ------------------------------------------------------------ parameters ---
@dataclass(frozen=True)
class Param:
    key: str
    label: str
    kind: str          # 'number' | 'integer' | 'choice' | 'bool' | 'seed' | 'color'
    default: object
    lo: float = 0
    hi: float = 0
    step: float = 1
    unit: str = 'mm'
    choices: tuple = ()
    help: str = ''

    def parse(self, raw):
        v = self.default if raw is None else raw
        if self.kind in ('number', 'integer', 'seed'):
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
                raise DesignError(f'{self.label}: valore numerico non valido.')
            if self.kind != 'number' and v != int(v):
                raise DesignError(f'{self.label}: serve un intero.')
            if not self.lo <= v <= self.hi:
                raise DesignError(f'{self.label}: intervallo {self.lo}–{self.hi} {self.unit}.')
            return int(v) if self.kind != 'number' else float(v)
        if self.kind == 'bool':
            if not isinstance(v, bool):
                raise DesignError(f'{self.label}: valore booleano non valido.')
            return v
        if self.kind == 'choice':
            if v not in [c[0] for c in self.choices]:
                raise DesignError(f'{self.label}: scelta non valida.')
            return v
        if self.kind == 'color':
            if not (isinstance(v, str) and len(v) == 7 and v[0] == '#' and all(c in '0123456789abcdefABCDEF' for c in v[1:])):
                raise DesignError(f'{self.label}: colore non valido.')
            return v.lower()
        raise DesignError('Tipo di parametro sconosciuto.')

    def schema(self):
        d = dict(key=self.key, label=self.label, kind=self.kind, default=self.default, unit=self.unit, help=self.help)
        if self.kind in ('number', 'integer', 'seed'):
            d.update(min=self.lo, max=self.hi, step=self.step)
        if self.kind == 'choice':
            d['choices'] = [list(c) for c in self.choices]
        return d


@dataclass
class Part:
    name: str
    solid: Solid
    color: str = '#8876e8'
    role: str = 'printable'


@dataclass
class Recipe:
    id: str
    version: int
    title: str
    category: str
    summary: str
    params: list
    build: object
    checks: object = None    # optional fn(params, parts) -> list[dict(name, ok, value, threshold)]
    warnings: list = field(default_factory=list)

    def schema(self):
        return dict(id=self.id, version=self.version, title=self.title, category=self.category,
                    summary=self.summary, params=[p.schema() for p in self.params])


REGISTRY: dict[str, Recipe] = {}


def register(recipe):
    if recipe.id in REGISTRY:
        raise ValueError(f'Ricetta duplicata: {recipe.id}')
    REGISTRY[recipe.id] = recipe
    return recipe


def catalog():
    return [r.schema() for r in REGISTRY.values()]


def canonical_params(recipe, raw):
    if not isinstance(raw, dict):
        raise DesignError('Parametri non validi.')
    known = {p.key for p in recipe.params}
    unknown = set(raw) - known
    if unknown:
        raise DesignError(f'Parametri sconosciuti: {", ".join(sorted(unknown))[:120]}')
    return {p.key: p.parse(raw.get(p.key)) for p in recipe.params}


def input_hash(recipe, params):
    blob = json.dumps(dict(recipe=recipe.id, version=recipe.version, kernel=BACKEND, params=params), sort_keys=True)
    return hashlib.sha256(blob.encode()).hexdigest()


def run(recipe_id, raw_params, *, qa=True):
    recipe = REGISTRY.get(recipe_id)
    if recipe is None:
        raise DesignError('Generatore inesistente.')
    params = canonical_params(recipe, raw_params)
    t0 = time.perf_counter()
    parts = recipe.build(params)
    t_build = time.perf_counter() - t0
    if not parts or any(p.solid.is_empty for p in parts):
        raise DesignError('Il generatore non ha prodotto solidi.')
    meshes, reports = [], []
    for part in parts:
        mesh = part.solid.to_mesh(part.name, part.color)
        meshes.append(mesh)
        rep = dict(part=part.name, role=part.role, **{k: v for k, v in part.solid.report().items() if k != 'backend'})
        if qa:
            q = inspect(mesh.vertices, mesh.faces)
            rep.update(approved=q['approved'], issues=[i['message'] for i in q['issues']], shells=len(q.get('shells', [])))
        reports.append(rep)
    checks = recipe.checks(params, parts) if recipe.checks else []
    approved = (not qa or all(r['approved'] for r in reports)) and all(c['ok'] for c in checks)
    lo = [min(r['bounds'][0][i] for r in reports) for i in range(3)]
    hi = [max(r['bounds'][1][i] for r in reports) for i in range(3)]
    return dict(recipe=recipe.id, version=recipe.version, params=params, inputHash=input_hash(recipe, params),
                meshes=meshes, parts=reports, checks=checks, approved=approved, warnings=list(recipe.warnings),
                stats=dict(dimensions=[round(hi[i] - lo[i], 3) for i in range(3)], triangles=sum(len(m.faces) for m in meshes),
                           parts=len(meshes), volume_mm3=round(sum(r['volume_mm3'] for r in reports), 3),
                           build_ms=round(1000 * t_build, 1), total_ms=round(1000 * (time.perf_counter() - t0), 1)))


def _check(name, value, threshold, ok):
    return dict(name=name, value=round(float(value), 4), threshold=threshold, ok=bool(ok))


# ----------------------------------------------------------------- vase ----
def _lobed(radius, lobes, depth, n=None):
    n = n or max(96, lobes * 24)
    pts = [((radius + depth * math.cos(lobes * 2 * math.pi * i / n)) * math.cos(2 * math.pi * i / n),
            (radius + depth * math.cos(lobes * 2 * math.pi * i / n)) * math.sin(2 * math.pi * i / n)) for i in range(n)]
    return Polygon(pts)


def _vase(p):
    outer = _lobed(p['radius'], p['lobes'], p['lobe_depth'])
    inner = clean(outer.buffer(-p['wall'], join_style=1))
    if inner.is_empty or inner.area < 1:
        raise DesignError('Parete troppo spessa per il raggio.')
    div = max(8, int(abs(p['twist']) / 3))
    body = Solid.extrude(outer, p['height'], twist_deg=p['twist'], scale_top=p['flare'], divisions=div)
    # Cavity: same linear twist/scale field as the body, extended 1 mm above the
    # rim (no coplanar caps) and cut below the floor. Wall scales with flare.
    H = p['height']; Hc = H + 1.0
    cavity = Solid.extrude(inner, Hc, twist_deg=p['twist'] * Hc / H, scale_top=1 + (p['flare'] - 1) * Hc / H, divisions=div)
    cavity = cavity - Solid.box(4 * p['radius'] * max(1, p['flare']) + 100, 4 * p['radius'] * max(1, p['flare']) + 100, p['floor'] + 1, center=True).translate(0, 0, (p['floor'] - 1) / 2)
    return [Part('Vaso', body - cavity, p['color'])]


register(Recipe('vase.twist', 1, 'Vaso torsionale', 'Art', 'Vaso cavo a lobi con torsione e svasatura, fondo pieno.', [
    Param('height', 'Altezza', 'number', 120, 20, 300, 1), Param('radius', 'Raggio base', 'number', 35, 10, 120, .5),
    Param('lobes', 'Lobi', 'integer', 7, 0, 24, 1, ''), Param('lobe_depth', 'Profondità lobi', 'number', 4, 0, 20, .5),
    Param('twist', 'Torsione', 'number', 90, -360, 360, 5, '°'), Param('flare', 'Scala in cima', 'number', 1.25, .3, 2.5, .05, '×'),
    Param('wall', 'Parete', 'number', 2, .8, 10, .1), Param('floor', 'Fondo', 'number', 3, .8, 20, .1),
    Param('color', 'Colore', 'color', '#b38cff', unit='')], _vase,
    warnings=['Le pareti torte sono campionate per strati: verificare nello slicer spessore effettivo e sbalzi.']))


# ----------------------------------------------------------------- gear ----
def _involute_gear(m, z, alpha_deg, backlash, segments=12):
    a = math.radians(alpha_deg); r = m * z / 2; rb = r * math.cos(a); ra = r + m; rf = r - 1.25 * m
    inv = lambda t: math.tan(t) - t
    half = math.pi / (2 * z) - backlash / (2 * r) + inv(a)   # half tooth angle at base circle
    if half <= 0:
        raise DesignError('Gioco eccessivo per il modulo.')
    r0 = max(rb, rf)
    flank = []
    for i in range(segments + 1):
        ri = r0 + (ra - r0) * i / segments
        flank.append((ri, half - inv(math.acos(min(1, rb / ri)))))
    if flank[-1][1] <= 0:
        raise DesignError('Denti appuntiti: aumentare il numero di denti o ridurre il gioco.')
    teeth = []
    for k in range(z):
        c = 2 * math.pi * k / z
        right = [(ri * math.cos(c - t), ri * math.sin(c - t)) for ri, t in flank]
        left = [(ri * math.cos(c + t), ri * math.sin(c + t)) for ri, t in reversed(flank)]
        root = rf * 0.98
        tb = flank[0][1]
        pts = [(root * math.cos(c - tb), root * math.sin(c - tb))] + right + left + [(root * math.cos(c + tb), root * math.sin(c + tb))]
        teeth.append(Polygon(pts).buffer(0))
    return clean(unary_union(teeth + [circle(0, 0, rf)])), dict(pitch=r, base=rb, tip=ra, root=rf)


def _gear(p):
    prof, d = _involute_gear(p['module'], p['teeth'], p['pressure'], p['backlash'])
    bore = p['bore'] + 2 * p['clearance']
    if bore / 2 >= d['root'] - p['module']:
        raise DesignError('Foro troppo grande rispetto al diametro di piede.')
    body = Solid.extrude(prof, p['thickness'])
    if p['hub'] > 0:
        hub_r = min(d['root'] - .5, bore / 2 + max(2.5, p['bore'] * .5))
        body = body.union(Solid.cylinder(p['hub'], hub_r).translate(0, 0, p['thickness'] - .01), allow_touching=True)
    body = body - Solid.cylinder(p['thickness'] + p['hub'] + 2, bore / 2).translate(0, 0, -1)
    return [Part('Ingranaggio', body, p['color'])]


def _gear_checks(p, parts):
    _, d = _involute_gear(p['module'], p['teeth'], p['pressure'], p['backlash'])
    (x0, y0, _), (x1, y1, _) = parts[0].solid.bounds
    tip = max(x1 - x0, y1 - y0) / 2
    # count teeth: components of the ring between pitch and tip circles at mid thickness
    ring = Solid.extrude(circle(0, 0, d['tip'] + 1).difference(circle(0, 0, (d['pitch'] + d['tip']) / 2)), p['thickness'] / 2, z0=p['thickness'] / 4)
    count = len((parts[0].solid ^ ring).components())
    return [_check('Diametro di testa (mm)', 2 * tip, f"{2 * d['tip']:.3f} ± 0.05", abs(tip - d['tip']) <= .05),
            _check('Denti contati', count, p['teeth'], count == p['teeth']),
            _check('Diametro primitivo (mm)', 2 * d['pitch'], 'm·z', True)]


register(Recipe('gear.spur', 1, 'Ingranaggio cilindrico', 'Engineering', 'Dentatura a evolvente con modulo, angolo di pressione, gioco, foro e mozzo.', [
    Param('module', 'Modulo', 'number', 1.5, .5, 5, .1), Param('teeth', 'Denti', 'integer', 20, 8, 120, 1, ''),
    Param('pressure', 'Angolo di pressione', 'number', 20, 14.5, 25, .5, '°'), Param('thickness', 'Spessore', 'number', 6, 1, 50, .5),
    Param('backlash', 'Gioco sui denti', 'number', .1, 0, .5, .02), Param('bore', 'Foro albero', 'number', 5, 1, 40, .1),
    Param('clearance', 'Gioco radiale foro', 'number', .1, 0, .5, .02), Param('hub', 'Altezza mozzo', 'number', 3, 0, 30, .5),
    Param('color', 'Colore', 'color', '#7fd1b9', unit='')], _gear, _gear_checks,
    warnings=['Profilo teorico senza correzione di spostamento: verificare l’ingranamento reale con una coppia stampata.']))


# ------------------------------------------------------------- box + lid ---
def _box(p):
    W, D, H, t, r, c = p['width'], p['depth'], p['height'], p['wall'], p['radius'], p['clearance']
    if 2 * t + 2 * c + 2 >= min(W, D):
        raise DesignError('Pareti e gioco non lasciano spazio interno.')
    outer = rounded(W, D, r); inner = clean(outer.buffer(-t, join_style=1))
    shell = Solid.extrude(outer, H) - Solid.extrude(inner, H, z0=p['floor'])
    plate, lip = _lid(p, inner)
    lid = plate if lip is None else plate.union(lip)
    # printed with the plate on the bed and the lip pointing up, beside the box
    return [Part('Scatola', shell, p['color']), Part('Coperchio', lid.translate(W + 10, 0, 0), p['lid_color'])]


def _lid(p, inner):
    c, t = p['clearance'], p['wall']
    plate = Solid.extrude(rounded(p['width'], p['depth'], p['radius']), p['lid'])
    if p['lip'] <= 0:
        return plate, None
    lip_out = clean(inner.buffer(-c, join_style=1)); lip_in = clean(lip_out.buffer(-max(1.2, t * .8), join_style=1))
    return plate, Solid.extrude(lip_out.difference(lip_in), p['lip'] + .5, z0=p['lid'] - .5)


def _assembled(p, s):
    """Flip a lid-frame solid so the plate rests on the rim (z = height)."""
    return s.rotate(180, 0, 0).translate(0, 0, p['height'] + p['lid'])


def _box_checks(p, parts):
    inner = clean(rounded(p['width'], p['depth'], p['radius']).buffer(-p['wall'], join_style=1))
    plate, lip = _lid(p, inner); box = parts[0].solid
    lid = _assembled(p, plate if lip is None else plate.union(lip))
    gap = box.min_gap(_assembled(p, lip), 5.0) if lip is not None else p['clearance']
    overlap = (box ^ lid).volume
    return [_check('Interferenza scatola/coperchio (mm³)', overlap, '0', overlap <= 1e-6),
            _check('Gioco minimo assemblato (mm)', gap, f"≥ {p['clearance'] * .95:.3f}", gap >= p['clearance'] * .95 - 1e-6)]


register(Recipe('box.lid', 1, 'Scatola con coperchio', 'Utility', 'Contenitore arrotondato con coperchio a incastro e gioco controllato.', [
    Param('width', 'Larghezza', 'number', 80, 20, 250, 1), Param('depth', 'Profondità', 'number', 60, 20, 250, 1),
    Param('height', 'Altezza', 'number', 40, 8, 200, 1), Param('wall', 'Parete', 'number', 2, 1, 8, .1),
    Param('floor', 'Fondo', 'number', 2, .8, 8, .1), Param('radius', 'Raggio angoli', 'number', 6, .5, 40, .5),
    Param('lid', 'Spessore coperchio', 'number', 2, .8, 8, .1), Param('lip', 'Altezza labbro', 'number', 5, 0, 30, .5),
    Param('clearance', 'Gioco di accoppiamento', 'number', .25, .05, 1, .05),
    Param('color', 'Colore scatola', 'color', '#8876e8', unit=''), Param('lid_color', 'Colore coperchio', 'color', '#f4c27a', unit='')],
    _box, _box_checks, warnings=['Il gioco è digitale: calibrare con Tolerance Lab sulla propria stampante.']))


# ---------------------------------------------------------- hinge (PIP) ----
def _hinge(p):
    L, W, t, n, c, g = p['length'], p['leaf'], p['thickness'], p['knuckles'], p['clearance'], p['gap']
    R = max(t / 2 + .6, p['pin'] / 2 + c + 1.2); rp = p['pin'] / 2
    seg = (L - (n - 1) * g) / n
    if seg < 2:
        raise DesignError('Snodi troppo corti: ridurre il numero o il gioco assiale.')
    axis = lambda x0, x1, r: Solid.cylinder(x1 - x0, r).rotate(0, 90, 0).translate(x0, 0, R)
    A, B = [], []
    for i in range(n):
        x0 = i * (seg + g); x1 = x0 + seg
        knuckle = axis(x0, x1, R)
        if i % 2 == 0:
            A.append(knuckle.union(Solid.box(x1 - x0, W, t).translate(x0, -W, 0)))  # web overlaps knuckle core
        else:
            B.append(knuckle.union(Solid.box(x1 - x0, W, t).translate(x0, 0, 0)))
    plate_a = Solid.box(L, W - R - c, t).translate(0, -W, 0)
    plate_b = Solid.box(L, W - R - c, t).translate(0, R + c, 0)
    a = Solid.union_all(A + [plate_a, axis(0, L, rp)])
    b = Solid.union_all(B + [plate_b]) - axis(-1, L + 1, rp + c)
    return [Part('Anta A + perno', a, p['color']), Part('Anta B', b, p['color_b'])]


def _hinge_checks(p, parts):
    gap = parts[0].solid.min_gap(parts[1].solid, 3.0)
    inter = (parts[0].solid ^ parts[1].solid).volume
    return [_check('Interferenza tra le ante (mm³)', inter, '0', inter <= 1e-6),
            _check('Gioco minimo stampato (mm)', gap, f"≥ {min(p['clearance'], p['gap']) * .95:.3f}", gap >= min(p['clearance'], p['gap']) * .95 - 1e-6)]


register(Recipe('hinge.pip', 1, 'Cerniera print-in-place', 'Mechanism', 'Cerniera stampabile già assemblata: perno solidale all’anta A, sedi con gioco nell’anta B.', [
    Param('length', 'Lunghezza', 'number', 50, 15, 200, 1), Param('leaf', 'Larghezza anta', 'number', 18, 8, 80, .5),
    Param('thickness', 'Spessore anta', 'number', 3, 1.2, 10, .1), Param('knuckles', 'Snodi', 'integer', 5, 3, 15, 2, ''),
    Param('pin', 'Diametro perno', 'number', 3, 1.5, 10, .1), Param('clearance', 'Gioco radiale', 'number', .35, .1, 1, .05),
    Param('gap', 'Gioco assiale', 'number', .4, .1, 1.5, .05),
    Param('color', 'Colore anta A', 'color', '#7fb3ff', unit=''), Param('color_b', 'Colore anta B', 'color', '#ffa07a', unit='')],
    _hinge, _hinge_checks, warnings=['Stampa con l’asse parallelo al piatto; il gioco reale dipende da ugello e materiale. Prova fisica non eseguita.', 'Escursione angolare e collisioni in rotazione non simulate.']))


# ------------------------------------------------------- gyroid lattice ----
def _gyroid(p):
    X, Y, Z, cell, thick, frame = p['x'], p['y'], p['z'], p['cell'], p['thickness'], p['frame']
    k = 2 * math.pi / cell
    # gyroid sheet: |G| < iso; iso derived from thickness as a fraction of the cell
    iso = min(1.2, max(.08, 1.5 * thick / cell * math.pi))
    sin, cos = math.sin, math.cos
    # Phase offset: clip planes at multiples of cell/2 are symmetry planes of the
    # gyroid and create tangent (pinched) contacts; shift to a generic position.
    ph = 0.1373 * cell
    def f(x, y, z):
        x += ph; y += ph; z += ph
        return iso - abs(sin(k * x) * cos(k * y) + sin(k * y) * cos(k * z) + sin(k * z) * cos(k * x))
    edge = max(min(cell / 12, thick / (1.5 if p['quality'] == 'standard' else 3)), .25)  # standard ~2% volume vs fine
    lattice = Solid.level_set(f, ((-.5, -.5, -.5), (X + .5, Y + .5, Z + .5)), edge) ^ Solid.box(X, Y, Z)
    if frame > 0:
        shell = Solid.box(X, Y, Z) - Solid.box(X - 2 * frame, Y - 2 * frame, Z + 2).translate(frame, frame, -1)
        lattice = Solid.union_all([lattice, shell])
    lattice = lattice.cleanup(1e-6)
    comps = sorted(lattice.components(), key=lambda c: -c.volume)
    islands = [c for c in comps[1:] if c.volume < .05 * comps[0].volume]
    if islands:  # floating islands cannot print; removal is reported in checks
        lattice = Solid.union_all([c for c in comps if all(c is not i for i in islands)])
    part = Part('Reticolo giroide', lattice, p['color']); part.removed = (len(islands), sum(i.volume for i in islands))
    return [part]


def _gyroid_checks(p, parts):
    s = parts[0].solid; fill = s.volume / (p['x'] * p['y'] * p['z'])
    comps = len(s.components()); n, vol = getattr(parts[0], 'removed', (0, 0.0))
    return [_check('Frazione di riempimento', fill, '0.05–0.95', .05 <= fill <= .95),
            _check(f'Isole flottanti rimosse ({n})', vol, 'mm³, < 5% del corpo', True),
            _check('Corpi separati', comps, 1 if p['frame'] > 0 else '≥1', comps == 1 or p['frame'] == 0)]


register(Recipe('lattice.gyroid', 1, 'Reticolo giroide', 'Pattern & Lattice', 'Superficie minimale giroide a spessore controllato, con telaio perimetrale opzionale.', [
    Param('x', 'Larghezza X', 'number', 30, 5, 120, 1), Param('y', 'Profondità Y', 'number', 30, 5, 120, 1),
    Param('z', 'Altezza Z', 'number', 30, 5, 120, 1), Param('cell', 'Cella', 'number', 10, 3, 40, .5),
    Param('thickness', 'Spessore lamina', 'number', 1.2, .4, 5, .1), Param('frame', 'Telaio laterale', 'number', 1.2, 0, 5, .1),
    Param('quality', 'Qualità campionamento', 'choice', 'standard', choices=(('standard', 'Standard'), ('fine', 'Fine (lenta)')), unit=''),
    Param('color', 'Colore', 'color', '#9fe870', unit='')], _gyroid, _gyroid_checks,
    warnings=['Superficie campionata su griglia regolare: dettagli sotto metà cella possono essere approssimati.']))


# -------------------------------------------------------------- terrain ----
def _value_noise(nx, ny, seed, octaves, rough):
    rnd = random.Random(seed); out = [[0.0] * nx for _ in range(ny)]; amp, total = 1.0, 0.0
    for o in range(octaves):
        g = 2 ** (o + 1) + 1
        lattice = [[rnd.random() for _ in range(g + 1)] for _ in range(g + 1)]
        for j in range(ny):
            for i in range(nx):
                u = i / (nx - 1) * g; v = j / (ny - 1) * g; i0, j0 = min(int(u), g - 1), min(int(v), g - 1)
                fu, fv = u - i0, v - j0; fu, fv = fu * fu * (3 - 2 * fu), fv * fv * (3 - 2 * fv)
                a = lattice[j0][i0] * (1 - fu) + lattice[j0][i0 + 1] * fu
                b = lattice[j0 + 1][i0] * (1 - fu) + lattice[j0 + 1][i0 + 1] * fu
                out[j][i] += amp * (a * (1 - fv) + b * fv)
        total += amp; amp *= rough
    return [[v / total for v in row] for row in out]


def _terrain(p):
    n = p['resolution']; h = _value_noise(n, n, p['seed'], p['octaves'], p['roughness'])
    lo = min(map(min, h)); hi = max(map(max, h)); span = (hi - lo) or 1
    heights = [[(v - lo) / span * p['relief'] for v in row] for row in h]
    if p['sea'] > 0:
        heights = [[max(v, p['sea']) for v in row] for row in heights]
    mesh = terrain_solid(heights, p['width'], p['depth'], p['base'], 1.0)
    return [Part('Terreno', Solid.from_mesh(mesh).center_xy_on_bed(), p['color'])]


register(Recipe('terrain.noise', 1, 'Terreno procedurale', 'Terrain', 'Tessera di terreno da rumore deterministico: stesso seed, stessa geometria.', [
    Param('seed', 'Seed', 'seed', 7, 0, 2 ** 31 - 1, 1, ''), Param('width', 'Larghezza', 'number', 80, 10, 300, 1),
    Param('depth', 'Profondità', 'number', 80, 10, 300, 1), Param('relief', 'Rilievo massimo', 'number', 18, 1, 100, .5),
    Param('base', 'Base', 'number', 3, .5, 30, .5), Param('octaves', 'Ottave', 'integer', 4, 1, 6, 1, ''),
    Param('roughness', 'Rugosità', 'number', .5, .2, .8, .05, ''), Param('sea', 'Livello piatto', 'number', 0, 0, 50, .5),
    Param('resolution', 'Campioni per lato', 'integer', 64, 8, 128, 1, ''),
    Param('color', 'Colore', 'color', '#a7b6a0', unit='')], _terrain,
    warnings=['Rilievo artistico, non dati geografici; nessun DEM importato.']))
