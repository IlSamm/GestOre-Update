import unittest
from forma.procedural import terrain_solid
from forma.engine import stl, DesignError
from forma.geometry_qa import validate_binary_stl

class TerrainTests(unittest.TestCase):
    def test_flat(self):
        m=terrain_solid([[0,0],[0,0]],20,30,2)
        self.assertAlmostEqual(validate_binary_stl(stl([m]))['volume_mm3'],1200)
    def test_linear_ramp(self):
        m=terrain_solid([[0,4],[0,4]],20,30,2,2)
        self.assertAlmostEqual(validate_binary_stl(stl([m]))['volume_mm3'],3600)
        self.assertEqual(max(v[2] for v in m.vertices),10)
    def test_rectangular_grid(self):
        m=terrain_solid([[0,1,2],[3,4,5],[2,0,1],[1,2,3]],12,9)
        self.assertGreater(validate_binary_stl(stl([m]))['volume_mm3'],216)
        self.assertEqual(max(v[0] for v in m.vertices),12)
        self.assertEqual(max(v[1] for v in m.vertices),9)
    def test_repeatability(self):
        args=([[0,2,1],[4,0,3]],12,20)
        self.assertEqual(stl([terrain_solid(*args)]),stl([terrain_solid(*args)]))
    def test_invalid_grid(self):
        for grid in ([], [[0]], [[0,0],[0]], [[0,float('nan')],[0,0]], [[0,-1],[0,0]], [[0,True],[0,0]], [[0,0]]*129):
            with self.subTest(grid=str(grid)[:80]): self.assertRaises(DesignError,terrain_solid,grid,20,20)
    def test_invalid_dimensions(self):
        for w,d,b,s in ((0,20,2,1),(20,20,0,1),(20,float('inf'),2,1),(20,20,2,0),(20,20,2,101)):
            self.assertRaises(DesignError,terrain_solid,[[0,0],[0,0]],w,d,b,s)
        self.assertRaises(DesignError,terrain_solid,[[1000,0],[0,0]],20,20,2,1)
