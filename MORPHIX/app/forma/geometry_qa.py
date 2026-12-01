"""G0 structural QA for indexed meshes and binary STL. Not a general collision solver."""
from collections import defaultdict
import math, struct

class GeometryQAError(ValueError): pass

def validate_reference(vertices, faces, *, weld=False):
    """Pure-Python reference implementation (G0.2), kept for cross-checking.
    Check finite coordinates, triangle degeneracy, edge/fan topology and volume.

    weld=True uses exact coordinate equality (no tolerance-based repair).
    Nested shells and intersections are not classified by this validator.
    """
    if vertices is None or faces is None or not len(vertices) or not len(faces): raise GeometryQAError('Mesh vuota')
    if len(faces) > 3_000_000: raise GeometryQAError('Mesh oltre il budget di validazione')
    faces = [[int(i) if type(i).__name__.startswith(('int', 'uint')) and not isinstance(i, bool) else i for i in f] for f in faces]
    vs=[]; remap=[]; keys={}
    for v in vertices:
        if len(v)!=3 or not all(math.isfinite(x) for x in v): raise GeometryQAError('Coordinate non finite o non valide')
        p=tuple(v)
        if weld:
            if p not in keys: keys[p]=len(vs); vs.append(p)
            remap.append(keys[p])
        else: remap.append(len(vs)); vs.append(p)
    edges=defaultdict(list); links=defaultdict(lambda:defaultdict(set)); used=set(); facekeys=set(); contributions=[]
    origin=vs[0]
    for f in faces:
        if len(f)!=3 or any(not isinstance(i,int) or i<0 or i>=len(remap) for i in f): raise GeometryQAError('Indice faccia non valido')
        a,b,c=(remap[i] for i in f)
        if len({a,b,c})!=3: raise GeometryQAError('Triangolo degenere')
        key=tuple(sorted((a,b,c)))
        if key in facekeys: raise GeometryQAError('Faccia duplicata')
        facekeys.add(key); used.update((a,b,c))
        p,q,r=(vs[i] for i in (a,b,c)); u=[q[i]-p[i] for i in range(3)]; v=[r[i]-p[i] for i in range(3)]
        cross=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
        if not any(cross): raise GeometryQAError('Triangolo di area zero')
        contributions.append(sum((p[i]-origin[i])*cross[i] for i in range(3))/6)
        for x,y,z in ((a,b,c),(b,c,a),(c,a,b)):
            edges[tuple(sorted((x,y)))].append(x<y)
            links[x][y].add(z); links[x][z].add(y)
    if len(used)!=len(vs): raise GeometryQAError('Vertice non utilizzato')
    if any(len(d)!=2 or d[0]==d[1] for d in edges.values()): raise GeometryQAError('Spigolo aperto, non manifold o orientamento incoerente')
    for neighbors in links.values():
        if any(len(adj)!=2 for adj in neighbors.values()): raise GeometryQAError('Fan di vertice non manifold')
        start=next(iter(neighbors)); seen={start}; todo=[start]
        while todo:
            for k in neighbors[todo.pop()]-seen: seen.add(k); todo.append(k)
        if len(seen)!=len(neighbors): raise GeometryQAError('Fan di vertice disconnesso: contatto puntuale')
    volume=math.fsum(contributions)
    if not math.isfinite(volume) or volume<=0: raise GeometryQAError('Volume firmato non positivo')
    return {'vertices':len(vs),'triangles':len(faces),'volume_mm3':volume,'intersection_check':'NOT_RUN','nested_shell_check':'NOT_RUN'}

def validate(vertices, faces, *, weld=False):
    """Check finite coordinates, triangle degeneracy, edge/fan topology and volume.
    Vectorised equivalent of validate_reference (same checks, order and
    messages). weld=True uses exact coordinate equality (no tolerance repair).
    Nested shells and intersections are checked by inspect(), not here."""
    import numpy as np
    if vertices is None or faces is None or not len(vertices) or not len(faces): raise GeometryQAError('Mesh vuota')
    if len(faces) > 3_000_000: raise GeometryQAError('Mesh oltre il budget di validazione')
    try:
        V = np.asarray(vertices, dtype=np.float64)
    except (TypeError, ValueError) as e:
        raise GeometryQAError('Coordinate non finite o non valide') from e
    if V.ndim != 2 or V.shape[1] != 3 or not np.isfinite(V).all(): raise GeometryQAError('Coordinate non finite o non valide')
    try:
        raw = [list(f) for f in faces]
    except TypeError as e:
        raise GeometryQAError('Indice faccia non valido') from e
    if any(len(f) != 3 or any(isinstance(i, bool) or not isinstance(i, (int, np.integer)) for i in f) for f in raw):
        raise GeometryQAError('Indice faccia non valido')
    F = np.asarray(raw, dtype=np.int64)
    if (F < 0).any() or (F >= len(V)).any(): raise GeometryQAError('Indice faccia non valido')
    if weld:
        W, inv = np.unique(V, axis=0, return_inverse=True); remap = inv.reshape(-1)
        # keep first-occurrence order like the reference (origin = first vertex)
        order = np.full(len(W), len(V)); np.minimum.at(order, remap, np.arange(len(V)))
        rank = np.empty(len(W), np.int64); rank[np.argsort(order)] = np.arange(len(W)); remap = rank[remap]
        W = V[np.sort(order)]
    else:
        W, remap = V, np.arange(len(V))
    T = remap[F]
    if ((T[:, 0] == T[:, 1]) | (T[:, 1] == T[:, 2]) | (T[:, 0] == T[:, 2])).any(): raise GeometryQAError('Triangolo degenere')
    key = np.sort(T, 1); kk = (key[:, 0] * len(W) + key[:, 1]) * len(W) + key[:, 2] if len(W) < 2_000_000 else None
    if kk is not None:
        if len(np.unique(kk)) != len(kk): raise GeometryQAError('Faccia duplicata')
    elif len(np.unique(key, axis=0)) != len(key): raise GeometryQAError('Faccia duplicata')
    P, Q, R = W[T[:, 0]], W[T[:, 1]], W[T[:, 2]]
    cross = np.cross(Q - P, R - P)
    if not cross.any(1).all(): raise GeometryQAError('Triangolo di area zero')
    if len(np.unique(T)) != len(W): raise GeometryQAError('Vertice non utilizzato')
    # directed edges: every undirected edge exactly twice, opposite directions
    a = T.reshape(-1); b = T[:, [1, 2, 0]].reshape(-1)
    lo, hi = np.minimum(a, b), np.maximum(a, b); ek = lo * len(W) + hi; fwd = a < b
    order = np.argsort(ek, kind='stable'); ek_s = ek[order]; fwd_s = fwd[order]
    starts = np.concatenate(([0], np.nonzero(ek_s[1:] != ek_s[:-1])[0] + 1)); counts = np.diff(np.append(starts, len(ek_s)))
    if (counts != 2).any() or (fwd_s[starts] == fwd_s[starts + 1]).any():
        raise GeometryQAError('Spigolo aperto, non manifold o orientamento incoerente')
    # vertex fans: corners (face, vertex) connected across shared edges must form one component per vertex
    nF = len(T); corner_v = T.reshape(-1)
    face_of = np.repeat(np.arange(nF), 3)
    e_face = face_of[order]; f1 = e_face[starts]; f2 = e_face[starts + 1]
    u = lo[order][starts]; v = hi[order][starts]
    def corner(fc, vert):
        tri = T[fc]; pos = np.argmax(tri == vert[:, None], 1); return fc * 3 + pos
    A = np.concatenate([corner(f1, u), corner(f1, v)]); B = np.concatenate([corner(f2, u), corner(f2, v)])
    label = np.arange(3 * nF)
    for _ in range(10_000):
        m = np.minimum(label[A], label[B]); new = label.copy()
        np.minimum.at(new, A, m); np.minimum.at(new, B, m); new = new[new]
        if np.array_equal(new, label): break
        label = new
    pair = np.unique(corner_v * (3 * nF) + label)
    if len(pair) != len(W): raise GeometryQAError('Fan di vertice disconnesso: contatto puntuale')
    o = W[0]
    volume = math.fsum((np.einsum('ij,ij->i', P - o, cross) / 6).tolist())
    if not math.isfinite(volume) or volume <= 0: raise GeometryQAError('Volume firmato non positivo')
    return {'vertices': len(W), 'triangles': len(faces), 'volume_mm3': volume, 'intersection_check': 'NOT_RUN', 'nested_shell_check': 'NOT_RUN'}


def validate_binary_stl(data):
    if len(data)<84: raise GeometryQAError('STL troncato')
    count=struct.unpack_from('<I',data,80)[0]
    if len(data)!=84+50*count or not count: raise GeometryQAError('Lunghezza STL incoerente')
    vertices=[]; faces=[]
    for i in range(count):
        record=struct.unpack_from('<12fH',data,84+50*i)
        if not all(math.isfinite(x) for x in record[:12]): raise GeometryQAError('STL contiene NaN/Inf')
        n=len(vertices); vertices.extend([record[3:6],record[6:9],record[9:12]]); faces.append([n,n+1,n+2])
    return validate(vertices,faces,weld=True)


# ---------------------------------------------------------------------------
# K02 extension (G0-04): shells, nesting/cavities, intersections and contacts.
# Independent of the CSG kernel: numpy + exact rational fallback only.
# All pair work is vectorised; Python loops run only over uncertain predicates.
# ---------------------------------------------------------------------------
from fractions import Fraction
import numpy as _np

MAX_INSPECT_TRIANGLES = 1_500_000
MAX_PAIRS = 6_000_000
_CHUNK = 250_000
# Shewchuk o3derrboundA is (7 + 56 eps) eps ~ 7.77e-16; x8 margin, perm >= his permanent.
_ERRBOUND = 7.771561172376103e-16 * 8


def _orient3d_np(a, b, c, d):
    ad, bd, cd = a - d, b - d, c - d
    det = (ad[..., 0] * (bd[..., 1] * cd[..., 2] - bd[..., 2] * cd[..., 1])
           - ad[..., 1] * (bd[..., 0] * cd[..., 2] - bd[..., 2] * cd[..., 0])
           + ad[..., 2] * (bd[..., 0] * cd[..., 1] - bd[..., 1] * cd[..., 0]))
    perm = _np.abs(ad).sum(-1) * _np.abs(bd).sum(-1) * _np.abs(cd).sum(-1)
    return _np.sign(det), _np.abs(det) > _ERRBOUND * perm


def _orient3d_exact(a, b, c, d):
    """Exact sign: floats are dyadic rationals, so scale all 12 coordinates by a
    common power of two and evaluate the determinant with Python integers."""
    ratios = [float(x).as_integer_ratio() for p in (a, b, c, d) for x in p]
    k = max(den.bit_length() for _, den in ratios) - 1
    v = [n << (k - (den.bit_length() - 1)) for n, den in ratios]
    ax, ay, az, bx, by, bz, cx, cy, cz, dx, dy, dz = v
    ax -= dx; ay -= dy; az -= dz; bx -= dx; by -= dy; bz -= dz; cx -= dx; cy -= dy; cz -= dz
    det = ax * (by * cz - bz * cy) - ay * (bx * cz - bz * cx) + az * (bx * cy - by * cx)
    return (det > 0) - (det < 0)


def _orient(a, b, c, d):
    """Exact orient3d sign for arrays of points (static filter + rational fallback)."""
    s, ok = _orient3d_np(a, b, c, d)
    s = s.astype(_np.int8)
    # exact shortcut: four points sharing one coordinate lie on an axis plane
    axis_plane = ((a == b) & (b == c) & (c == d)).any(-1)
    s[~ok & axis_plane] = 0; ok = ok | axis_plane
    for i in _np.nonzero(~ok)[0]:
        s[i] = _orient3d_exact(a[i], b[i], c[i], d[i])
    return s


def _seg_tri(p, q, A, B, C):
    """Segment PQ vs closed triangle ABC, vectorised and exact in sign.
    2 = transversal crossing (P and Q strictly on opposite sides, hit inside or
    on the boundary); 1 = touching (endpoint on the plane inside the triangle);
    0 = none. Also returns the coplanar mask (both endpoints on the plane)."""
    o1 = _orient(A, B, C, p); o2 = _orient(A, B, C, q)
    coplanar = (o1 == 0) & (o2 == 0)
    need = _np.nonzero((o1 * o2 <= 0) & ~coplanar)[0]  # side predicates only where relevant
    inside = _np.zeros(len(o1), bool)
    if len(need):
        pn, qn = p[need], q[need]
        s1 = _orient(pn, qn, A[need], B[need]); s2 = _orient(pn, qn, B[need], C[need]); s3 = _orient(pn, qn, C[need], A[need])
        inside[need] = ((s1 >= 0) & (s2 >= 0) & (s3 >= 0)) | ((s1 <= 0) & (s2 <= 0) & (s3 <= 0))
    strict = (o1 * o2 < 0) & inside
    touch = (o1 * o2 == 0) & ~coplanar & inside
    return _np.where(strict, 2, _np.where(touch, 1, 0)).astype(_np.int8), coplanar


def _sat_overlap(t1, t2, strict):
    """Vectorised 2D separating-axis test for coplanar triangle pairs, projected on
    the dominant axis of t1's normal. strict=True ignores pure boundary contact
    (used for neighbours sharing a vertex)."""
    n = _np.cross(t1[:, 1] - t1[:, 0], t1[:, 2] - t1[:, 0]); ax = _np.argmax(_np.abs(n), 1)
    keep = _np.array([[1, 2], [0, 2], [0, 1]])[ax]
    rows = _np.arange(len(t1))[:, None, None]
    a = t1[rows, _np.arange(3)[None, :, None], keep[:, None, :]]
    b = t2[rows, _np.arange(3)[None, :, None], keep[:, None, :]]
    separated = _np.zeros(len(t1), bool)
    scale = _np.abs(_np.concatenate([a, b], 1)).max((1, 2)) + 1.0
    tol = 1e-12 * scale * scale
    for poly in (a, b):
        for i in range(3):
            e = poly[:, (i + 1) % 3] - poly[:, i]; nrm = _np.stack([-e[:, 1], e[:, 0]], 1)
            pa = _np.einsum('kij,kj->ki', a, nrm); pb = _np.einsum('kij,kj->ki', b, nrm)
            if strict:
                sep = (pa.max(1) <= pb.min(1) + tol) | (pb.max(1) <= pa.min(1) + tol)
            else:
                sep = (pa.max(1) < pb.min(1) - tol) | (pb.max(1) < pa.min(1) - tol)
            separated |= sep
    return ~separated


def _weld(vertices, faces):
    V = _np.asarray(vertices, dtype=_np.float64); F = _np.asarray(faces, dtype=_np.int64)
    if V.ndim != 2 or V.shape[1] != 3 or not _np.isfinite(V).all():
        raise GeometryQAError('Coordinate non finite o non valide')
    if F.ndim != 2 or F.shape[1] != 3 or (F < 0).any() or (F >= len(V)).any():
        raise GeometryQAError('Indice faccia non valido')
    if len(F) > MAX_INSPECT_TRIANGLES:
        raise GeometryQAError('Mesh oltre il budget di ispezione')
    W, inv = _np.unique(V, axis=0, return_inverse=True)
    return W, inv.reshape(-1)[F]


def _candidate_pairs(W, F):
    """Uniform-grid broad phase with vectorised AABB filter. Returns unique i<j."""
    T = W[F]; lo = T.min(1); hi = T.max(1)
    ext = _np.median((hi - lo).max(1)) if len(F) else 1.0
    cell = max(float(ext) * 2, 1e-9)
    c0 = _np.floor(lo / cell).astype(_np.int64); c1 = _np.floor(hi / cell).astype(_np.int64)
    span = c1 - c0 + 1; count = span.prod(1)
    # Large triangles (e.g. flat faces next to fine curves) would be replicated in
    # thousands of cells: test them directly against all AABBs instead.
    large = _np.nonzero(count > 27)[0]; small = _np.nonzero(count <= 27)[0]
    LI, LJ = [], []; total = 0
    for s0 in range(0, len(large), 64):  # blocks of large triangles vs all AABBs
        blk = large[s0:s0 + 64]
        hit = _np.all(lo[None, :, :] <= hi[blk, None, :], 2) & _np.all(hi[None, :, :] >= lo[blk, None, :], 2)
        r, j = _np.nonzero(hit); LI.append(blk[r]); LJ.append(j); total += len(j)
        if total > MAX_PAIRS:
            raise GeometryQAError('Budget coppie di intersezione superato')
    count = count[small]; c0 = c0[small]; span = span[small]
    tri = _np.repeat(small, count)
    local = _np.arange(count.sum()) - _np.repeat(_np.cumsum(count) - count, count)
    sp = _np.repeat(span, count, axis=0); base = _np.repeat(c0, count, axis=0)
    ix = local % sp[:, 0]; iy = (local // sp[:, 0]) % sp[:, 1]; iz = local // (sp[:, 0] * sp[:, 1])
    cells = base + _np.stack([ix, iy, iz], 1)
    if len(cells):
        cells -= cells.min(0); dims = cells.max(0) + 1
        key = (cells[:, 0] * dims[1] + cells[:, 1]) * dims[2] + cells[:, 2]  # exact mixed radix
        order = _np.lexsort((tri, key)); key = key[order]; tri = tri[order]
    I, J = [], []; d = 1
    while d < len(tri):
        same = key[d:] == key[:-d]
        if not same.any():
            break
        I.append(tri[:-d][same]); J.append(tri[d:][same]); total += int(same.sum()); d += 1
        if total > 4 * MAX_PAIRS:
            raise GeometryQAError('Budget coppie di intersezione superato')
    I += LI; J += LJ
    if not I:
        return _np.zeros(0, _np.int64), _np.zeros(0, _np.int64)
    I = _np.concatenate(I).astype(_np.int64); J = _np.concatenate(J).astype(_np.int64)
    a = _np.minimum(I, J); b = _np.maximum(I, J); m = a != b
    pair = _np.sort(a[m] * len(F) + b[m])
    if len(pair):
        pair = pair[_np.concatenate(([True], pair[1:] != pair[:-1]))]
    I = pair // len(F); J = pair % len(F)
    ov = _np.all(lo[I] <= hi[J], 1) & _np.all(hi[I] >= lo[J], 1)
    I, J = I[ov], J[ov]
    if len(I) > MAX_PAIRS:
        raise GeometryQAError('Budget coppie di intersezione superato')
    return I, J


def _classify(W, F, I, J):
    """Per-pair code: 2 intersection, 1 contact, 0 clean."""
    fa, fb = F[I], F[J]
    eq = fa[:, :, None] == fb[:, None, :]
    shared = eq.sum((1, 2)); code = _np.zeros(len(I), _np.int8)
    # -- no shared vertex: 6 edge/triangle tests + coplanar overlap
    m = _np.nonzero(shared == 0)[0]
    if len(m):
        ta, tb = W[fa[m]], W[fb[m]]; c = _np.zeros(len(m), _np.int8); copl = _np.ones(len(m), bool)
        for A, Bt in ((ta, tb), (tb, ta)):
            for e in range(3):
                k, cp = _seg_tri(A[:, e], A[:, (e + 1) % 3], Bt[:, 0], Bt[:, 1], Bt[:, 2]); c = _np.maximum(c, k); copl &= cp
        if copl.any():
            ov = _sat_overlap(ta[copl], tb[copl], strict=False); cc = c[copl]; cc[ov] = _np.maximum(cc[ov], 1); c[copl] = cc
        code[m] = c
    # -- one shared vertex: opposite edge of each against the other + coplanar overlap
    m = _np.nonzero(shared == 1)[0]
    if len(m):
        ea = eq[m]; ia = ea.any(2).argmax(1); ib = ea.any(1).argmax(1); r = _np.arange(len(m))
        A, B = fa[m], fb[m]; c = _np.zeros(len(m), _np.int8)
        for X, Y, ix in ((A, B, ia), (B, A, ib)):
            p = W[X[r, (ix + 1) % 3]]; q = W[X[r, (ix + 2) % 3]]; ty = W[Y]
            k, _ = _seg_tri(p, q, ty[:, 0], ty[:, 1], ty[:, 2]); c = _np.maximum(c, k)
        ta, tb = W[A], W[B]
        o = _orient(ta[:, 0], ta[:, 1], ta[:, 2], W[B[r, (ib + 1) % 3]]); o2 = _orient(ta[:, 0], ta[:, 1], ta[:, 2], W[B[r, (ib + 2) % 3]])
        copl = (o == 0) & (o2 == 0)
        if copl.any():
            ov = _sat_overlap(ta[copl], tb[copl], strict=True); cc = c[copl]; cc[ov] = _np.maximum(cc[ov], 1); c[copl] = cc
        code[m] = c
    # -- shared edge: coplanar fold-back (opposite vertices on the same side)
    m = _np.nonzero(shared == 2)[0]
    if len(m):
        A, B = fa[m], fb[m]; inA = (A[:, :, None] == B[:, None, :]).any(2); inB = (B[:, :, None] == A[:, None, :]).any(2)
        r = _np.arange(len(m)); oa = W[A[r, (~inA).argmax(1)]]; ob = W[B[r, (~inB).argmax(1)]]
        ta = W[A]; on_plane = _orient(ta[:, 0], ta[:, 1], ta[:, 2], ob) == 0
        sh = A[inA].reshape(-1, 2); e0, e1 = W[sh[:, 0]], W[sh[:, 1]]
        nrm = _np.cross(ta[:, 1] - ta[:, 0], ta[:, 2] - ta[:, 0])
        sa = _np.sign(_np.einsum('ij,ij->i', _np.cross(e1 - e0, oa - e0), nrm))
        sb = _np.sign(_np.einsum('ij,ij->i', _np.cross(e1 - e0, ob - e0), nrm))
        code[m[on_plane & (sa == sb)]] = 1
    return code


def intersections(vertices, faces, max_report=50):
    """Detect intersections and contacts between triangles of one indexed mesh,
    after exact welding. Shared-vertex and shared-edge neighbours are checked
    for overlap and coplanar folds. Returns counts and example pairs."""
    W, F = _weld(vertices, faces)
    I, J = _candidate_pairs(W, F)
    codes = _np.zeros(len(I), _np.int8)
    for s in range(0, len(I), _CHUNK):
        codes[s:s + _CHUNK] = _classify(W, F, I[s:s + _CHUNK], J[s:s + _CHUNK])
    def listing(c):
        idx = _np.nonzero(codes == c)[0][:max_report]
        return [[int(I[k]), int(J[k])] for k in idx]
    return {'candidate_pairs': int(len(I)), 'intersecting': int((codes == 2).sum()), 'touching': int((codes == 1).sum()),
            'intersecting_pairs': listing(2), 'touching_pairs': listing(1),
            'method': 'GRID+orient3d exact sign; vertex/edge neighbours and coplanar folds checked'}


_DIRS = _np.array([[0.5773, 0.5774, 0.5775], [0.2673, 0.5345, 0.8018], [-0.6, 0.48, 0.64], [0.7071, -0.3, 0.64],
                   [0.12, 0.9, -0.42], [-0.31, -0.77, 0.56], [0.83, 0.11, -0.546]])


def _ray_hits(o, d, tri):
    """Moller-Trumbore parity with tolerances relative to triangle size.
    Returns (hits, ambiguous)."""
    e1 = tri[:, 1] - tri[:, 0]; e2 = tri[:, 2] - tri[:, 0]
    p = _np.cross(d, e2); det = _np.einsum('ij,ij->i', e1, p)
    size = _np.linalg.norm(e1, axis=1) * _np.linalg.norm(e2, axis=1)
    par = _np.abs(det) <= 1e-10 * size
    safe = _np.where(par, 1, det)
    s = o - tri[:, 0]; u = _np.einsum('ij,ij->i', s, p) / safe
    q = _np.cross(s, e1); v = (q @ d) / safe; t = _np.einsum('ij,ij->i', e2, q) / safe
    eps = 1e-9; teps = 1e-9 * (1 + _np.abs(o).max())
    hit = ~par & (u > eps) & (v > eps) & (u + v < 1 - eps) & (t > teps)
    band = (u > -eps) & (v > -eps) & (u + v < 1 + eps) & (t > -teps)
    ambiguous = (band & ~hit & ~par).any() | (par & band & (_np.abs(_np.einsum('ij,ij->i', s, _np.cross(e1, e2))) <= 1e-10 * size * (1 + _np.abs(s).max()))).any()
    return int(hit.sum()), bool(ambiguous)


def shells(vertices, faces):
    """Connected shells (shared welded vertices), signed volume per shell and
    nesting depth by ray parity (AABB-pruned). Odd depth = cavity -> volume < 0."""
    W, F = _weld(vertices, faces)
    parent = _np.arange(len(W))
    def find(x):
        x = int(x)
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = int(parent[x])
        return x
    for a, b, c in F.tolist():
        ra = find(a); parent[find(b)] = ra; parent[find(c)] = ra
    roots = _np.array([find(f) for f in F[:, 0].tolist()])
    _, comp = _np.unique(roots, return_inverse=True); comp = comp.reshape(-1)
    order = _np.argsort(comp, kind='stable'); bounds = _np.searchsorted(comp[order], _np.arange(comp.max() + 2))
    groups = [order[bounds[i]:bounds[i + 1]] for i in range(comp.max() + 1)]
    T = W[F]; o = W[0]
    vol = _np.einsum('ij,ij->i', T[:, 0] - o, _np.cross(T[:, 1] - o, T[:, 2] - o)) / 6
    box = [(T[g].reshape(-1, 3).min(0), T[g].reshape(-1, 3).max(0)) for g in groups]
    result = []
    for s, g in enumerate(groups):
        probe = T[g[0]].mean(0); depth = 0; status = 'OK'
        for t, h in enumerate(groups):
            if t == s or (probe < box[t][0]).any() or (probe > box[t][1]).any():
                continue
            for d in _DIRS:
                hits, ambiguous = _ray_hits(probe, d, T[h])
                if not ambiguous:
                    depth += hits % 2; break
            else:
                status = 'BLOCKED'
        v = float(vol[g].sum())
        good = (depth % 2 == 0 and v > 0) or (depth % 2 == 1 and v < 0)
        result.append({'shell': s, 'triangles': int(len(g)), 'volume_mm3': v, 'depth': depth,
                       'role': 'cavity' if depth % 2 else 'solid',
                       'status': status if status != 'OK' else ('OK' if good else 'BAD_ORIENTATION')})
    return result


def inspect(vertices, faces, *, intersections_check=True):
    """Full K02 report. 'approved' is False if any mandatory check failed or did not run."""
    issues = []
    try:
        base = validate(vertices, faces, weld=True)
    except GeometryQAError as e:
        return {'approved': False, 'issues': [{'check': 'topology', 'severity': 'CRITICAL', 'message': str(e)}]}
    try:
        sh = shells(vertices, faces)
        inter = intersections(vertices, faces) if intersections_check else None
    except GeometryQAError as e:
        return {'approved': False, 'issues': [{'check': 'budget', 'severity': 'BLOCKING', 'message': str(e)}], 'topology': base}
    for s in sh:
        if s['status'] != 'OK':
            issues.append({'check': 'shells', 'severity': 'CRITICAL', 'message': f"Guscio {s['shell']}: {s['status']}"})
    if inter is None:
        issues.append({'check': 'self_intersection', 'severity': 'BLOCKING', 'message': 'Controllo non eseguito'})
    else:
        if inter['intersecting']:
            issues.append({'check': 'self_intersection', 'severity': 'CRITICAL', 'message': f"{inter['intersecting']} coppie di triangoli si intersecano", 'pairs': inter['intersecting_pairs']})
        if inter['touching']:
            issues.append({'check': 'contact', 'severity': 'CRITICAL', 'message': f"{inter['touching']} contatti o sovrapposizioni complanari tra triangoli", 'pairs': inter['touching_pairs']})
    base.update(intersection_check='NOT_RUN' if inter is None else ('PASS' if not inter['intersecting'] and not inter['touching'] else 'FAIL'),
                nested_shell_check='PASS' if all(s['status'] == 'OK' for s in sh) else 'FAIL')
    return {'approved': not issues, 'issues': issues, 'topology': base, 'shells': sh, 'intersections': inter}
