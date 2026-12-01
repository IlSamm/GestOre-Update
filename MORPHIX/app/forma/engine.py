from __future__ import annotations
import base64, io, math, struct, zipfile, xml.etree.ElementTree as ET
from collections import defaultdict
from PIL import Image, ImageOps
from shapely import constrained_delaunay_triangles, make_valid
from shapely.geometry import Polygon, MultiPolygon, GeometryCollection, Point, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

from .geometry_qa import validate_binary_stl, GeometryQAError

class DesignError(ValueError): pass

def circle_quad_segs(radius, chord_error=.02, relative_area_error=.001):
    """Quarter segment count satisfying both sagitta and regular polygon area error."""
    if not all(math.isfinite(x) and x>0 for x in (radius,chord_error,relative_area_error)):
        raise DesignError("Parametri curva non validi.")
    # stable form of acos(1-e/R) for small errors
    ratio=min(1.,chord_error/(2*radius))
    if ratio==0: raise DesignError("Tolleranza curva troppo piccola.")
    n=max(4,math.ceil(math.pi/(2*math.asin(math.sqrt(ratio)))))
    n=4*math.ceil(n/4)
    while n<=16384:
        a=2*math.pi/n
        if 1-math.sin(a)/a<=relative_area_error: return n//4
        n+=4
    raise DesignError("Budget di triangolazione superato.")

def circle(x,y,radius, chord_error=.02,relative_area_error=.001):
    return Point(x,y).buffer(radius,quad_segs=circle_quad_segs(radius,chord_error,relative_area_error))

def polygons(g):
    if g.is_empty: return
    if isinstance(g, Polygon): yield orient(g, sign=1.0)
    elif hasattr(g, 'geoms'):
        for p in g.geoms: yield from polygons(p)

def clean(g):
    return unary_union(list(polygons(make_valid(g))))

def rounded(w,h,r):
    r=min(r,w/2-.01,h/2-.01)
    return box(-w/2+r,-h/2+r,w/2-r,h/2-r).buffer(r,quad_segs=circle_quad_segs(r))

def square(w,h=None): return box(-w/2,-(h or w)/2,w/2,(h or w)/2)

class Mesh:
    def __init__(self,name,color): self.name=name; self.color=color; self.vertices=[]; self.faces=[]; self._idx={}
    def tri(self,*pts):
        ids=[]
        for pt in pts:
            key=tuple(round(float(x),7) for x in pt)
            if key not in self._idx: self._idx[key]=len(self.vertices); self.vertices.append(key)
            ids.append(self._idx[key])
        if len(set(ids))==3: self.faces.append(ids)
    def horizontal(self,g,z,up):
        for p in polygons(g):
            for t in constrained_delaunay_triangles(p).geoms:
                xy=list(orient(t,sign=1).exterior.coords)[:3]
                pts=[(x,y,z) for x,y in xy]
                self.tri(*(pts if up else pts[::-1]))
    def sides(self,g,z0,z1):
        for p in polygons(g):
            for ring in [p.exterior,*p.interiors]:
                coords=list(ring.coords)
                for (x,y),(u,v) in zip(coords,coords[1:]):
                    a,b,c,d=(x,y,z0),(u,v,z0),(u,v,z1),(x,y,z1)
                    self.tri(a,b,c); self.tri(a,c,d)
    def data(self): return dict(name=self.name,color=self.color,vertices=self.vertices,faces=self.faces)

def layered(name,color,layers):
    """Each layer is (z0,z1,polygon). Internal faces omitted."""
    mesh=Mesh(name,color)
    for i,(z0,z1,g) in enumerate(layers):
        prev=layers[i-1][2] if i else GeometryCollection()
        nxt=layers[i+1][2] if i+1<len(layers) else GeometryCollection()
        mesh.horizontal(g.difference(prev),z0,False)
        mesh.sides(g,z0,z1)
        mesh.horizontal(g.difference(nxt),z1,True)
    if not mesh.faces: raise DesignError('Geometria vuota.')
    return mesh

def image_regions(data,w,h,colors,remove_bg):
    if not data: return [],None
    try:
        raw=base64.b64decode(data.split(',')[-1],validate=True)
        if len(raw)>6_000_000: raise DesignError('Immagine troppo grande (max 6 MB).')
        im=Image.open(io.BytesIO(raw));
        if im.width*im.height>20_000_000: raise DesignError('Immagine oltre 20 megapixel.')
        im=ImageOps.exif_transpose(im).convert('RGBA'); im.thumbnail((80,80),Image.Resampling.LANCZOS)
    except DesignError: raise
    except Exception as e: raise DesignError('Immagine non leggibile (usa PNG, JPEG o WEBP).') from e
    iw,ih=im.size; pix=im.load(); bg=pix[0,0][:3]
    q=im.convert('RGB').quantize(colors=colors,method=Image.Quantize.MEDIANCUT); qp=q.load(); palette=q.getpalette(); runs=defaultdict(list)
    scale=min((w-5)/iw,(h-5)/ih)
    def idx(x,y):
        r,g,b,a=pix[x,y]
        if a<128 or (remove_bg and sum((a-b)**2 for a,b in zip((r,g,b),bg))<35**2): return -1
        return qp[x,y]
    for y in range(ih):
        x=0
        while x<iw:
            k=idx(x,y); end=x+1
            while end<iw and idx(end,y)==k: end+=1
            if k>=0: runs[k].append(box((x-iw/2)*scale,(ih/2-y-1)*scale,(end-iw/2)*scale,(ih/2-y)*scale))
            x=end
    result=[]
    for k,rects in runs.items():
        g=clean(unary_union(rects)); col='#'+''.join(f'{v:02x}' for v in palette[3*k:3*k+3]);
        if not g.is_empty: result.append((col,g))
    if not result: raise DesignError('Nessun soggetto rimasto: disattiva la rimozione dello sfondo.')
    return result,clean(unary_union([g for _,g in result]))

def number(p,k,default,lo,hi):
    try: v=float(p.get(k,default))
    except (ValueError,TypeError): raise DesignError(f'Valore non valido: {k}')
    if not math.isfinite(v) or not lo<=v<=hi: raise DesignError(f'{k}: intervallo {lo}–{hi}.')
    return v

def color(p,k,d):
    c=str(p.get(k,d));
    if len(c)!=7 or c[0]!='#' or any(x not in '0123456789abcdefABCDEF' for x in c[1:]): raise DesignError('Colore non valido.')
    return c

def build(p):
    w=number(p,'width',42,24,100); h=number(p,'height',38,24,100); clearance=number(p,'clearance',.15,0,.45); relief=number(p,'relief',.6,.2,2); colors=int(number(p,'colors',4,2,6)); basecol=color(p,'baseColor','#353b45'); capcol=color(p,'capColor','#a5ef8d')
    regions, silhouette=image_regions(p.get('image'),w,h,colors,bool(p.get('removeBg')))
    shape=p.get('shape','round'); warnings=[]
    if shape=='circle': outline=Point(0,0).buffer(min(w,h)/2,quad_segs=32)
    elif shape=='silhouette':
        if silhouette is None: raise DesignError('Carica un’immagine per usare la sagoma.')
        outline=clean(silhouette.buffer(2,quad_segs=4));
        if len(list(polygons(outline)))!=1: raise DesignError('Sagoma disconnessa: usa una base standard.')
    elif shape=='round': outline=rounded(w,h,5)
    else: raise DesignError('Forma non supportata.')
    lower=square(16.8+2*clearance); aperture=square(14+2*clearance)
    if not outline.covers(lower.buffer(2)): raise DesignError('La sagoma non contiene la sede switch con pareti da 2 mm. Aumenta le dimensioni o usa una forma standard.')
    if p.get('keyring'):
        x=outline.bounds[2]; lug=Point(x+2.5,0).buffer(5,quad_segs=20); hole=Point(x+4,0).buffer(2,quad_segs=20)
        if outline.intersection(lug).area<3: raise DesignError('Asola non collegata alla sagoma.')
        if not hole.intersection(outline).is_empty: raise DesignError('Asola non valida.')
        outer=clean(outline.union(lug).difference(hole))
    else: outer=outline
    base=layered('Base',basecol,[(0,2,outer),(2,8.5,outer.difference(lower)),(8.5,10,outer.difference(aperture))])
    capoutline=clean(outline.buffer(-.65)); boss=Point(0,0).buffer(4.4,quad_segs=24)
    if not capoutline.covers(boss): raise DesignError('Pulsante troppo piccolo per la sede stelo.')
    # Approximate Cherry MX compatible cross, calibration required. Socket is blind.
    cross=clean(square(4.1+2*clearance,1.25+2*clearance).union(square(1.25+2*clearance,4.1+2*clearance)))
    cap=layered('Pulsante',capcol,[(0,3.7,boss.difference(cross)),(3.7,4.3,boss),(4.3,6.5,capoutline)])
    meshes=[base,cap]
    for i,(col,g) in enumerate(regions):
        clipped=clean(g.intersection(capoutline.buffer(-.25)))
        if clipped.is_empty: continue
        # avoid diagonal-only connections in raster islands; tiny inward gap improves manifoldness.
        clipped=clean(clipped.buffer(-.025,join_style=2))
        if not clipped.is_empty: meshes.append(layered(f'Colore {i+1}',col,[(6.5,6.5+relief,clipped)]))
    warnings.extend(['Profilo MX generico NON calibrato: verifica dimensioni e ritenzione sullo switch reale.', 'Pulsante e base sono separati. Lo switch fisico non è incluso nel file.', 'Verifica orientamento, supporti e adesione nel slicer; nessuna stampa fisica eseguita.', 'Anteprima assemblata illustrativa: corsa e posizione dello switch non simulate.'])
    if regions: warnings.append('Immagine raster ridotta a 80 px per lato e quantizzata; dettagli sottili possono scomparire. I rilievi sono parti 3MF separate.')
    for mesh in meshes:
        edges=defaultdict(list)
        for a,b,c in mesh.faces:
            for u,v in ((a,b),(b,c),(c,a)): edges[tuple(sorted((u,v)))].append(u<v)
        if any(len(d)!=2 or d[0]==d[1] for d in edges.values()):
            raise DesignError(f"Geometria non chiusa o incoerente: {mesh.name}. Semplifica immagine o cambia forma.")
    return meshes,warnings

def stl(meshes):
    faces=sum(len(m.faces) for m in meshes); out=io.BytesIO(); out.write(b'MORPHIX G0 experimental'.ljust(80,b'\0')); out.write(struct.pack('<I',faces))
    for m in meshes:
        for f in m.faces:
            pts=[m.vertices[i] for i in f]; a,b,c=pts; u=[b[i]-a[i] for i in range(3)]; v=[c[i]-a[i] for i in range(3)]; n=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]]; norm=math.sqrt(sum(x*x for x in n)) or 1
            out.write(struct.pack('<12fH',*(x/norm for x in n),*a,*b,*c,0))
    data=out.getvalue()
    try: validate_binary_stl(data)
    except GeometryQAError as e: raise DesignError(f"STL bloccato: {e}") from e
    return data

def three_mf(meshes):
    ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'; ET.register_namespace('',ns)
    def tag(t):return '{'+ns+'}'+t
    model=ET.Element(tag('model'),{'unit':'millimeter','xml:lang':'it-IT'}); resources=ET.SubElement(model,tag('resources')); mats=ET.SubElement(resources,tag('basematerials'),id='1')
    for m in meshes: ET.SubElement(mats,tag('base'),name=m.name,displaycolor=m.color.upper()+'FF')
    for i,m in enumerate(meshes):
        obj=ET.SubElement(resources,tag('object'),{'id':str(i+2),'type':'model','name':m.name,'pid':'1','pindex':str(i)}); mesh=ET.SubElement(obj,tag('mesh')); vs=ET.SubElement(mesh,tag('vertices')); ts=ET.SubElement(mesh,tag('triangles'))
        for x,y,z in m.vertices: ET.SubElement(vs,tag('vertex'),x=str(x),y=str(y),z=str(z))
        for a,b,c in m.faces: ET.SubElement(ts,tag('triangle'),v1=str(a),v2=str(b),v3=str(c))
    capid=len(meshes)+2; obj=ET.SubElement(resources,tag('object'),id=str(capid),type='model',name='Pulsante multicolore'); comps=ET.SubElement(obj,tag('components'))
    for i in range(1,len(meshes)): ET.SubElement(comps,tag('component'),objectid=str(i+2))
    buildel=ET.SubElement(model,tag('build')); ET.SubElement(buildel,tag('item'),objectid='2'); shift=max(v[0] for v in meshes[0].vertices)-min(v[0] for v in meshes[1].vertices)+8
    ET.SubElement(buildel,tag('item'),objectid=str(capid),transform=f'1 0 0 0 1 0 0 0 1 {shift} 0 0')
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',ET.tostring(model,encoding='utf-8',xml_declaration=True))
    return out.getvalue()

def export_zip(meshes):
    out=io.BytesIO()
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('clicker.3mf',three_mf(meshes)); z.writestr('base.stl',stl(meshes[:1])); z.writestr('pulsante.stl',stl(meshes[1:2]))
        for i,m in enumerate(meshes[2:]): z.writestr(f'rilievo_{i+1}.stl',stl([m]))
        z.writestr('LEGGIMI.txt','Prototipo non calibrato. Aprire il 3MF e verificare colori, dimensioni, supporti e parti. STL separati: importare pulsante e rilievi con origine comune per assemblaggio multicolore. Switch MX generico da verificare. Non validato fisicamente.')
    return out.getvalue()
