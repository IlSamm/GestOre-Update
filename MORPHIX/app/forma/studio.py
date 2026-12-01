"""Personal Studio V8: bounded multi-image pipeline and verified parametric solids.
All coordinates in mm. No general 3D boolean or mechanical certification.
"""
import base64, io, math, zipfile, re
from PIL import Image, ImageOps, ImageEnhance
from shapely.geometry import box, Polygon
from shapely.ops import unary_union
from .engine import DesignError, number, color, circle, rounded, layered, clean, stl, polygons
from .image_lab import analyze, extrude, extrude_separate, export_3mf, foreground
from .geometry_qa import validate

MAX_PIXELS=20_000_000

def read_asset(a):
    if not isinstance(a,dict): raise DesignError('Risorsa non valida.')
    try:
        raw=base64.b64decode(a['data'].split(',')[-1],validate=True)
        if len(raw)>10_000_000: raise DesignError('File oltre 10 MB.')
        im=Image.open(io.BytesIO(raw))
        if im.format not in ('PNG','JPEG','WEBP','BMP','TIFF','AVIF'): raise DesignError('Formato non supportato.')
        if im.width*im.height>MAX_PIXELS: raise DesignError('Immagine oltre 20 MP.')
        im=ImageOps.exif_transpose(im).convert('RGBA')
    except DesignError: raise
    except Exception as e: raise DesignError('Immagine non leggibile. SVG e HEIC non sono ancora supportati.') from e
    return im

def compose(p):
    assets=p.get('assets',[])
    if not isinstance(assets,list) or not 1<=len(assets)<=20: raise DesignError('Carica da 1 a 20 immagini.')
    res=int(number(p,'resolution',512,128,1024)); canvas=Image.new('RGBA',(res,res)); original=[]
    for a in assets:
        im=read_asset(a); original.append(list(im.size))
        if not a.get('visible',True): continue
        crop=a.get('crop',[0,0,1,1]);
        if not isinstance(crop,list) or len(crop)!=4 or not all(isinstance(v,(int,float)) and math.isfinite(v) and 0<=v<=1 for v in crop) or crop[0]>=crop[2] or crop[1]>=crop[3]: raise DesignError('Ritaglio non valido.')
        im=im.crop(tuple(round(v*(im.width if i%2==0 else im.height)) for i,v in enumerate(crop)))
        if not im.width or not im.height: raise DesignError('Ritaglio vuoto.')
        # Bounded working copy; original bytes remain in project.
        im.thumbnail((res,res),Image.Resampling.LANCZOS)
        if a.get('background','alpha') not in ('alpha','border'): raise DesignError('Modalità sfondo non valida.')
        if a.get('background','alpha')=='border':
            mask=foreground(im,'border',number(a,'threshold',45,0,200)); alpha=im.getchannel('A'); alpha.putdata([v if keep else 0 for v,keep in zip(alpha.get_flattened_data(),mask)]); im.putalpha(alpha)
        alpha=im.getchannel('A'); rgb=im.convert('RGB'); rgb=ImageEnhance.Brightness(rgb).enhance(number(a,'brightness',1,0,2)); rgb=ImageEnhance.Contrast(rgb).enhance(number(a,'contrast',1,0,2)); rgb=ImageEnhance.Color(rgb).enhance(number(a,'saturation',1,0,2)); im=rgb.convert('RGBA'); im.putalpha(alpha)
        if a.get('flip'): im=ImageOps.mirror(im)
        scale=number(a,'scale',.85,.05,2); im=im.resize((max(1,round(im.width*scale)),max(1,round(im.height*scale))),Image.Resampling.LANCZOS)
        im=im.rotate(number(a,'rotation',0,-360,360),Image.Resampling.BICUBIC,expand=True)
        opacity=number(a,'opacity',1,0,1); im.putalpha(im.getchannel('A').point(lambda v:round(v*opacity)))
        x=round(res*(.5+number(a,'x',0,-1,1))-im.width/2); y=round(res*(.5+number(a,'y',0,-1,1))-im.height/2)
        canvas.alpha_composite(im,(x,y))
    if not canvas.getbbox(): raise DesignError('Composizione vuota.')
    b=io.BytesIO(); canvas.save(b,format='PNG'); return base64.b64encode(b.getvalue()).decode(),original

def merged_layers(name,col,layers):
    # Layered solids have planar interfaces; validate exact indexed and serialized topology.
    m=layered(name,col,layers); validate(m.vertices,m.faces,weld=True); stl([m]); return m

def result(meshes,mono,palette,extra=None):
    for m in meshes: validate(m.vertices,m.faces,weld=True); stl([m])
    stl([mono]); vs=[v for m in meshes for v in m.vertices]; dims=[round(max(v[i] for v in vs)-min(v[i] for v in vs),3) for i in range(3)]
    return meshes,mono,palette,dict(dimensions=dims,triangles=sum(len(m.faces) for m in meshes),parts=len(meshes),**(extra or {}))

def build(p):
    mode=p.get('mode','image'); col=color(p,'baseColor','#8876e8'); w=number(p,'size',60,10,200); base=number(p,'base',3,.8,20); top=number(p,'top',.6,.2,5)
    if mode in ('image','keychain','magnet'):
        image,original=compose(p)
        silhouette,regions,palette,res=analyze(dict(p,image=image,background='alpha',workingResolution=int(number(p,'resolution',512,128,1024))))
        outline=silhouette
        if mode=='keychain':
            # Lug must overlap a full connected patch, not merely touch the outline.
            r=number(p,'hole',2.5,1.5,5); wall=number(p,'wall',2,1.2,5); right=silhouette.bounds[2]
            y=max(polygons(silhouette),key=lambda q:q.bounds[2]).representative_point().y
            # choose a point on rightmost boundary, then locate ring using its y
            from shapely.ops import nearest_points
            from shapely.geometry import Point
            q=nearest_points(silhouette,Point(right+1000,y))[0]; x,y=q.x,q.y
            center=x+r+wall*.45; lug=circle(center,y,r+wall); hole=circle(center,y,r)
            if silhouette.intersection(lug).area<1 or silhouette.intersection(hole).area>1e-8: raise DesignError('Asola non compatibile con questa sagoma: modifica immagine o dimensioni.')
            outline=clean(silhouette.union(lug).difference(hole))
        if mode=='magnet':
            radius=number(p,'hole',3,1.5,10); depth=number(p,'depth',2,.5,10); clearance=number(p,'clearance',.15,0,.6); center=silhouette.representative_point(); pocket=circle(center.x,center.y,radius+clearance)
            if depth>=base-.8 or not silhouette.covers(pocket.buffer(1.2)): raise DesignError('Sede magnete incompatibile: aumenta base o sagoma.')
            # underside blind pocket; upper relief uses same outline
            b=merged_layers('Base con sede',col,[(0,depth,outline.difference(pocket)),(depth,base,outline)])
            mono=merged_layers('Monocromatico',col,[(0,depth,outline.difference(pocket)),(depth,base+top,outline)])
        else:
            b=extrude('Base',col,outline,0,base)
            # Monochrome is true union of relief and base (lug only at base height).
            mono=extrude('Monocromatico',col,outline,0,base+top)
        meshes=[b]
        for k,c,g in regions:
            try: meshes.append(extrude('Colore '+k,c,g,base,base+top))
            except DesignError:
                meshes.extend(extrude_separate('Colore '+k,c,g,base,base+top))
        if mode=='keychain': meshes.append(extrude('Asola superiore',col,clean(outline.difference(silhouette)),base,base+top))
        return result(meshes,mono,palette,{'resolution':list(res),'originals':original,'preview':image,'stl_note':'STL monocromatico; 3MF conserva le parti e i colori.'})
    h=number(p,'height',40,10,200); wall=number(p,'wall',2,1.2,10)
    if mode=='tray':
        if 2*wall>=min(w,h): raise DesignError('Pareti troppo spesse.')
        outer=box(-w/2,-h/2,w/2,h/2); inner=box(-w/2+wall,-h/2+wall,w/2-wall,h/2-wall); depth=number(p,'depth',12,2,60)
        m=merged_layers('Vaschetta',col,[(0,base,outer),(base,base+depth,outer.difference(inner))]); return result([m],m,[])
    if mode=='plate':
        shape=p.get('shape','rounded')
        if shape not in ('rounded','circle','rectangle'): raise DesignError('Forma piastra non valida.')
        outer=rounded(w,h,min(5,w/4,h/4)) if shape=='rounded' else circle(0,0,min(w,h)/2) if shape=='circle' else box(-w/2,-h/2,w/2,h/2)
        if p.get('holes'):
            r=number(p,'hole',2,1,5); offset=r+wall
            if min(w,h)<=4*offset or shape=='circle': raise DesignError('Fori incompatibili con la forma.')
            for x in (-w/2+offset,w/2-offset):
                for y in (-h/2+offset,h/2-offset):
                    q=circle(x,y,r)
                    if not outer.covers(q.buffer(.8)): raise DesignError('Foro troppo vicino al bordo.')
                    outer=outer.difference(q)
        m=extrude('Piastra',col,outer,0,base); return result([m],m,[])
    raise DesignError('Generatore non implementato.')

def parts_zip(meshes):
    b=io.BytesIO()
    with zipfile.ZipFile(b,'w',zipfile.ZIP_DEFLATED) as z:
        for i,m in enumerate(meshes): z.writestr(f'{i+1:02d}_{re.sub(r"[^a-zA-Z0-9_-]","_",m.name)}.stl',stl([m]))
    return b.getvalue()
