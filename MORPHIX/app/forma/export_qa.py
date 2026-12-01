"""Reader for MORPHIX's deliberately restricted 3MF core export profile.
Not a general 3MF importer, not full schema or slicer validation.
"""
import io, math, re, zipfile
import xml.etree.ElementTree as ET
from .geometry_qa import validate, GeometryQAError

CORE='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
REL='http://schemas.openxmlformats.org/package/2006/relationships'
CT='http://schemas.openxmlformats.org/package/2006/content-types'
def check(ok,msg):
    if not ok: raise GeometryQAError('3MF: '+msg)
def tag(n): return '{'+CORE+'}'+n

def read_export(data):
    """Read actual bytes, reject unsupported or malformed subset, report geometry.
    No claim about arbitrary intersections or compatibility with a slicer.
    """
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            names=z.namelist(); expected={'[Content_Types].xml','_rels/.rels','3D/3dmodel.model'}
            check(len(names)==3 and set(names)==expected,'parti OPC mancanti, duplicate o inattese')
            check(sum(i.file_size for i in z.infolist())<=200_000_000,'budget decompressione superato')
            check(z.testzip() is None,'CRC non valido')
            def xml(n):
                raw=z.read(n); check(not re.search(br'<!\s*(DOCTYPE|ENTITY)',raw,re.I),'DTD non consentito'); return ET.fromstring(raw)
            types=xml('[Content_Types].xml'); relations=xml('_rels/.rels'); model=xml('3D/3dmodel.model')
        check(types.tag=='{'+CT+'}Types','content types errato')
        mapping={x.get('Extension'):x.get('ContentType') for x in types}
        check(mapping.get('model')=='application/vnd.ms-package.3dmanufacturing-3dmodel+xml' and mapping.get('rels')=='application/vnd.openxmlformats-package.relationships+xml','MIME errato')
        check(relations.tag=='{'+REL+'}Relationships' and len(relations)==1,'relazioni errate')
        rel=relations[0]; check(rel.tag=='{'+REL+'}Relationship' and rel.get('Target')=='/3D/3dmodel.model' and rel.get('Type')=='http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel' and rel.get('TargetMode','Internal')=='Internal','relazione modello errata')
        check(model.tag==tag('model') and model.get('unit')=='millimeter','modello/unità errati')
        resources=model.find(tag('resources')); build=model.find(tag('build')); check(resources is not None and build is not None and len(build)==1,'resources/build non validi')
        ids={}; materials={}; meshes={}; groups={}
        for obj in resources:
            ident=obj.get('id'); check(ident is not None and ident.isdecimal() and int(ident)>0 and ident not in ids,'ID risorsa invalido/duplicato'); ids[ident]=obj
            if obj.tag==tag('basematerials'):
                check(len(obj)>0 and all(x.tag==tag('base') and x.get('name') is not None and re.fullmatch(r'#[0-9a-fA-F]{8}',x.get('displaycolor','')) for x in obj),'materiali invalidi'); materials[ident]=list(obj)
            else: check(obj.tag==tag('object') and obj.get('type')=='model','risorsa non supportata')
        for ident,obj in ids.items():
            if ident in materials: continue
            m=obj.find(tag('mesh')); c=obj.find(tag('components')); check((m is None)!=(c is None),'oggetto non univoco')
            if c is not None:
                check(len(c)>0 and all(x.tag==tag('component') and set(x.attrib)=={'objectid'} for x in c),'componenti/trasformazioni non supportati'); groups[ident]=[x.get('objectid') for x in c]; continue
            pid=obj.get('pid'); ix=int(obj.get('pindex','-1')); check(pid in materials and 0<=ix<len(materials[pid]),'riferimento materiale invalido')
            vs=m.find(tag('vertices')); fs=m.find(tag('triangles')); check(vs is not None and fs is not None,'mesh incompleta')
            vertices=[]; faces=[]
            for x in vs:
                check(x.tag==tag('vertex') and set(x.attrib)=={'x','y','z'},'vertice fuori profilo'); vertices.append([float(x.get(k)) for k in ('x','y','z')])
            for x in fs:
                check(x.tag==tag('triangle') and set(x.attrib)=={'v1','v2','v3'},'triangolo fuori profilo'); faces.append([int(x.get(k)) for k in ('v1','v2','v3')])
            q=validate(vertices,faces,weld=True); meshes[ident]={'name':obj.get('name',''),'color':materials[pid][ix].get('displaycolor'),'volume_mm3':q['volume_mm3'],'triangles':len(faces),'bounds':[[min(v[i] for v in vertices) for i in range(3)],[max(v[i] for v in vertices) for i in range(3)]]}
        check(len(groups)==1,'assemblaggio fuori profilo'); item=build[0]; check(item.tag==tag('item') and set(item.attrib)=={'objectid'},'build item fuori profilo'); group=item.get('objectid')
        check(group in groups and len(groups[group])==len(meshes) and set(groups[group])==set(meshes),'riferimenti mancanti, ciclici o duplicati')
        check(bool(meshes),'nessuna mesh'); parts=[meshes[i] for i in groups[group]]
        return {'parts':parts,'volume_sum_mm3':math.fsum(p['volume_mm3'] for p in parts),'bounds':[[min(p['bounds'][0][i] for p in parts) for i in range(3)],[max(p['bounds'][1][i] for p in parts) for i in range(3)]], 'profile':'MORPHIX_CORE_SUBSET_V1','intersections':'NOT_RUN','slicer':'NOT_RUN'}
    except GeometryQAError: raise
    except (ValueError, TypeError, KeyError, OverflowError, ET.ParseError, zipfile.BadZipFile, RuntimeError) as e: raise GeometryQAError('3MF non leggibile o fuori profilo') from e
