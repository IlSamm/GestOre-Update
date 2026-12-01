"""Vectorised validate() must agree with the G0.2 reference on every fixture."""
import unittest, random
from forma.geometry_qa import validate, validate_reference, GeometryQAError
from forma.golden import corpus
from forma.kernel import Solid

T_V = [(0, 0, 0), (10, 0, 0), (0, 10, 0), (0, 0, 10)]
T_F = [[0, 2, 1], [0, 1, 3], [0, 3, 2], [1, 2, 3]]


def outcome(fn, v, f, weld):
    try:
        r = fn(v, f, weld=weld); return ('ok', r['vertices'], r['triangles'], round(r['volume_mm3'], 6))
    except GeometryQAError as e:
        return ('err', str(e))


def cases():
    yield 'tetra', T_V, T_F
    yield 'open', T_V, T_F[:3]
    yield 'dup', T_V, T_F + [T_F[0]]
    yield 'flip', T_V, [f[::-1] for f in T_F]
    yield 'degenerate', T_V, [[0, 0, 1]] + T_F[1:]
    yield 'index', T_V, [[0, 1, 9]] + T_F[1:]
    yield 'unused', T_V + [(5, 5, 5)], T_F
    yield 'nan', [(0, 0, float('nan'))] + T_V[1:], T_F
    yield 'pinched', T_V + [(-10, 0, 0), (0, -10, 0), (0, 0, -10)], T_F + [[0, 4, 5], [0, 6, 4], [0, 5, 6], [4, 6, 5]]
    yield 'collinear', [(0, 0, 0), (5, 0, 0), (10, 0, 0)], [[0, 1, 2]]
    for name, (build, _, _) in corpus().items():
        o = build(); m = o.to_mesh() if isinstance(o, Solid) else o; yield name, m.vertices, m.faces
    rnd = random.Random(5)
    for i in range(10):
        s = Solid.box(20, 20, 20, True)
        for _ in range(3):
            s = s - Solid.sphere(rnd.uniform(2, 8)).translate(*(rnd.uniform(-10, 10) for _ in range(3)))
        m = s.to_mesh(); yield f'random{i}', m.vertices, m.faces


class Equivalence(unittest.TestCase):
    def test_same_outcome(self):
        for name, v, f in cases():
            for weld in (False, True):
                with self.subTest(name=name, weld=weld):
                    self.assertEqual(outcome(validate, v, f, weld), outcome(validate_reference, v, f, weld))


    def test_bool_index_rejected(self):
        # Deliberate divergence: the reference accepts True as index 1 (bool is an int subclass).
        with self.assertRaises(GeometryQAError): validate(T_V, [[True, 1, 2]] + T_F[1:])


if __name__ == '__main__':
    unittest.main()
