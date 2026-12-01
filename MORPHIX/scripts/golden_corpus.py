"""Regenerate (--update) or check the Golden Geometry Corpus expectations.
Writes app/tests/golden/GOLDEN.json and, with --platform-hashes, a per-platform
hash file used for cross-environment reproducibility evidence (P31)."""
import argparse, json, platform, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / 'app'))
from forma.golden import corpus, measure  # noqa: E402

ap = argparse.ArgumentParser(); ap.add_argument('--update', action='store_true'); ap.add_argument('--platform-hashes')
a = ap.parse_args()
res = {k: measure(b()) for k, (b, _, _) in corpus().items()}
golden = ROOT / 'app/tests/golden/GOLDEN.json'
if a.update:
    golden.write_text(json.dumps({'note': 'Valori numerici attesi; sha256 registrati su Linux x86_64 come riferimento, non criterio.',
                                  'fixtures': res}, indent=1))
if a.platform_hashes:
    Path(a.platform_hashes).write_text(json.dumps({'platform': platform.platform(), 'python': platform.python_version(),
                                                    'hashes': {k: v['sha256'] for k, v in res.items()}}, indent=1))
ref = json.loads(golden.read_text(encoding='utf-8'))['fixtures']
same = sum(ref[k]['sha256'] == v['sha256'] for k, v in res.items())
print(f'{same}/{len(res)} hash identici al riferimento ({platform.system()} {platform.machine()})')
