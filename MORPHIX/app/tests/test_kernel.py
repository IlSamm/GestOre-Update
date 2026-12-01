"""Protocol tests T-K01 (kernel CSG), T-K02 (independent validator), T-K03 (curves/repair)."""
import math, struct, unittest
from shapely.geometry import box

from forma.engine import Mesh, circle, stl
from forma.kernel import Solid, KernelError, volume_tolerance, repair
from forma.geometry_qa import validate, validate_binary_stl, inspect, shells, GeometryQAError


def near(test, got, expected):
    test.assertLessEqual(abs(got - expected), volume_tolerance(expected), f'{got} vs {expected}')


def bounds_close(test, solid, lo, hi, tol=0.05):
    blo, bhi = solid.bounds
    for a, b in zip(blo + bhi, tuple(lo) + tuple(hi)):
        test.assertLessEqual(abs(a - b), tol)


def mesh_of(vertices, faces):
    m = Mesh('fixture', '#888888'); m.vertices = [tuple(map(float, v)) for v in vertices]; m.faces = [list(f) for f in faces]; return m


TETRA_V = [(0, 0, 0), (10, 0, 0), (0, 10, 0), (0, 0, 10)]
TETRA_F = [[0, 2, 1], [0, 1, 3], [0, 3, 2], [1, 2, 3]]


def cube_mesh(o=(0, 0, 0), s=10.0, name='c'):
    return Solid.box(s, s, s).translate(*o).to_mesh(name)


def merge(*meshes):
    out = Mesh('merged', '#888888')
    for m in meshes:
        off = len(out.vertices); out.vertices.extend(m.vertices); out.faces.extend([[i + off for i in f] for f in m.faces])
    return out


class TK01Kernel(unittest.TestCase):
    def test_overlapping_cubes_all_scales(self):
        for k in (0.1, 1.0, 10.0):
            a = Solid.box(10 * k, 10 * k, 10 * k); b = a.translate(5 * k, 0, 0)
            u, d, i = a + b, a - b, a ^ b
            near(self, u.volume, 1500 * k ** 3); near(self, d.volume, 500 * k ** 3); near(self, i.volume, 500 * k ** 3)
            bounds_close(self, u, (0, 0, 0), (15 * k, 10 * k, 10 * k), tol=0.05 * k)
            bounds_close(self, d, (0, 0, 0), (5 * k, 10 * k, 10 * k), tol=0.05 * k)
            bounds_close(self, i, (5 * k, 0, 0), (10 * k, 10 * k, 10 * k), tol=0.05 * k)
            for s in (u, d, i):
                m = s.to_mesh(); validate(m.vertices, m.faces, weld=True)
                self.assertTrue(inspect(m.vertices, m.faces)['approved'])

    def test_transforms_and_mirror(self):
        l = Solid.extrude(box(0, 0, 20, 5).union(box(0, 0, 5, 15)), 4)
        near(self, l.volume, (100 + 50) * 4)
        m = l.mirror(1, 0, 0); near(self, m.volume, l.volume); self.assertGreater(m.volume, 0)
        bounds_close(self, m, (-20, 0, 0), (0, 15, 4))
        r = Solid.box(20, 10, 5).rotate(0, 0, 90)
        bounds_close(self, r, (-10, 0, 0), (0, 20, 5), tol=1e-6)
        t = Solid.box(10, 10, 10).transform([[2, 0, 0, 1], [0, 1, 0, 0], [0, 0, 1, 0]])
        near(self, t.volume, 2000); bounds_close(self, t, (1, 0, 0), (21, 10, 10))
        with self.assertRaises(KernelError): Solid.box(1, 1, 1).transform([[0, 0, 0, 0]] * 3)
        with self.assertRaises(KernelError): Solid.box(1, 1, 1).mirror(0, 0, 0)

    def test_cavity_two_shells(self):
        hollow = Solid.box(20, 20, 20, center=True) - Solid.box(10, 10, 10, center=True)
        near(self, hollow.volume, 7000)
        m = hollow.to_mesh(); sh = shells(m.vertices, m.faces)
        self.assertEqual(len(sh), 2)
        cav = [s for s in sh if s['role'] == 'cavity']
        self.assertEqual(len(cav), 1); near(self, cav[0]['volume_mm3'], -1000)
        self.assertTrue(all(s['status'] == 'OK' for s in sh))
        self.assertTrue(inspect(m.vertices, m.faces)['approved'])

    def test_cylinder_and_extrusion_with_hole(self):
        c = Solid.cylinder(10, 10)
        self.assertLessEqual(abs(c.volume - math.pi * 1000) / (math.pi * 1000), 0.001)
        plate = Solid.extrude(box(-10, -10, 10, 10).difference(circle(0, 0, 2.5)), 2)
        self.assertEqual(plate.genus, 1)
        self.assertLessEqual(abs(plate.volume - (400 - math.pi * 6.25) * 2) / plate.volume, 0.001)

    def test_invalid_inputs_rejected(self):
        for bad in ((0, 1, 1), (-1, 1, 1), (float('nan'), 1, 1), (float('inf'), 1, 1), (True, 1, 1)):
            with self.assertRaises(KernelError): Solid.box(*bad)
        with self.assertRaises(KernelError): Solid.extrude(box(0, 0, 1, 1).difference(box(0, 0, 1, 1)), 1)
        with self.assertRaises(KernelError): Solid.revolve(box(-1, 0, 1, 1))

    def test_from_mesh_roundtrip_and_rejection(self):
        s = Solid.from_mesh(mesh_of(TETRA_V, TETRA_F)); near(self, s.volume, 1000 / 6)
        with self.assertRaises(KernelError): Solid.from_mesh(mesh_of(TETRA_V, TETRA_F[:3]))

    def test_determinism(self):
        def job():
            s = (Solid.sphere(8) - Solid.cylinder(30, 3, center=True)) + Solid.box(4, 4, 20).translate(6, 0, -10)
            return stl([s.to_mesh()])
        first = job()
        for _ in range(5): self.assertEqual(job(), first)


class TK02Validator(unittest.TestCase):
    def test_closed_tetrahedron(self):
        r = inspect(TETRA_V, TETRA_F); self.assertTrue(r['approved']); self.assertAlmostEqual(r['topology']['volume_mm3'], 1000 / 6)

    def test_duplicate_face(self):
        self.assertFalse(inspect(TETRA_V, TETRA_F + [TETRA_F[0]])['approved'])

    def test_collinear_triangle(self):
        with self.assertRaises(GeometryQAError): validate([(0, 0, 0), (5, 0, 0), (10, 0, 0)], [[0, 1, 2]])

    def test_pinched_vertex(self):
        v = TETRA_V + [(-10, 0, 0), (0, -10, 0), (0, 0, -10)]
        f = TETRA_F + [[0, 4, 5], [0, 6, 4], [0, 5, 6], [4, 6, 5]]
        self.assertFalse(inspect(v, f)['approved'])

    def test_inverted_shell(self):
        self.assertFalse(inspect(TETRA_V, [f[::-1] for f in TETRA_F])['approved'])

    def test_inverted_cavity(self):
        outer = Solid.box(20, 20, 20, center=True).to_mesh(); inner = Solid.box(10, 10, 10, center=True).to_mesh()
        m = merge(outer, inner)  # inner keeps outward winding: wrong for a cavity
        r = inspect(m.vertices, m.faces); self.assertFalse(r['approved'])
        self.assertIn('BAD_ORIENTATION', [s['status'] for s in r['shells']])

    def test_interpenetrating_cubes(self):
        m = merge(cube_mesh(), cube_mesh((5, 5, 5)))
        validate(m.vertices, m.faces, weld=True)  # structural validator alone cannot see it
        r = inspect(m.vertices, m.faces)
        self.assertFalse(r['approved']); self.assertGreater(r['intersections']['intersecting'], 0)

    def test_face_edge_point_contacts(self):
        for o in ((10, 0, 0), (10, 10, 0), (10, 10, 10), (10, 3, 3)):
            m = merge(cube_mesh(), cube_mesh(o))
            self.assertFalse(inspect(m.vertices, m.faces)['approved'], o)

    def test_separated_cubes_ok(self):
        m = merge(cube_mesh(), cube_mesh((10.5, 0, 0)))
        r = inspect(m.vertices, m.faces); self.assertTrue(r['approved'], r['issues'])
        self.assertEqual(len(r['shells']), 2)

    def test_truncated_and_empty_stl(self):
        data = stl([cube_mesh()])
        with self.assertRaises(GeometryQAError): validate_binary_stl(data[:-1])
        with self.assertRaises(GeometryQAError): validate_binary_stl(data[:80] + struct.pack('<I', 0))

    def test_nonfinite(self):
        with self.assertRaises(GeometryQAError): validate([(0, 0, float('nan'))] + TETRA_V[1:], TETRA_F)


class TK03Curves(unittest.TestCase):
    def test_circle_precision(self):
        for d in (5, 30, 100):
            r = d / 2; g = circle(0, 0, r); n = len(g.exterior.coords) - 1
            self.assertLessEqual(r * (1 - math.cos(math.pi / n)), 0.02 + 1e-12, d)
            self.assertLessEqual(abs(g.area - math.pi * r * r) / (math.pi * r * r), 0.001, d)
            s = Solid.extrude(g, 1)
            self.assertLessEqual(abs(s.volume - math.pi * r * r) / (math.pi * r * r), 0.001)

    def test_tangent_union_rejected(self):
        a = Solid.extrude(circle(-5, 0, 5), 5); b = Solid.extrude(circle(5, 0, 5), 5)
        self.assertEqual(a.contact(b), 'touching')
        with self.assertRaises(KernelError): a.union(b)
        c = Solid.box(10, 10, 10); d = Solid.box(10, 10, 10).translate(10, 10, 10)
        with self.assertRaises(KernelError): c + d
        self.assertEqual(c.contact(Solid.box(5, 5, 5).translate(30, 0, 0)), 'disjoint')
        near(self, (c + Solid.box(10, 10, 10).translate(5, 0, 0)).volume, 1500)

    def test_repair_does_not_close_holes(self):
        m = cube_mesh(); opened = mesh_of(m.vertices, m.faces[:-1])
        fixed, rep = repair(opened)
        self.assertEqual(rep['holes_closed'], 0); self.assertGreater(rep['open_edges'], 0)
        self.assertEqual(len(opened.faces), len(m.faces) - 1)  # source untouched
        with self.assertRaises(KernelError): Solid.from_mesh(fixed)

    def test_repair_welds_and_drops_duplicates(self):
        m = cube_mesh(); v = list(m.vertices) + [tuple(x + 1e-8 for x in m.vertices[0])]
        f = [list(x) for x in m.faces]; f[0] = [len(v) - 1 if i == 0 else i for i in f[0]]; f.append(list(f[1]))
        fixed, rep = repair(mesh_of(v, f))
        self.assertEqual(rep['duplicate_removed'], 1); self.assertGreaterEqual(rep['welded'], 1)
        near(self, Solid.from_mesh(fixed).volume, 1000)

    def test_plate_hole_preserved(self):
        plate = Solid.extrude(box(0, 0, 20, 20).difference(circle(10, 10, 2.5)), 2)
        fixed, _ = repair(plate.to_mesh()); s = Solid.from_mesh(fixed)
        self.assertEqual(s.genus, 1); near(self, s.volume, plate.volume)


class ReviewRegressions(unittest.TestCase):
    """Findings of the G0 REVIEW (geometry auditor F1-F7, ECC python-reviewer)."""
    def test_F1_tangency_between_vertices(self):
        a = Solid.cylinder(5, 5); b = Solid.cylinder(5, 5).translate(7.0711, 7.0711, 0)
        self.assertEqual(a.contact(b), 'touching')
        with self.assertRaises(KernelError): a + b

    def test_F2_small_scale_overlap_is_overlap(self):
        a = Solid.box(.1, .1, .1); b = a.translate(.05, 0, 0)
        self.assertEqual(a.contact(b), 'overlap'); near(self, (a + b).volume, .0015)

    def test_F5_collinear_inside_closed_mesh(self):
        v = TETRA_V + [(5, 5, 0)]
        f = [[0, 2, 4], [0, 4, 1], [0, 1, 3], [0, 3, 2], [1, 4, 3], [4, 2, 3], [1, 4, 2]]
        self.assertFalse(inspect(v, f)['approved'])

    def test_F6_weld_across_cell_boundary_and_opposite_faces(self):
        m = cube_mesh(); v = list(m.vertices); f = [list(x) for x in m.faces]
        v.append((v[0][0] + 4.9e-7, v[0][1], v[0][2])); f[0] = [len(v) - 1 if i == 0 else i for i in f[0]]
        fixed, rep = repair(mesh_of(v, f), weld_eps=1e-6); self.assertEqual(rep['welded'], 1)
        f2 = [list(x) for x in m.faces] + [list(m.faces[0][::-1])]
        _, rep2 = repair(mesh_of(m.vertices, f2)); self.assertEqual(rep2['opposite_pairs_kept'], 1)
        with self.assertRaises(KernelError): repair(mesh_of(m.vertices, [[0, 1, -1]]))
        with self.assertRaises(KernelError): repair(mesh_of(m.vertices, [[0, 1, 999]]))

    def test_F7_cylinder_chord_and_volume(self):
        for d in (5, 30, 100):
            r = d / 2; c = Solid.cylinder(1, r)
            self.assertLessEqual(abs(c.volume - math.pi * r * r) / (math.pi * r * r), 0.001, d)
            from forma.kernel import segments_for
            self.assertLessEqual(r * (1 - math.cos(math.pi / segments_for(r))), 0.02 + 1e-12)

    def test_fold_on_shared_edge_detected(self):
        # two coplanar triangles sharing an edge and folded on the same side
        v = [(0, 0, 0), (10, 0, 0), (0, 10, 0), (2, 3, 0)]
        from forma.geometry_qa import intersections
        self.assertGreater(intersections(v, [[0, 1, 2], [1, 0, 3]])['touching'], 0)
        self.assertEqual(intersections(v[:3] + [(5, -5, 0)], [[0, 1, 2], [1, 0, 3]])['touching'], 0)

    def test_coplanar_overlap_sharing_vertex(self):
        from forma.geometry_qa import intersections
        v = [(0, 0, 0), (10, 0, 0), (0, 10, 0), (10, 2, 0), (3, 10, 0)]
        self.assertGreater(intersections(v, [[0, 1, 2], [0, 3, 4]])['touching'], 0)

    def test_numpy_faces_and_unwelded_import(self):
        import numpy as np
        m = mesh_of(TETRA_V + [TETRA_V[0]], [[4, 2, 1], [0, 1, 3], [0, 3, 2], [1, 2, 3]])
        near(self, Solid.from_mesh(m).volume, 1000 / 6)
        m2 = mesh_of(TETRA_V, np.array(TETRA_F)); near(self, Solid.from_mesh(m2).volume, 1000 / 6)
        with self.assertRaises(KernelError): Solid.extrude(box(0, 0, 1, 1), 1, divisions=10 ** 9)

    def test_nonfinite_direct_calls(self):
        from forma.geometry_qa import intersections, shells
        with self.assertRaises(GeometryQAError): intersections([(0, 0, float('nan'))] + TETRA_V[1:], TETRA_F)
        with self.assertRaises(GeometryQAError): shells([(0, 0, float('inf'))] + TETRA_V[1:], TETRA_F)

    def test_large_coordinates_cavity(self):
        hollow = (Solid.box(20, 20, 20, True) - Solid.box(10, 10, 10, True)).translate(5000, 5000, 5000)
        m = hollow.to_mesh(); self.assertTrue(inspect(m.vertices, m.faces)['approved'])


if __name__ == '__main__':
    unittest.main()
