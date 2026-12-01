from __future__ import annotations
import base64, io, json, math, zipfile, xml.etree.ElementTree as ET
from collections import Counter, defaultdict, deque
from PIL import Image, ImageOps
from shapely.geometry import box, GeometryCollection
from shapely import set_precision
from shapely.ops import unary_union
from .engine import DesignError, Mesh, polygons, clean, stl, number, color
from .geometry_qa import validate, GeometryQAError
from shapely.strtree import STRtree


def decode(data, working_resolution=256):
    try:
        raw=base64.b64decode(data.split(',')[-1],validate=True)
        if len(raw)>10_000_000: raise DesignError('File oltre 10 MB.')
        im=Image.open(io.BytesIO(raw))
        if im.format not in ('PNG','JPEG','WEBP'): raise DesignError('Usa PNG, JPG o WEBP.')
        if im.width*im.height>20_000_000: raise DesignError('Massimo 20 megapixel.')
        im=ImageOps.exif_transpose(im).convert('RGBA'); im.thumbnail((working_resolution,working_resolution),Image.Resampling.LANCZOS)
        return im
    except DesignError: raise
    except Exception as e: raise DesignError('Immagine non leggibile.') from e


def foreground(im, mode, threshold):
    w,h=im.size; px=list(im.get_flattened_data()); mask=[p[3]>=128 for p in px]
    if mode=='alpha': return mask
    if mode!='border': raise DesignError('Modalità sfondo non valida.')
    border=list(set(list(range(w))+list(range((h-1)*w,h*w))+[y*w for y in range(h)]+[y*w+w-1 for y in range(h)]))
    opaque=[px[i][:3] for i in border if mask[i]]
    if not opaque: return mask
    # Representative border color, robust to small variations in JPEG backgrounds.
    bins=Counter(tuple(c//24 for c in p) for p in opaque); key=bins.most_common(1)[0][0]
    sample=[p for p in opaque if tuple(c//24 for c in p)==key]
    bg=tuple(sum(p[j] for p in sample)/len(sample) for j in range(3))
    eligible=[not mask[i] or sum((p[j]-bg[j])**2 for j in range(3))<=threshold**2 for i,p in enumerate(px)]
    seen=set(i for i in border if eligible[i]); q=deque(seen)
    while q:
        i=q.popleft(); x=i%w; y=i//w
        for n in ([i-1] if x else [])+([i+1] if x<w-1 else [])+([i-w] if y else [])+([i+w] if y<h-1 else []):
            if n not in seen and eligible[n]: seen.add(n); q.append(n)
    return [v and i not in seen for i,v in enumerate(mask)]


def extrude(name,col,g,z0,z1):
    if not all(math.isfinite(v) for v in (z0,z1)) or z1<=z0: raise DesignError('Quote di estrusione non valide.')
    if not g.is_valid: raise DesignError('Profilo non valido: correzione esplicita necessaria.')
    parts=list(polygons(set_precision(g, 0.00001)))
    if not parts: raise DesignError('Profilo annullato dalla precisione numerica.')
    tree=STRtree(parts)
    for i,p in enumerate(parts):
        for j in tree.query(p,predicate='intersects'):
            if j>i: raise DesignError('Isole a contatto puntuale o lungo un bordo: separare esplicitamente i profili.')
    out=Mesh(name,col)
    for p in parts:
        m=Mesh(name,col); m.horizontal(p,z0,False)
        bottom=list(m.faces); boundary=defaultdict(list)
        for a,b,c in bottom:
            for u,v in ((a,b),(b,c),(c,a)): boundary[tuple(sorted((u,v)))].append((u,v))
            m.tri(*[(m.vertices[i][0],m.vertices[i][1],z1) for i in (c,b,a)])
        for edges in boundary.values():
            if len(edges)==1:
                u,v=edges[0]; a,b=m.vertices[v],m.vertices[u]; c=(b[0],b[1],z1); d=(a[0],a[1],z1)
                m.tri(a,b,c); m.tri(a,c,d)
        offset=len(out.vertices); out.vertices.extend(m.vertices); out.faces.extend([[v+offset for v in f] for f in m.faces])
    if not out.faces: raise DesignError('Geometria vuota.')
    edges=defaultdict(list)
    for a,b,c in out.faces:
        for u,v in ((a,b),(b,c),(c,a)): edges[tuple(sorted((u,v)))].append(u<v)
    if any(len(e)!=2 or e[0]==e[1] for e in edges.values()): raise DesignError('Contorno non valido. Riduci il dettaglio o cambia immagine.')
    try: validate(out.vertices,out.faces,weld=True)
    except GeometryQAError as e: raise DesignError(f'Mesh non valida: {e}') from e
    return out


def extrude_separate(name,col,g,z0,z1):
    # Explicit separate files, never merge tangent shells into one STL.
    if not g.is_valid: raise DesignError('Profilo non valido.')
    return [extrude(f'{name} {i+1}',col,p,z0,z1) for i,p in enumerate(polygons(g))]


def analyze(p):
    im=decode(p.get('image',''),int(number(p,'workingResolution',256,128,1024))); w,h=im.size; mask=foreground(im,p.get('background','alpha'),number(p,'threshold',45,0,200)); px=list(im.get_flattened_data()); ids=[i for i,v in enumerate(mask) if v]
    if not ids: raise DesignError('Nessun soggetto rimasto. Cambia la rimozione dello sfondo.')
    count=int(number(p,'colors',4,1,8)); size=number(p,'size',60,10,200); smooth=number(p,'smooth',.22,0,1.5); minimum=number(p,'minimum',.25,0,10)
    fg=Image.new('RGB',(len(ids),1)); fg.putdata([px[i][:3] for i in ids]); q=fg.quantize(colors=count,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE); pal=q.getpalette(); labels=[-1]*(w*h)
    for i,k in zip(ids,q.get_flattened_data()): labels[i]=k
    xs=[i%w for i in ids]; ys=[i//w for i in ids]; x0,x1=min(xs),max(xs)+1; y0,y1=min(ys),max(ys)+1; scale=size/max(x1-x0,y1-y0); cx=(x0+x1)/2; cy=(y0+y1)/2
    runs=defaultdict(list)
    for y in range(y0,y1):
        x=x0
        while x<x1:
            k=labels[y*w+x]; end=x+1
            while end<x1 and labels[y*w+end]==k: end+=1
            if k>=0: runs[k].append(box((x-cx)*scale,(cy-y-1)*scale,(end-cx)*scale,(cy-y)*scale))
            x=end
    raw={k:clean(unary_union(v)) for k,v in runs.items()}
    if not raw: raise DesignError('Nessuna area utilizzabile.')
    silhouette=clean(unary_union(list(raw.values())))
    # Round tiny diagonal contacts, then simplify the shared external contour.
    epsilon=min(scale*.04,.02)
    silhouette=clean(silhouette.buffer(-epsilon).buffer(epsilon,quad_segs=2))
    if smooth: silhouette=clean(silhouette.simplify(smooth,preserve_topology=True))
    silhouette=clean(unary_union([g for g in polygons(silhouette) if g.area>=minimum]))
    if silhouette.is_empty: raise DesignError('Tutti i dettagli sono stati rimossi. Riduci area minima.')
    order=sorted(raw,key=lambda k:(raw[k].area,k),reverse=True); remaining=silhouette; regions=[]
    # Allocate small colored regions first, then assign every remaining point to the dominant color.
    for k in reversed(order[1:]):
        g=raw[k]; g=clean(g.simplify(smooth,preserve_topology=True)) if smooth else g
        g=clean(g.intersection(remaining)); g=clean(unary_union([part for part in polygons(g) if part.area>=minimum]))
        if not g.is_empty: regions.append((k,g)); remaining=clean(remaining.difference(g))
    if not remaining.is_empty: regions.append((order[0],remaining))
    palette=[]; out=[]; override=p.get('palette',{})
    if not isinstance(override,dict): raise DesignError('Palette non valida.')
    for k,g in sorted(regions):
        original='#'+''.join(f'{v:02x}' for v in pal[k*3:k*3+3]); col=color(override,str(k),original)
        palette.append(dict(id=str(k),original=original,color=col,area=round(g.area,2))); out.append((str(k),col,g))
    return silhouette,out,palette,(w,h)


def build_image(p):
    base=number(p,'base',2,0.6,10); top=number(p,'top',.6,.2,5); silhouette,regions,palette,res=analyze(p)
    meshes=[extrude('Base',color(p,'baseColor','#30363d'),silhouette,0,base)]
    for k,col,g in regions: meshes.append(extrude('Colore '+k,col,g,base,base+top))
    mono=extrude('Sagoma', '#888888',silhouette,0,base+top)
    bounds=silhouette.bounds
    stats=dict(width=round(bounds[2]-bounds[0],2),height=round(bounds[3]-bounds[1],2),thickness=round(base+top,2),triangles=sum(len(m.faces) for m in meshes),islands=len(list(polygons(silhouette))),resolution=list(res))
    return meshes,mono,palette,stats


def export_3mf(meshes):
    for m in meshes:
        try: validate(m.vertices,m.faces,weld=True)
        except GeometryQAError as e: raise DesignError(f'3MF bloccato: {m.name}: {e}') from e
    ns='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'; ET.register_namespace('',ns)
    tag=lambda s:'{'+ns+'}'+s
    model=ET.Element(tag('model'),{'unit':'millimeter'}); r=ET.SubElement(model,tag('resources')); mats=ET.SubElement(r,tag('basematerials'),id='1')
    for i,m in enumerate(meshes):
        ET.SubElement(mats,tag('base'),name=m.name,displaycolor=m.color.upper()+'FF')
        obj=ET.SubElement(r,tag('object'),id=str(i+2),type='model',name=m.name,pid='1',pindex=str(i)); mesh=ET.SubElement(obj,tag('mesh')); vs=ET.SubElement(mesh,tag('vertices')); ts=ET.SubElement(mesh,tag('triangles'))
        for x,y,z in m.vertices: ET.SubElement(vs,tag('vertex'),x=str(x),y=str(y),z=str(z))
        for a,b,c in m.faces: ET.SubElement(ts,tag('triangle'),v1=str(a),v2=str(b),v3=str(c))
    objid=str(len(meshes)+2); obj=ET.SubElement(r,tag('object'),id=objid,type='model',name='MORPHIX Model'); comps=ET.SubElement(obj,tag('components'))
    for i in range(len(meshes)): ET.SubElement(comps,tag('component'),objectid=str(i+2))
    ET.SubElement(ET.SubElement(model,tag('build')),tag('item'),objectid=objid)
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',ET.tostring(model,encoding='utf-8',xml_declaration=True))
    data=b.getvalue()
    from .export_qa import read_export
    try: read_export(data)
    except GeometryQAError as e: raise DesignError(str(e)) from e
    return data
