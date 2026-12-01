from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import argparse,json
from forma.engine import build, export_zip, three_mf, DesignError
ROOT=Path(__file__).resolve().parent
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=str(ROOT/'web'),**k)
    def do_POST(self):
        if self.path not in ('/api/build','/api/export','/api/3mf'): self.send_error(404); return
        try:
            n=int(self.headers.get('Content-Length','0'))
            if not 0<n<=9_000_000: raise DesignError('Richiesta troppo grande.')
            p=json.loads(self.rfile.read(n)); meshes,warnings=build(p)
            if self.path=='/api/build':
                result=json.dumps({'meshes':[m.data() for m in meshes],'warnings':warnings,'triangles':sum(len(m.faces) for m in meshes)}).encode(); kind='application/json'
            else:
                result=three_mf(meshes) if self.path.endswith('3mf') else export_zip(meshes); kind='application/octet-stream'
            self.send_response(200); self.send_header('Content-Type',kind); self.send_header('Content-Length',str(len(result))); self.end_headers(); self.wfile.write(result)
        except (DesignError,ValueError,TypeError) as e: self.error_json(400,str(e))
        except Exception as e: self.log_error('%s',e); self.error_json(500,'Errore di geometria interno.')
    def error_json(self,code,msg):
        b=json.dumps({'error':msg}).encode(); self.send_response(code); self.send_header('Content-Type','application/json'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--host',default='127.0.0.1'); p.add_argument('--port',type=int,default=8000); a=p.parse_args(); print(f'FORMA Studio: http://{a.host}:{a.port}',flush=True); ThreadingHTTPServer((a.host,a.port),Handler).serve_forever()
