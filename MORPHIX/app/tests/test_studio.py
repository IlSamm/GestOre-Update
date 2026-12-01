import unittest,base64,io,zipfile
from PIL import Image,ImageDraw
from forma.studio import build,compose,parts_zip,DesignError
from forma.image_lab import export_3mf,stl
from forma.geometry_qa import validate_binary_stl,validate

def asset(fmt='PNG',col='red',**kw):
    im=Image.new('RGB',(64,64),'white'); ImageDraw.Draw(im).rectangle((8,8,55,55),fill=col); b=io.BytesIO(); im.save(b,format=fmt); return {'data':base64.b64encode(b.getvalue()).decode(),'background':'border','threshold':25,**kw}
class StudioTests(unittest.TestCase):
    def payload(self,mode='image',**kw): return dict(mode=mode,assets=[asset()],resolution=128,base=4,**kw)
    def test_formats(self):
        for fmt in ['PNG','JPEG','WEBP','BMP','TIFF','AVIF']:
            with self.subTest(fmt=fmt):
                p=self.payload(); p['assets']=[asset(fmt)]; b,orig=compose(p); self.assertEqual(orig,[[64,64]]); self.assertTrue(b)
    def test_multi(self):
        p=self.payload(); p['assets']=[asset(col='red',x=-.25,scale=.4),asset(col='blue',x=.25,scale=.4)]; m,mono,pal,s=build(p); self.assertEqual(len(s['originals']),2); self.assertGreaterEqual(len(pal),2); self.assertEqual(s['resolution'],[128,128]); self.assertAlmostEqual(max(s['dimensions'][:2]),60,delta=.5)
    def test_layers(self):
        p=self.payload(); p['assets']=[asset(rotation=90,flip=True,brightness=.8,crop=[.1,.1,.9,.9],opacity=.8),asset(visible=False)]; self.assertEqual(len(compose(p)[1]),2)
    def test_resolution(self):
        p=self.payload(); p['resolution']=512; self.assertEqual(build(p)[3]['resolution'],[512,512])
    def test_generators(self):
        for mode in ['image','keychain','magnet','tray','plate']:
            with self.subTest(mode=mode):
                m,mono,pal,s=build(self.payload(mode)); v=validate_binary_stl(stl([mono]))['volume_mm3']; total=sum(validate(x.vertices,x.faces,weld=True)['volume_mm3'] for x in m); self.assertAlmostEqual(v,total,delta=max(.02,total*.001)); self.assertGreater(v,0); self.assertIsNone(zipfile.ZipFile(io.BytesIO(export_3mf(m))).testzip()); z=zipfile.ZipFile(io.BytesIO(parts_zip(m))); self.assertEqual(len(z.namelist()),len(m)); [validate_binary_stl(z.read(n)) for n in z.namelist()]
    def test_holes(self):
        a=build(self.payload('plate',holes=True)); b=build(self.payload('plate')); self.assertLess(validate_binary_stl(stl([a[1]]))['volume_mm3'],validate_binary_stl(stl([b[1]]))['volume_mm3'])
    def test_reject(self):
        for p in [dict(mode='image',assets=[]),self.payload('magnet',depth=8),self.payload('plate',size=10,height=10,holes=True),dict(mode='flexi'),dict(mode='image',assets=[asset(crop=[.8,0,.2,1])])]:
            with self.subTest(p=p.get('mode')): self.assertRaises(DesignError,build,p)
    def test_shipped_sample(self):
        from pathlib import Path
        p=self.payload(); p['assets']=[{'data':base64.b64encode((Path(__file__).resolve().parents[1]/'web/studio-sample.png').read_bytes()).decode(),'scale':.85}];p['resolution']=512; self.assertGreater(build(p)[3]['triangles'],100)
