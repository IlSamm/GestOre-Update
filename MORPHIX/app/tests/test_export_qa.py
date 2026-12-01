import io, zipfile, unittest, xml.etree.ElementTree as ET
from forma.export_qa import read_export, CORE
from forma.geometry_qa import GeometryQAError, validate_binary_stl
from forma.image_lab import export_3mf, stl
from forma.studio import build
from pathlib import Path
import base64

def mutate(raw,fn):
    out=io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(raw)) as z,zipfile.ZipFile(out,'w') as w:
        for n in z.namelist():
            b=z.read(n)
            if n=='3D/3dmodel.model':
                x=ET.fromstring(b); fn(x); b=ET.tostring(x)
            w.writestr(n,b)
    return out.getvalue()
T=lambda n:'{'+CORE+'}'+n
class ExportQA(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        a=base64.b64encode((Path(__file__).resolve().parents[1]/'web/studio-sample.png').read_bytes()).decode()
        cls.p=dict(mode='image',assets=[{'data':a}],resolution=128,base=4)
        cls.m,cls.mono,_,_=build(cls.p); cls.raw=export_3mf(cls.m)
    def test_compare_volume(self):
        for mode in ['image','keychain','magnet','tray','plate']:
            with self.subTest(mode=mode):
                m,mono,_,_=build(dict(self.p,mode=mode)); q=read_export(export_3mf(m)); v=validate_binary_stl(stl([mono]))['volume_mm3']; self.assertAlmostEqual(q['volume_sum_mm3'],v,delta=max(.02,v*.001)); self.assertEqual(len(q['parts']),len(m))
    def test_unit(self): self.assertRaises(GeometryQAError,read_export,mutate(self.raw,lambda x:x.set('unit','inch')))
    def test_material(self): self.assertRaises(GeometryQAError,read_export,mutate(self.raw,lambda x:next(x.iter(T('object'))).set('pindex','99999')))
    def test_reference(self): self.assertRaises(GeometryQAError,read_export,mutate(self.raw,lambda x:next(x.iter(T('component'))).set('objectid','99999')))
    def test_duplicate_id(self): self.assertRaises(GeometryQAError,read_export,mutate(self.raw,lambda x:next(x.iter(T('object'))).set('id','1')))
    def test_index(self): self.assertRaises(GeometryQAError,read_export,mutate(self.raw,lambda x:next(x.iter(T('triangle'))).set('v1','-1')))
    def test_nan(self): self.assertRaises(GeometryQAError,read_export,mutate(self.raw,lambda x:next(x.iter(T('vertex'))).set('x','nan')))
    def test_bad_zip(self): self.assertRaises(GeometryQAError,read_export,b'no zip')
    def test_transform(self): self.assertRaises(GeometryQAError,read_export,mutate(self.raw,lambda x:next(x.iter(T('component'))).set('transform','1 0 0 0 1 0 0 0 1 0 0 5')))
    def test_unknown_mode(self):
        from forma.engine import DesignError
        self.assertRaises(DesignError,build,dict(self.p,mode='plate',shape='bad'))
        self.assertRaises(DesignError,build,dict(self.p,assets=[dict(self.p['assets'][0],background='bad')]))

    def test_writer_enforces_reader(self):
        from unittest.mock import patch
        from forma.engine import DesignError
        with patch('forma.export_qa.read_export', side_effect=GeometryQAError('rilettura fallita')) as reader:
            with self.assertRaises(DesignError):
                export_3mf(self.m)
            reader.assert_called_once()
