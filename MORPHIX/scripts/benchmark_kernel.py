"""G0-05 kernel benchmark: reference 2.5D backend (image_lab.extrude) vs manifold3d.

Runs the 12 G0.2 analytic profiles plus 3 analytic solids, at scales 0.1x/1x/10x,
JOBS repetitions each. Records p50/p95 wall time, peak RSS, analytic volume
error, bounds error, determinism (STL SHA-256 across jobs), independent
validation (geometry_qa.inspect) and trimesh re-read of the final STL bytes.
Usage: python scripts/benchmark_kernel.py [--jobs 20] [--out path.json]
"""
import argparse, hashlib, io, json, math, platform, statistics, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'app')); sys.path.insert(0, str(ROOT / 'app' / 'tests'))

import numpy, shapely, trimesh, manifold3d  # noqa: E402
from shapely import affinity  # noqa: E402
from forma.engine import stl  # noqa: E402
from forma.image_lab import extrude  # noqa: E402
from forma.kernel import Solid, volume_tolerance  # noqa: E402
from forma.geometry_qa import inspect  # noqa: E402
from test_g0 import fixtures  # noqa: E402


def _cap(r, h):  # spherical cap volume
    return math.pi * h * h * (3 * r - h) / 3


def analytic_solids():
    def drilled(k):
        r, a = 10 * k, 2 * k; c = math.sqrt(r * r - a * a)
        return 4 / 3 * math.pi * r ** 3 - (math.pi * a * a * 2 * c + 2 * _cap(r, r - c))
    return [
        ('cubi_unione', lambda k: Solid.box(10*k, 10*k, 10*k) + Solid.box(10*k, 10*k, 10*k).translate(5*k, 0, 0), lambda k: 1500*k**3),
        ('cubo_cavo', lambda k: Solid.box(20*k, 20*k, 20*k, True) - Solid.box(10*k, 10*k, 10*k, True), lambda k: 7000*k**3),
        ('sfera_forata', lambda k: Solid.sphere(10*k) - Solid.cylinder(40*k, 2*k, center=True), drilled),
    ]


def run(fn, jobs):
    times, digests, last = [], set(), None
    for _ in range(jobs):
        t = time.perf_counter(); mesh = fn(); data = stl([mesh]); times.append(time.perf_counter() - t)
        digests.add(hashlib.sha256(data).hexdigest()); last = (mesh, data)
    times.sort()
    return dict(p50_ms=round(1000*statistics.median(times), 3), p95_ms=round(1000*times[min(len(times)-1, math.ceil(.95*len(times))-1)], 3),
                deterministic=len(digests) == 1, sha256=next(iter(digests))), last


def check(mesh, data, expected, size):
    rep = inspect(mesh.vertices, mesh.faces)
    tm = trimesh.load(io.BytesIO(data), file_type='stl', force='mesh')
    vol_err = abs(tm.volume - expected)
    bounds_err = max(abs(a - b) for a, b in zip(tm.extents, size)) if size else None
    return dict(approved=rep['approved'], issues=[i['check'] for i in rep['issues']], triangles=len(mesh.faces),
                trimesh_watertight=bool(tm.is_watertight), volume_mm3=round(float(tm.volume), 6), expected_mm3=round(expected, 6),
                volume_error=float(vol_err), volume_ok=bool(vol_err <= volume_tolerance(expected)),
                bounds_error=None if bounds_err is None else float(bounds_err))


def peak_rss_mb():
    try:
        import resource
        return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (1024 * 1024 if sys.platform == 'darwin' else 1024), 1)
    except ImportError:  # Windows
        return None


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--jobs', type=int, default=20)
    ap.add_argument('--out', default=str(ROOT / 'docs/development/benchmarks/KERNEL_BENCHMARK.json')); a = ap.parse_args()
    rows = []
    for k in (0.1, 1.0, 10.0):
        for name, g, h, expected in fixtures():
            gs = affinity.scale(g, k, k, origin=(0, 0)); x0, y0, x1, y1 = gs.bounds; size = (x1-x0, y1-y0, h*k)
            exp = expected * k**3
            for backend, fn in (('reference_2.5d', lambda: extrude(name, '#aaaaaa', gs, 0, h*k)),
                                ('manifold3d', lambda: Solid.extrude(gs, h*k).to_mesh(name))):
                try:
                    timing, (mesh, data) = run(fn, a.jobs)
                    rows.append(dict(fixture=name, scale=k, backend=backend, error=None, **timing, **check(mesh, data, exp, size)))
                except Exception as e:  # recorded as FAIL, never hidden
                    rows.append(dict(fixture=name, scale=k, backend=backend, error=f'{type(e).__name__}: {e}', approved=False,
                                     volume_ok=False, deterministic=False, trimesh_watertight=False, p50_ms=None, p95_ms=None, issues=['exception']))
        for name, make, vol in analytic_solids():
            timing, (mesh, data) = run(lambda: make(k).to_mesh(name), a.jobs)
            rows.append(dict(fixture=name, scale=k, backend='manifold3d', error=None, **timing, **check(mesh, data, vol(k), None)))
    summary = {}
    for b in ('reference_2.5d', 'manifold3d'):
        r = [x for x in rows if x['backend'] == b]; t = [x for x in r if x['p95_ms'] is not None]
        summary[b] = dict(cases=len(r), approved=sum(x['approved'] for x in r), volume_ok=sum(x['volume_ok'] for x in r),
                          deterministic=sum(x['deterministic'] for x in r), watertight=sum(x['trimesh_watertight'] for x in r),
                          errors=sum(1 for x in r if x['error']), p95_ms_max=max(x['p95_ms'] for x in t),
                          p50_ms_median=statistics.median(x['p50_ms'] for x in t))
    out = dict(generated=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), jobs_per_case=a.jobs,
               environment=dict(python=platform.python_version(), platform=platform.platform(), machine=platform.machine(),
                                numpy=numpy.__version__, shapely=shapely.__version__, trimesh=trimesh.__version__, manifold3d='3.5.5 (pinned)'),
               peak_rss_mb=peak_rss_mb(), summary=summary, rows=rows)
    Path(a.out).parent.mkdir(parents=True, exist_ok=True); Path(a.out).write_text(json.dumps(out, indent=1))
    print(json.dumps(dict(summary=summary, peak_rss_mb=out['peak_rss_mb']), indent=1))
    bad = [x for x in rows if not (x['approved'] and x['volume_ok'] and x['deterministic'] and x['trimesh_watertight'])]
    for x in bad: print('FAIL', x['backend'], x['fixture'], x['scale'], x['issues'], x.get('error') or x.get('volume_error'))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
