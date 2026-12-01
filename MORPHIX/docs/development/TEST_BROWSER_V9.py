from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess,time,urllib.request,sys,base64,json,shutil,socket
root=Path(__file__).resolve().parents[2]
with socket.socket() as sock:
 sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
base=f'http://127.0.0.1:{port}'
proc=subprocess.Popen([sys.executable,'server.py','--port',str(port)],cwd=root/'app',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 for i in range(50):
  try: urllib.request.urlopen(base,timeout=1);break
  except:time.sleep(.1)
 with sync_playwright() as p:
  browser=p.chromium.launch(executable_path=shutil.which('chromium'),args=['--no-sandbox','--enable-unsafe-swiftshader','--use-angle=swiftshader','--disable-dev-shm-usage']);page=browser.new_page(viewport={'width':1440,'height':900},accept_downloads=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  def bridge(path,data=None):
   r=urllib.request.urlopen(urllib.request.Request(base+'/'+path.lstrip('/'),data=data.encode() if data else None,headers={'Content-Type':'application/json'} if data else {}),timeout=60);return {'data':base64.b64encode(r.read()).decode(),'type':r.headers.get('Content-Type')}
  page.expose_function('bridge',bridge);web=root/'app/web'; html=(web/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+(web/'style.css').read_text()+'</style>').replace('<script src="app.js"></script>','')
  page.set_content(html);page.evaluate('()=>{window.fetch=async(path,opt)=>{const r=await bridge(path,opt?.body);return new Response(Uint8Array.from(atob(r.data),c=>c.charCodeAt(0)),{headers:{"Content-Type":r.type}})}}');page.add_script_tag(content=(web/'app.js').read_text());page.get_by_text('Carica esempio').click();page.wait_for_function("!document.querySelector('#stl').disabled",timeout=25000);page.wait_for_timeout(700);print('GPU',page.evaluate('()=>({available:!!gl,meshes:gpu.length,error:gl?.getError()})'));print('sample image PASS',page.locator('#metrics').inner_text());
  with page.expect_download() as d: page.locator('#stl').click()
  assert d.value.suggested_filename.endswith('.stl'); print('download STL PASS')
  page.locator('[data-mode=tray]').click();assert page.locator('#stl').is_disabled();page.locator('#generate').click();page.wait_for_function("!document.querySelector('#stl').disabled",timeout=25000);print('tray PASS',page.locator('#metrics').inner_text());page.locator('#explode').click();page.locator('#topview').click();
  with page.expect_download() as d:page.locator('#save').click()
  print('project save PASS',d.value.suggested_filename)
  # Delay the actual backend response to reproduce a revision change in flight.
  page.evaluate('''()=>{const original=window.fetch; window.fetch=async(path,opt)=>{const response=await original(path,opt); if(path==='/api/studio'||path==='/api/export') await new Promise(r=>setTimeout(r,1200));return response}}''')
  page.locator('#generate').click()
  page.locator('#name').fill('Revisione cambiata');page.locator('#name').press('Tab')
  page.wait_for_function("document.querySelector('#status').textContent.includes('Risultato superato')",timeout=15000)
  assert page.locator('#stl').is_disabled();print('Stale generation PASS')
  page.locator('#generate').click();page.wait_for_function("!document.querySelector('#stl').disabled",timeout=25000)
  events=[];page.on('download',lambda d: events.append(d.suggested_filename))
  page.locator('#stl').click();page.locator('#name').fill('Nuova revisione');page.locator('#name').press('Tab')
  page.wait_for_function("document.querySelector('#status').textContent.includes('Esportazione annullata')",timeout=15000)
  assert not events;print('Stale download PASS');assert not errors,errors;browser.close()
finally:proc.terminate();proc.wait()
