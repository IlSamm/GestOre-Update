"""Golden Geometry Corpus (G0-08 / P32): deterministic fixtures with numeric
expectations. Expected values are analytic where possible; hashes are recorded
per platform as reproducibility evidence (P31), not as acceptance criteria."""
import hashlib, math
from shapely.geometry import box
from .engine import circle, stl
from .kernel import Solid
from .image_lab import extrude


def _profile(g, h):
    return lambda: Solid.extrude(g, h)


def corpus():
    """name -> (builder, analytic volume mm3 or None, expected bounds size or None)."""
    pi = math.pi
    c = {
        'cubo_10': (lambda: Solid.box(10, 10, 10), 1000, (10, 10, 10)),
        'cubo_01': (lambda: Solid.box(.1, .1, .1), .001, (.1, .1, .1)),
        'cubo_1000': (lambda: Solid.box(1000, 1000, 1000), 1e9, (1000, 1000, 1000)),
        'unione_cubi': (lambda: Solid.box(10, 10, 10) + Solid.box(10, 10, 10).translate(5, 0, 0), 1500, (15, 10, 10)),
        'differenza_cubi': (lambda: Solid.box(10, 10, 10) - Solid.box(10, 10, 10).translate(5, 0, 0), 500, (5, 10, 10)),
        'intersezione_cubi': (lambda: Solid.box(10, 10, 10) ^ Solid.box(10, 10, 10).translate(5, 0, 0), 500, (5, 10, 10)),
        'cubo_cavo': (lambda: Solid.box(20, 20, 20, True) - Solid.box(10, 10, 10, True), 7000, (20, 20, 20)),
        'cilindro_d20': (lambda: Solid.cylinder(10, 10), pi * 1000, (20, 20, 10)),
        'cono_tronco': (lambda: Solid.cylinder(10, 10, 5), pi * 10 / 3 * (100 + 50 + 25), (20, 20, 10)),
        'sfera_r10': (lambda: Solid.sphere(10), 4 / 3 * pi * 1000, (20, 20, 20)),
        'piastra_foro': (_profile(box(0, 0, 20, 20).difference(circle(10, 10, 2.5)), 2), (400 - pi * 6.25) * 2, (20, 20, 2)),
        'anello': (_profile(circle(0, 0, 10).difference(circle(0, 0, 5)), 2), 150 * pi, (20, 20, 2)),
        'profilo_L': (_profile(box(0, 0, 20, 5).union(box(0, 0, 5, 15)), 4), 600, (20, 15, 4)),
        'L_specchiato': (lambda: _profile(box(0, 0, 20, 5).union(box(0, 0, 5, 15)), 4)().mirror(1, 0, 0), 600, (20, 15, 4)),
        'ruotato_z90': (lambda: Solid.box(20, 10, 5).rotate(0, 0, 90), 1000, (10, 20, 5)),
        'scalato_2x': (lambda: Solid.box(10, 10, 10).scale(2, 1, 1), 2000, (20, 10, 10)),
        'toro_rivoluzione': (lambda: Solid.revolve(circle(10, 0, 3, chord_error=.005, relative_area_error=.0002)), 2 * pi * pi * 10 * 9, (26, 26, 6)),
        'estrusione_twist': (lambda: Solid.extrude(box(-5, -5, 5, 5), 20, twist_deg=90, divisions=32), None, None),
        'parete_02': (_profile(box(0, 0, 20, 20).difference(box(.2, .2, 19.8, 19.8)), 2), 31.68, (20, 20, 2)),
        'isola_nel_foro': (lambda: Solid.union_all([_profile(box(0, 0, 20, 20).difference(box(3, 3, 17, 17)), 2)(), _profile(box(8, 8, 12, 12), 2)()]), 440, (20, 20, 2)),
        'sfera_forata': (lambda: Solid.sphere(10) - Solid.cylinder(40, 2, center=True), None, (20, 20, 2 * math.sqrt(96))),
        'hull_tetra': (lambda: Solid.hull([(0, 0, 0), (10, 0, 0), (0, 10, 0), (0, 0, 10)]), 1000 / 6, (10, 10, 10)),
        'riferimento_25d_foro': (lambda: extrude('ref', '#aaaaaa', box(0, 0, 20, 20).difference(box(5, 5, 15, 15)), 0, 3), 900, (20, 20, 3)),
    }
    return c


def measure(obj):
    mesh = obj.to_mesh() if isinstance(obj, Solid) else obj
    data = stl([mesh])
    xs = list(zip(*mesh.vertices))
    size = [max(a) - min(a) for a in xs]
    from .geometry_qa import validate
    q = validate(mesh.vertices, mesh.faces, weld=True)
    return dict(volume_mm3=q['volume_mm3'], size=size, triangles=len(mesh.faces), sha256=hashlib.sha256(data).hexdigest())
