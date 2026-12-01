"""G0 structural QA for indexed meshes and binary STL. Not a general collision solver."""
from collections import defaultdict
import math, struct

class GeometryQAError(ValueError): pass

def validate(vertices, faces, *, weld=False):
    """Check finite coordinates, triangle degeneracy, edge/fan topology and volume.

    weld=True uses exact coordinate equality (no tolerance-based repair).
    Nested shells and intersections are not classified by this validator.
    """
    if not vertices or not faces: raise GeometryQAError('Mesh vuota')
    vs=[]; remap=[]; keys={}
    for v in vertices:
        if len(v)!=3 or not all(math.isfinite(x) for x in v): raise GeometryQAError('Coordinate non finite o non valide')
        p=tuple(v)
        if weld:
            if p not in keys: keys[p]=len(vs); vs.append(p)
            remap.append(keys[p])
        else: remap.append(len(vs)); vs.append(p)
    edges=defaultdict(list); links=defaultdict(lambda:defaultdict(set)); used=set(); facekeys=set(); contributions=[]
    origin=vs[0]
    for f in faces:
        if len(f)!=3 or any(not isinstance(i,int) or i<0 or i>=len(remap) for i in f): raise GeometryQAError('Indice faccia non valido')
        a,b,c=(remap[i] for i in f)
        if len({a,b,c})!=3: raise GeometryQAError('Triangolo degenere')
        key=tuple(sorted((a,b,c)))
        if key in facekeys: raise GeometryQAError('Faccia duplicata')
        facekeys.add(key); used.update((a,b,c))
        p,q,r=(vs[i] for i in (a,b,c)); u=[q[i]-p[i] for i in range(3)]; v=[r[i]-p[i] for i in range(3)]
        cross=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
        if not any(cross): raise GeometryQAError('Triangolo di area zero')
        contributions.append(sum((p[i]-origin[i])*cross[i] for i in range(3))/6)
        for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
            edges[tuple(sorted((x,y)))].append(x<y)
            links[x][y].add(z); links[x][z].add(y)
    if len(used)!=len(vs): raise GeometryQAError('Vertice non utilizzato')
    if any(len(d)!=2 or d[0]==d[1] for d in edges.values()): raise GeometryQAError('Spigolo aperto, non manifold o orientamento incoerente')
    for neighbors in links.values():
        if any(len(adj)!=2 for adj in neighbors.values()): raise GeometryQAError('Fan di vertice non manifold')
        start=next(iter(neighbors)); seen={start}; todo=[start]
        while todo:
            for k in neighbors[todo.pop()]-seen: seen.add(k); todo.append(k)
        if len(seen)!=len(neighbors): raise GeometryQAError('Fan di vertice disconnesso: contatto puntuale')
    volume=math.fsum(contributions)
    if not math.isfinite(volume) or volume<=0: raise GeometryQAError('Volume firmato non positivo')
    return {'vertices':len(vs),'triangles':len(faces),'volume_mm3':volume,'intersection_check':'NOT_RUN','nested_shell_check':'NOT_RUN'}

def validate_binary_stl(data):
    if len(data)<84: raise GeometryQAError('STL troncato')
    count=struct.unpack_from('<I',data,80)[0]
    if len(data)!=84+50*count or not count: raise GeometryQAError('Lunghezza STL incoerente')
    vertices=[]; faces=[]
    for i in range(count):
        record=struct.unpack_from('<12fH',data,84+50*i)
        if not all(math.isfinite(x) for x in record[:12]): raise GeometryQAError('STL contiene NaN/Inf')
        n=len(vertices); vertices.extend([record[3:6],record[6:9],record[9:12]]); faces.append([n,n+1,n+2])
    return validate(vertices,faces,weld=True)
