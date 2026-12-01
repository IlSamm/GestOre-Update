from pathlib import Path
import argparse, subprocess, sys
p=argparse.ArgumentParser(description="Avvio locale MORPHIX")
p.add_argument("--port",type=int,default=8000); p.add_argument("--legacy-clicker",action="store_true")
a=p.parse_args(); folder=Path(__file__).resolve().parent/("legacy_clicker" if a.legacy_clicker else "app")
if not 1<=a.port<=65535: p.error("Porta non valida")
try: sys.exit(subprocess.call([sys.executable,"server.py","--port",str(a.port)],cwd=folder))
except KeyboardInterrupt: pass
