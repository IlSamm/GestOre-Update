from pathlib import Path
import subprocess,sys, json,base64,urllib.request,urllib.error,socket,time,struct,zipfile,io,platform
import xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
print("MORPHIX verifica locale",platform.platform(),sys.version,flush=True)
for folder in ["app","legacy_clicker"]:
    print("\nSUITE",folder,flush=True)
    subprocess.run([sys.executable,"-m","unittest","discover","-s","tests","-v"],cwd=root/folder,check=True)
import trimesh
for f in sorted((root/"samples/stl").glob("*.stl")):
    m=trimesh.load_mesh(f,process=True)
    assert m.is_watertight and m.is_winding_consistent and m.volume>0, f
    print("STL PASS",f.name,flush=True)
# Smoke test locale del server, non test browser.
with socket.socket() as s:
    s.bind(("127.0.0.1",0)); port=s.getsockname()[1]
p=subprocess.Popen([sys.executable,"server.py","--port",str(port)],cwd=root/"app",stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
url=f"http://127.0.0.1:{port}"
try:
    for _ in range(100):
        try:
            with urllib.request.urlopen(url,timeout=1) as r: assert r.status==200
            break
        except OSError: time.sleep(.1)
    else: raise RuntimeError("Server non raggiungibile")
    payload=json.dumps({"image":base64.b64encode((root/"app/web/example.png").read_bytes()).decode(),"size":60}).encode()
    def post(path,data=payload):
        return urllib.request.urlopen(urllib.request.Request(url+path,data=data,headers={"Content-Type":"application/json"}),timeout=30).read()
    data=json.loads(post("/api/build")); assert data["meshes"] and data["stats"]
    raw=post("/api/stl"); assert len(raw)==84+50*struct.unpack_from("<I",raw,80)[0]
    m=trimesh.load_mesh(io.BytesIO(raw),file_type="stl",process=True); assert m.is_watertight and m.is_winding_consistent and m.volume>0
    with zipfile.ZipFile(io.BytesIO(post("/api/3mf"))) as z:
        assert z.testzip() is None; model=ET.fromstring(z.read("3D/3dmodel.model")); assert model.attrib["unit"]=="millimeter"
    try: post("/api/build",b"{}")
    except urllib.error.HTTPError as e: assert e.code==400
    else: raise AssertionError("Input invalido accettato")
    print("API PASS: build, STL, 3MF e input invalido",flush=True)
    studio_payload=json.dumps({"mode":"image","assets":[{"data":base64.b64encode((root/"app/web/studio-sample.png").read_bytes()).decode()}],"resolution":512}).encode()
    studio=json.loads(post("/api/studio",studio_payload)); assert studio["id"] and studio["meshes"]
    for fmt in ["stl","3mf","parts"]:
        b=post("/api/export",json.dumps({"id":studio["id"],"format":fmt}).encode())
        if fmt=="stl":
            m=trimesh.load_mesh(io.BytesIO(b),file_type="stl",process=True);assert m.is_watertight and m.volume>0
        else:
            with zipfile.ZipFile(io.BytesIO(b)) as z: assert z.testzip() is None
    try: post("/api/export",b'{"id":"missing","format":"stl"}')
    except urllib.error.HTTPError as e: assert e.code==400
    else: raise AssertionError("Export senza revisione accettato")
    print("API STUDIO PASS: generazione, snapshot STL/3MF/parti e revisione mancante",flush=True)
finally:
    p.terminate()
    try: p.wait(timeout=5)
    except subprocess.TimeoutExpired: p.kill(); p.wait()
print("VERIFICA COMPLETATA. Non equivale a collaudo browser, slicer o stampa.")
