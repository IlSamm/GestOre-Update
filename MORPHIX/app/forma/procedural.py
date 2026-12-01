"""First headless procedural primitive: closed rectangular heightfield solid.
No DEM import, UI, geographic projection or full procedural engine yet.
Coordinates in mm, Z up; heights are nonnegative offsets above base_mm.
"""
import math
from .engine import Mesh, DesignError
from .geometry_qa import validate


def _number(value, low, high):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not low <= value <= high:
        raise DesignError(f'Valore fuori intervallo [{low}, {high}]')
    return float(value)


def terrain_solid(heights, width_mm, depth_mm, base_mm=2.0, vertical_scale=1.0):
    """Deterministic piecewise planar terrain; bounded grid, no silent resampling."""
    w = _number(width_mm, 1, 1000); d = _number(depth_mm, 1, 1000)
    base = _number(base_mm, .1, 1000); scale = _number(vertical_scale, .001, 100)
    if not isinstance(heights, (list, tuple)) or not 2 <= len(heights) <= 128:
        raise DesignError('Griglia: da 2 a 128 righe')
    if not isinstance(heights[0], (list, tuple)) or not 2 <= len(heights[0]) <= 128:
        raise DesignError('Griglia: da 2 a 128 colonne')
    nr, nc = len(heights), len(heights[0]); grid = []
    for row in heights:
        if not isinstance(row, (list, tuple)) or len(row) != nc:
            raise DesignError('Griglia non rettangolare')
        grid.append([base + _number(v, 0, 1000)*scale for v in row])
    if max(map(max, grid)) > 1000:
        raise DesignError('Altezza totale oltre 1000 mm')
    def p(r,c,bottom=False):
        return (c*w/(nc-1), r*d/(nr-1), 0 if bottom else grid[r][c])
    m = Mesh('Terrain heightfield', '#A7B6A0')
    for r in range(nr-1):
        for c in range(nc-1):
            for bottom in (False, True):
                a,b,k,e = p(r,c,bottom),p(r,c+1,bottom),p(r+1,c+1,bottom),p(r+1,c,bottom)
                m.tri(*( (a,k,b) if bottom else (a,b,k) )); m.tri(*( (a,e,k) if bottom else (a,k,e) ))
    # Traverse footprint counter-clockwise, outward side normals.
    rim = [(0,c) for c in range(nc)] + [(r,nc-1) for r in range(1,nr)] + [(nr-1,c) for c in range(nc-2,-1,-1)] + [(r,0) for r in range(nr-2,0,-1)]
    for a,b in zip(rim,rim[1:]+rim[:1]):
        lo,hi,top_hi,top_lo = p(*a,True),p(*b,True),p(*b),p(*a)
        m.tri(lo,hi,top_hi); m.tri(lo,top_hi,top_lo)
    validate(m.vertices,m.faces)
    return m
