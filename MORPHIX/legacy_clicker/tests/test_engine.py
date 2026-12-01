import base64, io, unittest, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
import trimesh
from forma.engine import build, export_zip, three_mf, DesignError
IMAGE=base64.b64encode((Path(__file__).parents[1]/'examples/face.png').read_bytes()).decode()
class TestEngine(unittest.TestCase):
    def verify(self,p):
        meshes,_=build(p)
        for m in meshes:
            t=trimesh.Trimesh(vertices=m.vertices,faces=m.faces,process=False)
            self.assertTrue(t.is_watertight,m.name); self.assertTrue(t.is_winding_consistent,m.name); self.assertGreater(t.volume,0,m.name)
        return meshes
    def test_standard(self):
        for shape in ['round','circle']:
            for lug in [False,True]:
                with self.subTest(shape=shape,lug=lug): self.verify({'shape':shape,'keyring':lug})
    def test_image(self):
        for shape in ['round','circle','silhouette']:
            with self.subTest(shape=shape): self.assertGreater(len(self.verify({'shape':shape,'image':IMAGE,'keyring':True})),2)
    def test_dimensions(self):
        m=self.verify({'width':50,'height':40})[0]; self.assertAlmostEqual(max(v[0] for v in m.vertices)-min(v[0] for v in m.vertices),50); self.assertAlmostEqual(max(v[1] for v in m.vertices)-min(v[1] for v in m.vertices),40)
    def test_3mf(self):
        m=self.verify({'image':IMAGE}); ns={'c':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'}
        with zipfile.ZipFile(io.BytesIO(three_mf(m))) as z:
            self.assertIsNone(z.testzip()); root=ET.fromstring(z.read('3D/3dmodel.model')); self.assertEqual(root.attrib['unit'],'millimeter'); self.assertEqual(len(root.findall('c:build/c:item',ns)),2)
            self.assertEqual(len(root.findall('c:resources/c:object/c:components/c:component',ns)),len(m)-1)
    def test_stl(self):
        m=self.verify({'image':IMAGE})
        with zipfile.ZipFile(io.BytesIO(export_zip(m))) as z:
            for n in ['base.stl','pulsante.stl','rilievo_1.stl']:
                t=trimesh.load(io.BytesIO(z.read(n)),file_type='stl'); self.assertTrue(t.is_watertight); self.assertGreater(t.volume,0)
    def test_invalid(self):
        for p in [{'width':3},{'shape':'silhouette'},{'image':'bad'},{'shape':'unknown'},{'width':float('nan')}]:
            with self.subTest(p=p),self.assertRaises(DesignError): build(p)
if __name__=='__main__': unittest.main()
