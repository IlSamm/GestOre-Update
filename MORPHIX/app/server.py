from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
import json,argparse,threading,uuid
from collections import OrderedDict
from forma.image_lab import build_image,export_3mf,stl,DesignError
from forma import studio
ROOT=Path(__file__).resolve().parent
CACHE=OrderedDict(); LOCK=threading.Lock(); WORK=threading.BoundedSemaphore(2)
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=str(ROOT/'web'),**k)
    def send(self,code,data,kind):
        self.send_response(code); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(data))); self.send_header('Cache-Control','no-store'); self.end_headers(); self.wfile.write(data)
    def do_POST(self):
        if self.path not in ('/api/build','/api/stl','/api/3mf','/api/studio','/api/export'): return self.send_error(404)
        try:
            if self.headers.get('Origin') not in (None,f'http://{self.headers.get("Host")}'): raise DesignError('Origine non autorizzata.')
            if self.headers.get('Content-Type','').split(';')[0]!='application/json': raise DesignError('Richiesta JSON obbligatoria.')
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=80_000_000: raise DesignError('Richiesta troppo grande (80 MB).')
            p=json.loads(self.rfile.read(n));
            if not isinstance(p,dict): raise DesignError('Oggetto JSON obbligatorio.')
            if self.path=='/api/export':
                with LOCK: obj=CACHE.get(p.get('id'))
                if obj is None: raise DesignError('Anteprima scaduta. Rigenera il progetto.')
                fmt=p.get('format'); data=obj.get(fmt)
                if data is None: raise DesignError('Formato non disponibile.')
                return self.send(200,data,'application/octet-stream')
            if not WORK.acquire(blocking=False): return self.send(503,b'{"error":"Motore occupato. Riprova."}','application/json')
            try:
                if self.path=='/api/studio':
                    meshes,mono,palette,stats=studio.build(p); token=uuid.uuid4().hex
                    output={'stl':stl([mono]),'3mf':export_3mf(meshes),'parts':studio.parts_zip(meshes)}
                    with LOCK:
                        CACHE[token]=output
                        while len(CACHE)>4: CACHE.popitem(last=False)
                    return self.send(200,json.dumps(dict(id=token,meshes=[m.data() for m in meshes],palette=palette,stats=stats)).encode(),'application/json')
                meshes,mono,palette,stats=build_image(p)
                if self.path=='/api/build': return self.send(200,json.dumps(dict(meshes=[m.data() for m in meshes],palette=palette,stats=stats)).encode(),'application/json')
                if self.path=='/api/stl': return self.send(200,stl([mono]),'application/octet-stream')
                return self.send(200,export_3mf(meshes),'application/octet-stream')
            finally: WORK.release()
        except (ValueError,TypeError,AttributeError,KeyError) as e: self.send(400,json.dumps({'error':str(e)}).encode(),'application/json')
        except Exception as e: self.log_error('%s',e); self.send(500,b'{"error":"Errore interno nella geometria."}','application/json')
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--port',type=int,default=8000); a=p.parse_args(); print(f'http://127.0.0.1:{a.port}',flush=True); ThreadingHTTPServer(('127.0.0.1',a.port),Handler).serve_forever()
