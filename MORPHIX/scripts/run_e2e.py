"""Start the local server on a temporary MORPHIX_HOME and run the browser E2E.
Requires Node and Playwright with Chromium. Usage: python scripts/run_e2e.py [outdir]"""
import os, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
out = Path(sys.argv[1] if len(sys.argv) > 1 else tempfile.mkdtemp(prefix='morphix-e2e-')); out.mkdir(parents=True, exist_ok=True)
with socket.socket() as s:
    s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]
env = dict(os.environ, MORPHIX_HOME=tempfile.mkdtemp(prefix='morphix-home-'), MORPHIX_QUIET='1')
srv = subprocess.Popen([sys.executable, 'server.py', '--port', str(port)], cwd=ROOT / 'app', env=env, stdout=subprocess.DEVNULL)
try:
    for _ in range(100):
        try: urllib.request.urlopen(f'http://127.0.0.1:{port}', timeout=1); break
        except OSError: time.sleep(.1)
    code = subprocess.call(['node', str(ROOT / 'scripts/e2e_browser.js'), str(out), f'http://127.0.0.1:{port}'])
    print('screenshots:', out); sys.exit(code)
finally:
    srv.terminate(); srv.wait(timeout=5)
