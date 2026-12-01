"""Conservative rectangular print planning, in millimetres.
Pure backend: no slicer, no printer commands, no mesh mutation. Coordinates
are bed-local with origin at front-left; placements refer to AABB minima.
"""
from dataclasses import dataclass
import math


def positive(value, name, zero=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or (value < 0 if zero else value <= 0):
        raise ValueError(f'{name}: misura non valida')
    return float(value)


@dataclass(frozen=True)
class Bed:
    width: float
    depth: float
    height: float
    margin: float = 5.0
    gap: float = 3.0

    def __post_init__(self):
        for name in ('width', 'depth', 'height', 'margin', 'gap'):
            positive(getattr(self, name), name, name in ('margin', 'gap'))
        if 2 * self.margin >= min(self.width, self.depth):
            raise ValueError('Margine esaurisce il piatto')


@dataclass(frozen=True)
class Part:
    id: str
    width: float
    depth: float
    height: float
    rotate: bool = True

    def __post_init__(self):
        if not isinstance(self.id, str) or not self.id.strip() or len(self.id) > 128:
            raise ValueError('ID parte non valido')
        if not isinstance(self.rotate, bool):
            raise ValueError('Permesso rotazione non valido')
        for name in ('width', 'depth', 'height'):
            positive(getattr(self, name), name)


def fits(bed, part, rotation=0):
    if rotation not in (0, 90) or (rotation == 90 and not part.rotate):
        return False
    w, d = (part.width, part.depth) if rotation == 0 else (part.depth, part.width)
    return w <= bed.width - 2*bed.margin and d <= bed.depth - 2*bed.margin and part.height <= bed.height


def arrange(bed, parts, *, max_plates=16):
    """Shelf packing. Deterministic, conservative, bounded; may use extra plates.
    Returns AABB placements, not model transformations; rejects oversized parts.
    Does not model zones excluded by hardware, supports or sequential clearance.
    """
    if isinstance(max_plates, bool) or not isinstance(max_plates, int) or not 1 <= max_plates <= 100:
        raise ValueError('Numero piatti non valido')
    if not isinstance(bed, Bed):
        raise ValueError('Profilo piatto non valido')
    parts = list(parts)
    if len(parts) > 500 or not all(isinstance(p, Part) for p in parts) or len({p.id for p in parts}) != len(parts):
        raise ValueError('Parti duplicate, invalide o oltre il limite')
    right, back = bed.width - bed.margin, bed.depth - bed.margin
    plates, unplaced = [], []
    for p in sorted(parts, key=lambda p: (-max(p.width, p.depth), -p.width*p.depth, p.id)):
        options = [(r, p.width if r==0 else p.depth, p.depth if r==0 else p.width) for r in (0,90) if fits(bed,p,r)]
        if not options:
            unplaced.append({'id':p.id,'reason':'OUTSIDE_BUILD_VOLUME'}); continue
        placed = False
        for i in range(min(len(plates)+1,max_plates)):
            is_new = i == len(plates)
            plate = [] if is_new else plates[i]
            # Each shelf: y, fixed depth, next free x.
            shelves = []
            for q in plate:
                if not shelves or q['y'] != shelves[-1][0]:
                    shelves.append([q['y'], q['shelf_depth'], q['x']+q['width']+bed.gap])
                else:
                    shelves[-1][2] = q['x']+q['width']+bed.gap
            # Only extend last shelf to keep plate order deterministic.
            candidates = []
            if shelves:
                y, sd, x = shelves[-1]
                candidates.extend((x,y,sd,r,w,d) for r,w,d in options if d<=sd and x+w<=right)
                next_y=y+sd+bed.gap
            else:
                next_y=bed.margin
            candidates.extend((bed.margin,next_y,d,r,w,d) for r,w,d in options if next_y+d<=back)
            if not candidates: continue
            x,y,sd,r,w,d=candidates[0]
            if is_new: plates.append(plate)
            plate.append({'id':p.id,'x':x,'y':y,'z':0.0,'width':w,'depth':d,'height':p.height,'rotation_deg':r,'shelf_depth':sd})
            placed=True; break
        if not placed: unplaced.append({'id':p.id,'reason':'PLATE_LIMIT'})
    # Verify output conservatively before exposing it.
    for plate in plates:
        for i,a in enumerate(plate):
            assert a['x']>=bed.margin and a['y']>=bed.margin and a['x']+a['width']<=right and a['y']+a['depth']<=back and a['height']<=bed.height
            for b in plate[:i]:
                assert (a['x']+a['width']+bed.gap<=b['x'] or b['x']+b['width']+bed.gap<=a['x'] or a['y']+a['depth']+bed.gap<=b['y'] or b['y']+b['depth']+bed.gap<=a['y'])
    return {'plates':plates,'unplaced':unplaced,'method':'RECTANGULAR_SHELF_V1','slicer':'NOT_RUN','printer':'NOT_RUN'}


# ---------------------------------------------------------------------------
# G6-09 / G6-10: printer profiles and plate layout of real meshes.
# Volumes are the manufacturer's published build volumes; margins are
# conservative defaults. Verify on the actual machine (P20/P21 protocols).
# ---------------------------------------------------------------------------
PRINTERS = {
    'bambu-a1-mini': dict(name='Bambu Lab A1 mini', bed=Bed(180, 180, 180, margin=5, gap=4)),
    'bambu-a1': dict(name='Bambu Lab A1', bed=Bed(256, 256, 256, margin=5, gap=4)),
    'bambu-p1s': dict(name='Bambu Lab P1S / P1P', bed=Bed(256, 256, 256, margin=5, gap=4)),
    'bambu-x1c': dict(name='Bambu Lab X1 Carbon', bed=Bed(256, 256, 256, margin=5, gap=4)),
    'generic-220': dict(name='Generica 220 × 220 × 250', bed=Bed(220, 220, 250, margin=5, gap=4)),
}


def printers():
    return [dict(id=k, name=v['name'], width=v['bed'].width, depth=v['bed'].depth, height=v['bed'].height) for k, v in PRINTERS.items()]


def plate_meshes(meshes, printer_id):
    """Lay out meshes on the bed: each part dropped to Z=0, optionally rotated
    90 deg about Z, translated to its AABB slot. Returns (plates, report);
    plates is a list of lists of new Mesh objects (inputs are untouched)."""
    from .engine import Mesh
    if printer_id not in PRINTERS:
        raise ValueError('Profilo stampante sconosciuto')
    bed = PRINTERS[printer_id]['bed']
    boxes, parts = {}, []
    for i, m in enumerate(meshes):
        xs, ys, zs = zip(*m.vertices)
        pid = f'{i:03d}'; boxes[pid] = (m, min(xs), min(ys), min(zs))
        parts.append(Part(pid, max(xs) - min(xs), max(ys) - min(ys), max(zs) - min(zs)))
    layout = arrange(bed, parts)
    plates = []
    for plate in layout['plates']:
        out = []
        for q in plate:
            m, x0, y0, z0 = boxes[q['id']]
            if q['rotation_deg'] == 90:  # (x, y) -> (-y, x), then re-anchor the AABB minimum
                pts = [(-(y - y0), x - x0, z - z0) for x, y, z in m.vertices]
                mx = min(p[0] for p in pts); pts = [(px - mx, py, pz) for px, py, pz in pts]
            else:
                pts = [(x - x0, y - y0, z - z0) for x, y, z in m.vertices]
            n = Mesh(m.name, m.color)
            n.vertices = [(px + q['x'], py + q['y'], pz) for px, py, pz in pts]; n.faces = [list(f) for f in m.faces]
            out.append(n)
        plates.append(out)
    report = dict(printer=PRINTERS[printer_id]['name'], bed=[bed.width, bed.depth, bed.height], margin=bed.margin, gap=bed.gap,
                  plates=[[dict(part=boxes[q['id']][0].name, x=q['x'], y=q['y'], width=q['width'], depth=q['depth'],
                                height=q['height'], rotation_deg=q['rotation_deg']) for q in plate] for plate in layout['plates']],
                  unplaced=[dict(part=boxes[u['id']][0].name, reason=u['reason']) for u in layout['unplaced']],
                  method=layout['method'], slicer='NOT_RUN', printer_test='NOT_RUN')
    return plates, report
