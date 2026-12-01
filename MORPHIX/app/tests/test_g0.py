import io, math, struct, unittest, zipfile, xml.etree.ElementTree as ET
import trimesh
from shapely.geometry import box, MultiPolygon, Polygon
from shapely.ops import unary_union
from forma.engine import circle, circle_quad_segs, stl, DesignError
from forma.image_lab import extrude, extrude_separate, export_3mf
from forma.geometry_qa import validate, validate_binary_stl, GeometryQAError

def fixtures():
    return [
        ('quadrato',box(0,0,10,10),2,200),
        ('rettangolo',box(0,0,40,20),2,1600),
        ('concavo',box(0,0,20,20).difference(box(10,10,20,20)),2,600),
        ('foro',box(0,0,20,20).difference(box(5,5,15,15)),3,900),
        ('due fori',box(0,0,30,20).difference(unary_union([box(2,2,7,7),box(20,5,25,15)])),2,1050),
        ('isole',MultiPolygon([box(0,0,10,10),box(20,0,30,10)]),2,400),
        ('isola nel foro',MultiPolygon([box(0,0,20,20).difference(box(3,3,17,17)),box(8,8,12,12)]),2,440),
        ('parete 0.2',box(0,0,20,20).difference(box(.2,.2,19.8,19.8)),2,31.68),
        *[(f'cerchio D{2*r}',circle(0,0,r),2,math.pi*r*r*2) for r in (2.5,15,50)],
        ('anello',circle(0,0,10).difference(circle(0,0,5)),2,150*math.pi),
    ]

def independent(data):
    return trimesh.load(io.BytesIO(data),file_type='stl',force='mesh')

class G0(unittest.TestCase):
    def test_analytic_profiles(self):
        for name,g,h,expected in fixtures():
            with self.subTest(name=name):
                mesh=extrude(name,'#aaaaaa',g,0,h); m=independent(stl([mesh]))
                self.assertTrue(m.is_watertight); self.assertTrue(m.is_winding_consistent)
                self.assertGreater(m.volume,0); self.assertLessEqual(abs(m.volume-expected),max(.01,.001*expected))
                x0,y0,x1,y1=g.bounds
                for actual,target in zip(m.extents,(x1-x0,y1-y0,h)): self.assertAlmostEqual(actual,target,delta=.001)
    def test_tangent_blocked_and_split(self):
        g=MultiPolygon([box(0,0,10,10),box(10,10,20,20)])
        with self.assertRaisesRegex(DesignError,'contatto'): extrude('tangent','#aaaabb',g,0,2)
        parts=extrude_separate('tangent','#aaaabb',g,0,2)
        self.assertEqual(len(parts),2)
        for m in parts:
            t=independent(stl([m])); self.assertTrue(t.is_watertight); self.assertAlmostEqual(t.volume,200)
        with self.assertRaises(DesignError): stl(parts)
    def test_curve_budget(self):
        for r in (2.5,15,50):
            n=4*circle_quad_segs(r); a=2*math.pi/n
            self.assertLessEqual(r*(1-math.cos(math.pi/n)),.02)
            self.assertLessEqual(1-math.sin(a)/a,.001)
    def test_invalid_curve(self):
        for v in (0,-1,float('nan'),float('inf')):
            with self.assertRaises(DesignError): circle_quad_segs(v)
    def test_invalid_profile(self):
        with self.assertRaises(DesignError): extrude('bowtie','#000000',Polygon([(0,0),(1,1),(1,0),(0,1)]),0,2)
    def test_bad_height(self):
        for z in (0,-1,float('nan')):
            with self.assertRaises(DesignError): extrude('test','#000000',box(0,0,1,1),0,z)
    def setUp(self): self.m=extrude('cube','#cccccc',box(0,0,2,2),0,2)
    def test_open(self):
        with self.assertRaises(GeometryQAError): validate(self.m.vertices,self.m.faces[:-1])
    def test_duplicate(self):
        with self.assertRaisesRegex(GeometryQAError,'duplicata'): validate(self.m.vertices,self.m.faces+[self.m.faces[0]])
    def test_negative(self):
        with self.assertRaisesRegex(GeometryQAError,'Volume'): validate(self.m.vertices,[f[::-1] for f in self.m.faces])
    def test_degenerate(self):
        with self.assertRaisesRegex(GeometryQAError,'degenere'): validate(self.m.vertices,[[0,0,1]]+self.m.faces)
    def test_index(self):
        with self.assertRaisesRegex(GeometryQAError,'Indice'): validate(self.m.vertices,[[0,1,999]]+self.m.faces)
    def test_nonfinite(self):
        vs=self.m.vertices[:]; vs[0]=(float('nan'),0,0)
        with self.assertRaisesRegex(GeometryQAError,'finite'): validate(vs,self.m.faces)
    def test_vertex_fan(self):
        other=extrude('other','#000000',box(2,2,4,4),2,4)
        vs=self.m.vertices+other.vertices; off=len(self.m.vertices); fs=self.m.faces+[[i+off for i in f] for f in other.faces]
        with self.assertRaisesRegex(GeometryQAError,'Fan'): validate(vs,fs,weld=True)
    def test_float32_collapse(self):
        m=extrude('far','#000000',box(100000000,100000000,100000001,100000001),0,2)
        with self.assertRaises(DesignError): stl([m])
    def test_truncated_stl(self):
        with self.assertRaises(GeometryQAError): validate_binary_stl(stl([self.m])[:-1])
    def test_3mf_independent(self):
        b=export_3mf([self.m]); z=zipfile.ZipFile(io.BytesIO(b)); self.assertIsNone(z.testzip())
        root=ET.fromstring(z.read('3D/3dmodel.model')); ns={'m':root.tag[1:].split('}')[0]}
        for obj in root.findall('.//m:mesh',ns):
            vs=[[float(v.get(k)) for k in ('x','y','z')] for v in obj.findall('m:vertices/m:vertex',ns)]
            fs=[[int(f.get(k)) for k in ('v1','v2','v3')] for f in obj.findall('m:triangles/m:triangle',ns)]
            m=trimesh.Trimesh(vertices=vs,faces=fs,process=False)
            self.assertTrue(m.is_watertight); self.assertTrue(m.is_winding_consistent); self.assertAlmostEqual(m.volume,8)
    def test_invalid_3mf_rejected(self):
        self.m.faces.pop()
        with self.assertRaises(DesignError): export_3mf([self.m])
