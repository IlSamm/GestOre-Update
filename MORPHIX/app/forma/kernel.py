"""MORPHIX geometry kernel adapter (G0-02/G0-03).

Headless contract over manifold3d (Apache-2.0). Units: millimetres, right-handed,
Z up. Every Solid is an immutable, closed, oriented 2-manifold. Operations either
return a valid Solid or raise KernelError; there is no silent fallback.

The adapter is the only module that imports manifold3d, so the backend can be
replaced without touching generators (see docs/development/ADR-003-kernel.md).
Not a BRep kernel: no fillet history, no STEP surfaces, no feature recovery.
"""
from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
import manifold3d as _m

from .engine import DesignError, Mesh, circle_quad_segs, polygons
from .geometry_qa import validate, GeometryQAError

BACKEND = 'manifold3d'
# Volume tolerance of acceptance protocol T-K01: max(0.01 mm3, 0.1 %).
ABS_VOLUME_TOL = 0.01
REL_VOLUME_TOL = 0.001
# Two operands closer than the chordal tolerance are 'touching': a nominal
# tangency between curves can fall between tessellation vertices (gap = sagitta).
NEAR_CONTACT_MM = 0.02
REL_OVERLAP = 1e-6  # overlap volume below this fraction of the smaller operand is contact
MAX_TRIANGLES = 2_000_000


class KernelError(DesignError):
    pass


def volume_tolerance(expected):
    return max(ABS_VOLUME_TOL, REL_VOLUME_TOL * abs(expected))


def _finite(*values):
    for v in values:
        if isinstance(v, bool) or not isinstance(v, (int, float, np.floating, np.integer)) or not math.isfinite(v):
            raise KernelError('Parametro geometrico non finito o non numerico.')


def _positive(*values):
    _finite(*values)
    if any(v <= 0 for v in values):
        raise KernelError('Le dimensioni devono essere positive.')


def segments_for(radius, chord_error=0.02, relative_area_error=0.001):
    """Full-circle segment count from chordal deviation (mm) and area error."""
    return 4 * circle_quad_segs(radius, chord_error, relative_area_error)


@dataclass(frozen=True)
class Solid:
    """Immutable closed solid. Build untrusted meshes only through from_mesh,
    which validates topology first."""
    _manifold: object

    def __post_init__(self):
        status = self._manifold.status()
        if status != _m.Error.NoError:
            raise KernelError(f'Kernel: risultato non valido ({status.name}).')
        if self._manifold.num_tri() > MAX_TRIANGLES:
            raise KernelError('Budget triangoli superato (2 milioni).')

    # ---- primitives ---------------------------------------------------------
    @staticmethod
    def box(x, y, z, center=False):
        _positive(x, y, z)
        return Solid(_m.Manifold.cube((x, y, z), center))

    @staticmethod
    def cylinder(height, radius, radius_top=None, center=False, chord_error=0.02):
        radius_top = radius if radius_top is None else radius_top
        _positive(height, radius)
        _finite(radius_top)
        if radius_top < 0:
            raise KernelError('Raggio superiore negativo.')
        n = segments_for(max(radius, radius_top), chord_error)
        return Solid(_m.Manifold.cylinder(height, radius, radius_top, n, center))

    @staticmethod
    def sphere(radius, chord_error=0.02, relative_volume_error=0.001):
        """Manifold's subdivided-octahedron sphere loses ~23/n^2 of its volume, far
        more than a circle with the same n (benchmark G0-05). Segments therefore
        satisfy both chord error and a measured volume budget."""
        _positive(radius, relative_volume_error)
        n = max(segments_for(radius, chord_error), 4 * math.ceil(math.sqrt(23.5 / relative_volume_error) / 4))
        exact = 4 / 3 * math.pi * radius ** 3
        while n <= 2048:
            m = _m.Manifold.sphere(radius, n)
            if (exact - m.volume()) / exact <= relative_volume_error:
                return Solid(m)
            n += 8
        raise KernelError('Budget di tessellazione della sfera superato.')

    @staticmethod
    def extrude(profile, height, z0=0.0, twist_deg=0.0, scale_top=1.0, divisions=0):
        """Extrude a shapely (Multi)Polygon with holes along +Z from z0."""
        _positive(height)
        _finite(z0, twist_deg, scale_top)
        if scale_top < 0:
            raise KernelError('Scala superiore negativa.')
        if isinstance(divisions, bool) or not isinstance(divisions, int) or not 0 <= divisions <= 4096:
            raise KernelError('Suddivisioni estrusione fuori intervallo 0–4096.')
        m = _m.Manifold.extrude(cross_section(profile), height, int(divisions), twist_deg, (scale_top, scale_top))
        return Solid(m.translate((0, 0, z0)))

    @staticmethod
    def revolve(profile, degrees=360.0, chord_error=0.02, relative_volume_error=0.0002):
        """Revolve an XY profile (x = radius >= 0, y = height) around Z.
        The angular discretisation keeps its own volume loss below
        relative_volume_error, so total error is dominated by the profile."""
        _finite(degrees, relative_volume_error)
        if not 0 < degrees <= 360:
            raise KernelError('Angolo di rivoluzione fuori intervallo (0, 360].')
        if profile.bounds[0] < 0:
            raise KernelError('Il profilo deve stare nel semipiano x >= 0.')
        n = segments_for(max(profile.bounds[2], 0.1), chord_error, relative_volume_error)
        return Solid(_m.Manifold.revolve(cross_section(profile), n, degrees))

    @staticmethod
    def hull(points):
        pts = np.asarray(points, dtype=float)
        if pts.ndim != 2 or pts.shape[1] != 3 or len(pts) < 4 or not np.isfinite(pts).all():
            raise KernelError('Inviluppo: servono almeno 4 punti 3D finiti.')
        s = Solid(_m.Manifold.hull_points(pts))
        if s.is_empty:
            raise KernelError('Inviluppo degenere (punti complanari).')
        return s

    @staticmethod
    def level_set(sdf, bounds, edge_length, level=0.0):
        """Mesh the region where sdf(x, y, z) > level inside bounds (mm).
        Used by organic and lattice generators; sdf must be deterministic."""
        (x0, y0, z0), (x1, y1, z1) = bounds
        _finite(x0, y0, z0, x1, y1, z1, level)
        _positive(edge_length)
        cells = ((x1 - x0) / edge_length) * ((y1 - y0) / edge_length) * ((z1 - z0) / edge_length)
        if cells > 8_000_000:
            raise KernelError('Risoluzione del campo troppo fine per il budget.')
        m = _m.Manifold.level_set(sdf, [x0, y0, z0, x1, y1, z1], edge_length, level)
        if m.is_empty():
            raise KernelError('Il campo non produce alcun solido.')
        return Solid(m)

    @staticmethod
    def from_mesh(mesh: Mesh):
        """Import an indexed mesh after independent topology validation."""
        faces = np.asarray(mesh.faces).tolist()  # plain ints, also from numpy input
        if len(faces) > MAX_TRIANGLES:
            raise KernelError('Mesh oltre il budget di triangoli.')
        try:
            validate(mesh.vertices, faces, weld=True)
        except GeometryQAError as e:
            raise KernelError(f'Mesh non importabile: {e}') from e
        # build from exactly welded vertices, the same topology validate() checked
        v, inv = np.unique(np.asarray(mesh.vertices, dtype=np.float64), axis=0, return_inverse=True)
        f = inv.reshape(-1)[np.asarray(faces, dtype=np.int64)].astype(np.uint64)
        return Solid(_m.Manifold(_m.Mesh64(vert_properties=v, tri_verts=f)))

    # ---- booleans -----------------------------------------------------------
    def _other(self, other):
        if not isinstance(other, Solid):
            raise KernelError('Operando booleano non valido.')
        return other._manifold

    def contact(self, other, near=NEAR_CONTACT_MM):
        """Relation with other: 'overlap' (shared volume above REL_OVERLAP of the
        smaller operand), 'touching' (gap <= near mm, incl. tangency) or 'disjoint'."""
        o = self._other(other)
        _positive(near)
        smaller = min(self._manifold.volume(), o.volume())
        if (self._manifold ^ o).volume() > max(1e-12, REL_OVERLAP * smaller):
            return 'overlap'
        return 'touching' if self._manifold.min_gap(o, 2 * near) <= near else 'disjoint'

    def union(self, other, allow_touching=False):
        """Pure point/edge/face contact is rejected (T-K03): it would produce a
        zero-thickness joint that is neither one solid nor two printable parts."""
        if not allow_touching and self.contact(other) == 'touching':
            raise KernelError('Contatto degenere (punto, spigolo o faccia tangente): separa o sovrapponi le parti.')
        return Solid(self._manifold + self._other(other))

    def difference(self, other):
        return Solid(self._manifold - self._other(other))

    def intersection(self, other):
        return Solid(self._manifold ^ self._other(other))

    __add__ = union
    __sub__ = difference
    __xor__ = intersection

    @staticmethod
    def union_all(solids):
        solids = list(solids)
        if not solids:
            raise KernelError('Nessun solido da unire.')
        if not all(isinstance(s, Solid) for s in solids):
            raise KernelError('Operando booleano non valido.')
        return Solid(_m.Manifold.batch_boolean([s._manifold for s in solids], _m.OpType.Add))

    # ---- transforms -------------------------------------------------------
    def translate(self, x=0.0, y=0.0, z=0.0):
        _finite(x, y, z)
        return Solid(self._manifold.translate((x, y, z)))

    def rotate(self, x=0.0, y=0.0, z=0.0):
        """Degrees, applied about X, then Y, then Z through the origin."""
        _finite(x, y, z)
        return Solid(self._manifold.rotate((x, y, z)))

    def scale(self, x, y=None, z=None):
        y = x if y is None else y
        z = x if z is None else z
        _positive(x, y, z)
        return Solid(self._manifold.scale((x, y, z)))

    def mirror(self, nx, ny, nz):
        _finite(nx, ny, nz)
        if nx == ny == nz == 0:
            raise KernelError('Normale di specchiatura nulla.')
        return Solid(self._manifold.mirror((nx, ny, nz)))

    def transform(self, matrix):
        """Affine 3x4 row-major matrix [R|t]; must be invertible."""
        a = np.asarray(matrix, dtype=float)
        if a.shape != (3, 4) or not np.isfinite(a).all():
            raise KernelError('Matrice di trasformazione 3x4 non valida.')
        if abs(np.linalg.det(a[:, :3])) < 1e-12:
            raise KernelError('Trasformazione singolare.')
        return Solid(self._manifold.transform(a))

    def center_xy_on_bed(self):
        """Move so the footprint is centred on XY origin and the base sits on Z=0."""
        (x0, y0, z0), (x1, y1, _) = self.bounds
        return self.translate(-(x0 + x1) / 2, -(y0 + y1) / 2, -z0)

    def cleanup(self, tolerance=1e-6):
        """Remove slivers/degenerate triangles left by CSG on sampled fields.
        Moves no vertex by more than `tolerance` mm (Manifold simplify)."""
        _positive(tolerance)
        if tolerance > 0.01:
            raise KernelError('Tolleranza di pulizia oltre 0,01 mm.')
        return Solid(self._manifold.simplify(tolerance))

    def split_by_plane(self, normal, offset):
        _finite(*normal, offset)
        a, b = self._manifold.split_by_plane(tuple(normal), offset)
        return (None if a.is_empty() else Solid(a), None if b.is_empty() else Solid(b))

    def components(self):
        return [Solid(m) for m in self._manifold.decompose()]

    # ---- properties -------------------------------------------------------
    @property
    def volume(self):
        return self._manifold.volume()

    @property
    def area(self):
        return self._manifold.surface_area()

    @property
    def genus(self):
        return self._manifold.genus()

    @property
    def triangles(self):
        return self._manifold.num_tri()

    @property
    def is_empty(self):
        return self._manifold.is_empty()

    @property
    def bounds(self):
        b = self._manifold.bounding_box()
        return (tuple(b[:3]), tuple(b[3:]))

    def min_gap(self, other, search=1.0):
        return self._manifold.min_gap(self._other(other), search)

    def slice_area(self, z):
        _finite(z)
        return self._manifold.slice(z).area()

    # ---- output -----------------------------------------------------------
    def to_mesh(self, name='Solido', color='#8876e8'):
        if self.is_empty:
            raise KernelError('Solido vuoto.')
        mm = self._manifold.to_mesh64()
        verts = np.asarray(mm.vert_properties, dtype=np.float64)[:, :3]
        tris = np.asarray(mm.tri_verts, dtype=np.int64)
        mesh = Mesh(name, color)
        mesh.vertices = [tuple(map(float, v)) for v in verts]
        mesh.faces = tris.tolist()
        return mesh

    def report(self):
        lo, hi = self.bounds
        return dict(backend=BACKEND, volume_mm3=self.volume, area_mm2=self.area, genus=self.genus,
                    triangles=self.triangles, bounds=[list(lo), list(hi)],
                    size=[hi[i] - lo[i] for i in range(3)], components=len(self._manifold.decompose()))


def cross_section(profile):
    """shapely (Multi)Polygon -> CrossSection. polygons() orients exteriors CCW
    and holes CW, so the Positive fill rule reproduces holes exactly."""
    rings = []
    for p in polygons(profile):
        ext = list(p.exterior.coords)[:-1]
        if len(ext) < 3:
            continue
        rings.append(ext)
        for hole in p.interiors:
            rings.append(list(hole.coords)[:-1])
    if not rings:
        raise KernelError('Profilo 2D vuoto.')
    arr = [np.asarray(r, dtype=float) for r in rings]
    if not all(np.isfinite(r).all() for r in arr):
        raise KernelError('Profilo con coordinate non finite.')
    return _m.CrossSection(arr, _m.FillRule.Positive)


def repair(mesh: Mesh, weld_eps=1e-6):
    """Conservative repair (K03.3) on a copy: weld vertices closer than weld_eps
    (mm, grid-snapped), drop degenerate and duplicate triangles. Never closes
    holes and never invents geometry. Returns (new_mesh, report)."""
    _positive(weld_eps)
    v = np.asarray(mesh.vertices, dtype=np.float64)
    if v.ndim != 2 or v.shape[1] != 3 or not np.isfinite(v).all() or np.abs(v).max() > 1e7:
        raise KernelError('Coordinate non valide: riparazione impossibile.')
    fa = np.asarray(mesh.faces)
    if fa.ndim != 2 or fa.shape[1] != 3 or not np.issubdtype(fa.dtype, np.integer) or (fa < 0).any() or (fa >= len(v)).any():
        raise KernelError('Indici faccia non validi: riparazione impossibile.')
    # proximity weld: union-find over neighbouring grid cells (no straddle misses)
    cells = {}; parent = list(range(len(v)))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    keys = np.floor(v / weld_eps).astype(np.int64)
    for i, k in enumerate(map(tuple, keys)):
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    for j in cells.get((k[0] + dx, k[1] + dy, k[2] + dz), ()):
                        if np.linalg.norm(v[i] - v[j]) <= weld_eps:
                            parent[find(i)] = find(j)
        cells.setdefault(k, []).append(i)
    roots = [find(i) for i in range(len(v))]
    first = {}
    for i, r in enumerate(roots): first.setdefault(r, i)
    order = sorted(first.values()); index = {roots[i]: n for n, i in enumerate(order)}
    inverse = np.array([index[r] for r in roots]); nv = v[order]
    seen, faces, degenerate, duplicate, opposite = {}, [], 0, 0, 0
    for f in mesh.faces:
        a, b, c = (int(inverse[i]) for i in f)
        if len({a, b, c}) < 3 or not np.any(np.cross(nv[b] - nv[a], nv[c] - nv[a])):
            degenerate += 1
            continue
        key = tuple(sorted((a, b, c)))
        rot = min((a, b, c), (b, c, a), (c, a, b))
        if key in seen:
            if seen[key] == rot:
                duplicate += 1
                continue
            opposite += 1  # internal membrane: reported, never silently deleted
        seen[key] = rot
        faces.append([a, b, c])
    used = sorted({i for f in faces for i in f})
    remap = {old: new for new, old in enumerate(used)}
    out = Mesh(mesh.name, mesh.color)
    out.vertices = [tuple(map(float, nv[i])) for i in used]
    out.faces = [[remap[i] for i in f] for f in faces]
    edges = {}
    for a, b, c in out.faces:
        for u, w in ((a, b), (b, c), (c, a)):
            k = (min(u, w), max(u, w))
            edges[k] = edges.get(k, 0) + 1
    report = dict(welded=len(mesh.vertices) - len(out.vertices), degenerate_removed=degenerate,
                  duplicate_removed=duplicate, opposite_pairs_kept=opposite, open_edges=sum(1 for n in edges.values() if n == 1),
                  holes_closed=0, vertices_before=len(mesh.vertices), vertices_after=len(out.vertices),
                  triangles_before=len(mesh.faces), triangles_after=len(out.faces))
    return out, report
