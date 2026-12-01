"""T-P32 golden corpus and T-P33 geometric property testing."""
import json, math, os, random, struct, tempfile, unittest
from pathlib import Path
from hypothesis import given, settings, strategies as st, HealthCheck
from shapely.geometry import box

from forma.golden import corpus, measure
from forma.kernel import Solid, volume_tolerance, KernelError
from forma.engine import stl, circle
from forma.geometry_qa import validate_binary_stl, inspect, GeometryQAError

GOLDEN = Path(__file__).parent / 'golden' / 'GOLDEN.json'


class TP32Golden(unittest.TestCase):
    def test_corpus_size(self):
        self.assertGreaterEqual(len(corpus()), 20)

    def test_against_golden_and_analytic(self):
        expected = json.loads(GOLDEN.read_text())['fixtures']
        self.assertEqual(set(expected), set(corpus()))
        for name, (build, vol, size) in corpus().items():
            with self.subTest(name=name):
                got = measure(build()); exp = expected[name]
                if vol is not None:
                    self.assertLessEqual(abs(got['volume_mm3'] - vol), volume_tolerance(vol))
                if size is not None:
                    for a, b in zip(got['size'], size): self.assertLessEqual(abs(a - b), max(.05 * min(size) / 10, 1e-6) if min(size) < 1 else .05)
                self.assertLessEqual(abs(got['volume_mm3'] - exp['volume_mm3']), 1e-6 * max(1, abs(exp['volume_mm3'])))
                self.assertEqual(got['triangles'], exp['triangles'])

    def test_hashes_reproducible(self):
        import platform
        expected = json.loads(GOLDEN.read_text())['fixtures']
        same_platform = platform.system() == 'Linux' and platform.machine() == 'x86_64'
        for name, (build, _, _) in corpus().items():
            a, b = measure(build()), measure(build())
            self.assertEqual(a['sha256'], b['sha256'], name)  # same process, same bytes
            if same_platform:
                self.assertEqual(a['sha256'], expected[name]['sha256'], name)

    def test_corrupted_rejected(self):
        data = bytearray(stl([Solid.box(10, 10, 10).to_mesh()]))
        struct.pack_into('<f', data, 84 + 12, float('nan'))
        with self.assertRaises(GeometryQAError): validate_binary_stl(bytes(data))
        data = bytearray(stl([Solid.box(10, 10, 10).to_mesh()])); struct.pack_into('<3f', data, 84 + 12, 99, 99, 99)
        with self.assertRaises(GeometryQAError): validate_binary_stl(bytes(data))


dims = st.floats(min_value=0.2, max_value=200, allow_nan=False, allow_infinity=False)
offs = st.floats(min_value=-50, max_value=50, allow_nan=False, allow_infinity=False)
SEEDS = max(100, int(os.environ.get('MORPHIX_PROPERTY_EXAMPLES', '120')))  # T-P33: never below 100
PROP = settings(max_examples=SEEDS, deadline=None, derandomize=True, suppress_health_check=[HealthCheck.too_slow])


class TP33Properties(unittest.TestCase):
    @PROP
    @given(dims, dims, dims, offs, offs, offs)
    def test_inclusion_exclusion(self, x, y, z, dx, dy, dz):
        a = Solid.box(x, y, z); b = Solid.box(y, z, x).translate(dx, dy, dz)
        u = a.union(b, allow_touching=True); i = a ^ b; d = a - b
        # |A u B| = |A| + |B| - |A n B| and |A - B| = |A| - |A n B|
        self.assertLessEqual(abs(u.volume - (a.volume + b.volume - i.volume)), volume_tolerance(u.volume) * 2)
        self.assertLessEqual(abs(d.volume - (a.volume - i.volume)), volume_tolerance(a.volume) * 2)
        self.assertGreaterEqual(u.volume + 1e-9, max(a.volume, b.volume))

    @PROP
    @given(dims, dims, st.floats(min_value=-360, max_value=360), st.floats(min_value=-360, max_value=360), offs)
    def test_rigid_motion_preserves_volume(self, w, h, rx, rz, t):
        s = Solid.extrude(box(0, 0, w, h).difference(circle(w / 2, h / 2, min(w, h) / 4)), min(w, h) / 2 + .1)
        m = s.rotate(rx, 0, rz).translate(t, -t, t).mirror(0, 1, 0)
        self.assertLessEqual(abs(m.volume - s.volume), volume_tolerance(s.volume))
        self.assertGreater(m.volume, 0)

    @settings(max_examples=SEEDS, deadline=None, derandomize=True, suppress_health_check=[HealthCheck.too_slow])
    @given(st.integers(min_value=0, max_value=2**31 - 1))
    def test_random_csg_valid_and_replayable(self, seed):
        def job(seed):
            rnd = random.Random(seed); s = Solid.box(30, 30, 30, True)
            for _ in range(4):
                op = rnd.choice('+-^'); r = rnd.uniform(2, 14)
                o = Solid.sphere(r) if rnd.random() < .5 else Solid.box(r, r * 1.3, r * .7, True).rotate(rnd.uniform(0, 90), rnd.uniform(0, 90), 0)
                o = o.translate(*(rnd.uniform(-15, 15) for _ in range(3)))
                s = s.union(o, allow_touching=True) if op == '+' else (s - o if op == '-' else s ^ o)
                if s.is_empty: return None
            return s
        first = job(seed)
        if first is None:
            return
        data = stl([first.to_mesh()])
        self.assertEqual(data, stl([job(seed).to_mesh()]))  # replay identical
        validate_binary_stl(data); m = first.to_mesh(); r = inspect(m.vertices, m.faces)
        if not r['approved']:
            Path(os.environ.get('MORPHIX_FAILURE_DIR', tempfile.gettempdir())).joinpath(f'failure_seed_{seed}.stl').write_bytes(data)
        self.assertTrue(r['approved'], f'seed={seed} issues={r["issues"]}')

    @PROP
    @given(st.sampled_from([float('nan'), float('inf'), -1.0, 0.0]))
    def test_invalid_rejected(self, v):
        with self.assertRaises(KernelError): Solid.box(v, 1, 1)
        with self.assertRaises(KernelError): Solid.sphere(v)


if __name__ == '__main__':
    unittest.main()
