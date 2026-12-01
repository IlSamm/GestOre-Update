import base64,io,unittest,zipfile,struct,xml.etree.ElementTree as ET
from PIL import Image,ImageDraw
from forma.image_lab import analyze,build_image,export_3mf,stl,foreground,DesignError

def payload(im,**opts):
    b=io.BytesIO(); im.save(b,format='PNG'); return dict(image=base64.b64encode(b.getvalue()).decode(),**opts)
def figure():
    im=Image.new('RGBA',(256,256)); d=ImageDraw.Draw(im); d.ellipse((24,24,231,231),fill='#9ee980'); d.ellipse((70,70,185,185),fill='#13181d'); d.ellipse((104,104,151,151),fill='#f4c667'); return im
class Tests(unittest.TestCase):
    def test_dimensions(self):
        m,mono,p,s=build_image(payload(figure(),size=80,base=3,top=.8)); self.assertAlmostEqual(max(s['width'],s['height']),80,delta=.25); self.assertEqual(s['thickness'],3.8); self.assertEqual(len(p),3)
    def test_partition(self):
        s,r,p,_=analyze(payload(figure())); self.assertAlmostEqual(sum(g.area for _,_,g in r),s.area,places=6)
        for i,(_,_,g) in enumerate(r):
            for _,_,other in r[i+1:]: self.assertLess(g.intersection(other).area,1e-7)
    def test_border_preserves_internal_white(self):
        im=Image.new('RGBA',(80,80),'white'); d=ImageDraw.Draw(im); d.rectangle((10,10,69,69),fill='black'); d.rectangle((25,25,54,54),fill='white'); mask=foreground(im,'border',20); self.assertFalse(mask[0]); self.assertTrue(mask[40*80+40]); build_image(payload(im,background='border',threshold=20))
    def test_hole(self):
        im=Image.new('RGBA',(100,100)); d=ImageDraw.Draw(im); d.ellipse((5,5,95,95),fill='red'); d.ellipse((30,30,70,70),fill=(0,0,0,0)); s,_,_,_=analyze(payload(im)); self.assertEqual(len(s.interiors),1); build_image(payload(im))
    def test_islands(self):
        im=Image.new('RGBA',(100,100)); d=ImageDraw.Draw(im); d.rectangle((10,10,30,30),fill='red'); d.rectangle((60,60,90,90),fill='blue'); _,_,_,s=build_image(payload(im)); self.assertEqual(s['islands'],2)
    def test_recolor(self):
        p=payload(figure()); _,_,pal,_=build_image(p); k=pal[0]['id']; m,_,new,_=build_image(dict(p,palette={k:'#123456'})); self.assertEqual(new[0]['color'],'#123456'); self.assertIn('#123456',[x.color for x in m])
    def test_stl_3mf(self):
        m,mono,p,s=build_image(payload(figure())); b=stl([mono]); self.assertEqual(len(b),84+50*struct.unpack_from('<I',b,80)[0]); z=zipfile.ZipFile(io.BytesIO(export_3mf(m))); self.assertIsNone(z.testzip()); root=ET.fromstring(z.read('3D/3dmodel.model')); ns={'m':root.tag.split('}')[0][1:]}; self.assertEqual(root.attrib['unit'],'millimeter'); self.assertEqual(len(root.findall('.//m:component',ns)),len(m)); self.assertEqual(len(root.findall('.//m:build/m:item',ns)),1)
    def test_blank(self):
        with self.assertRaises(DesignError): build_image(payload(Image.new('RGBA',(40,40))))
    def test_invalid_options(self):
        with self.assertRaises(DesignError): build_image(payload(figure(),size=0))
if __name__=='__main__': unittest.main()
