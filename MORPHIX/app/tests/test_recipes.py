"""T-R01 Procedural Engine contract + per-recipe geometric acceptance."""
import math, unittest
from forma import recipes as R
from forma.engine import DesignError, stl
from forma.kernel import Solid


class TR01Engine(unittest.TestCase):
    def test_catalog_schema(self):
        cat = R.catalog(); ids = [c['id'] for c in cat]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertGreaterEqual(len(ids), 6)
        for c in cat:
            for p in c['params']:
                self.assertIn(p['kind'], ('number', 'integer', 'choice', 'bool', 'seed', 'color'))
                if p['kind'] in ('number', 'integer', 'seed'):
                    self.assertLessEqual(p['min'], p['default']); self.assertLessEqual(p['default'], p['max'])

    def test_param_validation(self):
        for bad in ({'teeth': 7}, {'teeth': 20.5}, {'module': float('nan')}, {'module': True}, {'color': 'red'}, {'unknown': 1}):
            with self.assertRaises(DesignError): R.run('gear.spur', bad, qa=False)
        with self.assertRaises(DesignError): R.run('nope', {})
        with self.assertRaises(DesignError): R.run('gear.spur', [], qa=False)

    def test_hash_and_determinism(self):
        a = R.run('terrain.noise', {'seed': 3, 'resolution': 24}, qa=False); b = R.run('terrain.noise', {'seed': 3, 'resolution': 24}, qa=False)
        c = R.run('terrain.noise', {'seed': 4, 'resolution': 24}, qa=False)
        self.assertEqual(a['inputHash'], b['inputHash']); self.assertNotEqual(a['inputHash'], c['inputHash'])
        self.assertEqual(stl(a['meshes']), stl(b['meshes'])); self.assertNotEqual(stl(a['meshes']), stl(c['meshes']))
        self.assertEqual(R.canonical_params(R.REGISTRY['gear.spur'], {})['teeth'], 20)


class TRecipes(unittest.TestCase):
    def test_all_defaults_approved(self):
        for rid in R.REGISTRY:
            if rid == 'lattice.gyroid':
                continue  # covered below with a smaller block
            with self.subTest(rid=rid):
                r = R.run(rid, {}); self.assertTrue(r['approved'], (r['parts'], r['checks']))

    def test_gear_geometry(self):
        for m, z in ((1.0, 12), (1.5, 20), (2.0, 41)):
            r = R.run('gear.spur', {'module': m, 'teeth': z, 'hub': 0})
            self.assertTrue(r['approved'], r['checks'])
            tip = [c for c in r['checks'] if c['name'].startswith('Diametro di testa')][0]
            self.assertAlmostEqual(tip['value'], m * (z + 2), delta=.05)
            self.assertEqual([c for c in r['checks'] if c['name'] == 'Denti contati'][0]['value'], z)
            self.assertEqual(r['parts'][0]['genus'], 1)  # one bore
        with self.assertRaises(DesignError): R.run('gear.spur', {'module': 1, 'teeth': 10, 'bore': 12})

    def test_box_lid_fit(self):
        for c in (.1, .25, .6):
            r = R.run('box.lid', {'clearance': c})
            gap = [x for x in r['checks'] if x['name'].startswith('Gioco')][0]['value']
            self.assertAlmostEqual(gap, c, delta=.01); self.assertTrue(r['approved'])
        with self.assertRaises(DesignError): R.run('box.lid', {'width': 20, 'depth': 20, 'wall': 9})

    def test_hinge_clearances(self):
        r = R.run('hinge.pip', {'clearance': .3, 'gap': .5})
        self.assertTrue(r['approved'], r['checks'])
        gap = [x for x in r['checks'] if x['name'].startswith('Gioco')][0]['value']
        self.assertAlmostEqual(gap, .3, delta=.02)
        self.assertEqual([p['components'] for p in r['parts']], [1, 1])

    def test_vase_hollow(self):
        r = R.run('vase.twist', {'height': 60, 'radius': 20, 'twist': 120})
        self.assertTrue(r['approved'])
        outer_only = R.run('vase.twist', {'height': 60, 'radius': 20, 'twist': 120, 'wall': 9.9}, qa=False)
        self.assertLess(r['stats']['volume_mm3'], outer_only['stats']['volume_mm3'])

    def test_gyroid_small(self):
        r = R.run('lattice.gyroid', {'x': 15, 'y': 15, 'z': 12, 'cell': 6, 'thickness': 1})
        self.assertTrue(r['approved'], (r['parts'], r['checks']))

    def test_terrain_bounds(self):
        r = R.run('terrain.noise', {'width': 50, 'depth': 40, 'relief': 10, 'base': 2, 'resolution': 32})
        dx, dy, dz = r['stats']['dimensions']
        self.assertAlmostEqual(dx, 50, delta=1e-6); self.assertAlmostEqual(dy, 40, delta=1e-6); self.assertAlmostEqual(dz, 12, delta=1e-6)


if __name__ == '__main__':
    unittest.main()
