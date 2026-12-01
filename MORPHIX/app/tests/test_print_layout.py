import unittest
from forma.print_layout import Bed,Part,arrange,fits

class PrintLayoutTests(unittest.TestCase):
    def test_bed_limit(self):
        b=Bed(200,200,180,5,5)
        self.assertTrue(fits(b,Part('ok',190,190,180)))
        self.assertFalse(fits(b,Part('wide',191,190,180)))
        self.assertFalse(fits(b,Part('high',190,190,181)))
    def test_pack(self):
        b=Bed(100,100,100,5,5); p=[Part(str(i),40,40,10) for i in range(4)]
        a=arrange(b,p); self.assertEqual(len(a['plates']),1); self.assertEqual(len(a['plates'][0]),4); self.assertFalse(a['unplaced']); self.assertEqual(a,arrange(b,p[::-1]))
    def test_rotation(self):
        b=Bed(100,70,100,5,5); p=Part('rot',55,85,10)
        self.assertFalse(fits(b,p)); self.assertTrue(fits(b,p,90)); self.assertEqual(arrange(b,[p])['plates'][0][0]['rotation_deg'],90)
        self.assertFalse(arrange(b,[Part('locked',55,85,10,False)])['plates'])
    def test_limits(self):
        b=Bed(100,100,100,5,5); p=[Part('a',90,90,1),Part('b',90,90,1),Part('bad',101,20,2)]
        r=arrange(b,p,max_plates=1); self.assertEqual(len(r['plates']),1); self.assertEqual({x['reason'] for x in r['unplaced']},{'PLATE_LIMIT','OUTSIDE_BUILD_VOLUME'})
        self.assertEqual(len(arrange(b,p)['plates']),2)
    def test_bad_inputs(self):
        for v in [float('nan'),float('inf'),0,-1,True,'20']:
            with self.subTest(v=v): self.assertRaises(ValueError,Bed,v,100,100)
        self.assertRaises(ValueError,Bed,10,10,100,5)
        self.assertRaises(ValueError,arrange,Bed(100,100,100),[Part('a',1,1,1)]*2)
        self.assertRaises(ValueError,arrange,Bed(100,100,100),[],max_plates=0)
    def test_empty(self):
        self.assertEqual(arrange(Bed(100,100,100),[])['plates'],[])


class PlateMeshes(unittest.TestCase):
    def test_recipe_parts_on_bed(self):
        from forma import recipes as R
        from forma.print_layout import plate_meshes, PRINTERS
        from forma.geometry_qa import validate
        res = R.run('box.lid', {'width': 150, 'depth': 100}, qa=False)
        for pid in ('bambu-a1-mini', 'bambu-x1c'):
            plates, rep = plate_meshes(res['meshes'], pid); bed = PRINTERS[pid]['bed']
            placed = [m for pl in plates for m in pl]
            self.assertEqual(len(placed) + len(rep['unplaced']), 2)
            for m in placed:
                xs, ys, zs = zip(*m.vertices)
                self.assertGreaterEqual(min(xs), bed.margin - 1e-9); self.assertLessEqual(max(xs), bed.width - bed.margin + 1e-9)
                self.assertGreaterEqual(min(ys), bed.margin - 1e-9); self.assertLessEqual(max(ys), bed.depth - bed.margin + 1e-9)
                self.assertAlmostEqual(min(zs), 0, places=9)
                validate(m.vertices, m.faces, weld=True)  # rigid motion keeps a valid solid
        big = R.run('box.lid', {'width': 250, 'depth': 250, 'height': 40}, qa=False)
        _, rep = plate_meshes(big['meshes'], 'bambu-a1-mini')
        self.assertEqual({u['reason'] for u in rep['unplaced']}, {'OUTSIDE_BUILD_VOLUME'})
        with self.assertRaises(ValueError): plate_meshes(res['meshes'], 'nope')
