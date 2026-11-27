"""keyboard83 router: structured + 2-layer A* maze router.
Input : board_dump.json (pads exported from KiCad)
Output: routes.json (segments + vias) and preview PNG
"""
import json, math, heapq, sys, time
import numpy as np

D = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'board_dump.json'))
PADS = D['pads']
X0, Y0, X1, Y1 = 50.0, 35.0, 364.325, 183.825      # board outline (exact)
RES = 0.2                                          # grid (mm)
TW = 0.25                                          # track width
CLR = 0.2                                          # copper clearance
HCLR = 0.25                                        # hole clearance
EDGE = 0.5                                         # copper to edge
VIA_D, VIA_DR = 0.6, 0.3
KO_R = 3.0                                         # copper keep-out radius around M2 holes
M = 0.12                                           # grid-discretisation margin
NX = int(round((X1 - X0) / RES)) + 1
NY = int(round((Y1 - Y0) / RES)) + 1
LAYERS = ('F', 'B')

def gx(x): return int(round((x - X0) / RES))
def gy(y): return int(round((y - Y0) / RES))
def wx(i): return X0 + i * RES
def wy(j): return Y0 + j * RES

nets = sorted({p['net'] for p in PADS if p['net']})
NID = {n: i for i, n in enumerate(nets)}
FREE, HARD, CONFL = -1, -2, -3
# owner maps: T = where a track centre may go, V = where a via centre may go
T = {L: np.full((NY, NX), FREE, np.int32) for L in LAYERS}
V = {L: np.full((NY, NX), FREE, np.int32) for L in LAYERS}
JJ, II = np.mgrid[0:NY, 0:NX]
XX = X0 + II * RES; YY = Y0 + JJ * RES

def window(x0, y0, x1, y1, r):
    i0 = max(gx(x0 - r) - 1, 0); i1 = min(gx(x1 + r) + 2, NX)
    j0 = max(gy(y0 - r) - 1, 0); j1 = min(gy(y1 + r) + 2, NY)
    return slice(j0, j1), slice(i0, i1)

def mark(arr, sl, mask, owner):
    sub = arr[sl]
    if owner == HARD:
        sub[mask] = HARD; return
    cur = sub[mask]
    cur = np.where(cur == FREE, owner, np.where((cur == owner), owner, np.where(cur == HARD, HARD, CONFL)))
    sub[mask] = cur

def dist_rect(sl, x0, y0, x1, y1):
    X = XX[sl]; Y = YY[sl]
    dx = np.maximum(np.maximum(x0 - X, 0), X - x1)
    dy = np.maximum(np.maximum(y0 - Y, 0), Y - y1)
    return np.hypot(dx, dy)

def dist_seg(sl, ax, ay, bx, by):
    X = XX[sl]; Y = YY[sl]
    vx, vy = bx - ax, by - ay
    L2 = vx * vx + vy * vy
    t = np.zeros_like(X) if L2 == 0 else np.clip(((X - ax) * vx + (Y - ay) * vy) / L2, 0, 1)
    return np.hypot(X - (ax + t * vx), Y - (ay + t * vy))

def add_shape_rect(L, x0, y0, x1, y1, owner, extra_t=0.0, extra_v=0.0):
    rt = CLR + TW / 2 + M + extra_t; rv = CLR + VIA_D / 2 + M + extra_v
    sl = window(x0, y0, x1, y1, max(rt, rv))
    d = dist_rect(sl, x0, y0, x1, y1)
    mark(T[L], sl, d < rt, owner); mark(V[L], sl, d < rv, owner)

def add_shape_circle(L, cx, cy, r, owner, rt_base=CLR, rv_base=CLR):
    rt = r + rt_base + TW / 2 + M; rv = r + rv_base + VIA_D / 2 + M
    sl = window(cx, cy, cx, cy, max(rt, rv))
    d = np.hypot(XX[sl] - cx, YY[sl] - cy)
    mark(T[L], sl, d < rt, owner); mark(V[L], sl, d < rv, owner)

def add_segment(L, ax, ay, bx, by, owner, w=TW):
    rt = w / 2 + CLR + TW / 2 + M; rv = w / 2 + CLR + VIA_D / 2 + M
    sl = window(min(ax, bx), min(ay, by), max(ax, bx), max(ay, by), max(rt, rv))
    d = dist_seg(sl, ax, ay, bx, by)
    mark(T[L], sl, d < rt, owner); mark(V[L], sl, d < rv, owner)

def add_via(x, y, owner):
    for L in LAYERS:
        add_shape_circle(L, x, y, VIA_D / 2, owner)
    rr = VIA_DR + HCLR + M
    sl = window(x, y, x, y, rr)
    dd = np.hypot(XX[sl] - x, YY[sl] - y)
    for L in LAYERS:
        sub = V[L][sl]; sub[(dd < rr) & (dd > 1e-6)] = HARD

# ---------------- obstacles ----------------
# board edge
for L in LAYERS:
    for arr, r in ((T[L], EDGE + TW / 2 + M), (V[L], EDGE + VIA_D / 2 + M)):
        edge = (XX < X0 + r) | (XX > X1 - r) | (YY < Y0 + r) | (YY > Y1 - r)
        arr[edge] = HARD
PAD_BY_REF = {}
for p in PADS:
    PAD_BY_REF.setdefault(p['ref'], []).append(p)
    owner = NID[p['net']] if p['net'] else HARD
    x0, y0, x1, y1 = p['bbox']
    if p['attr'] == 3:       # NPTH hole (KiCad PAD_ATTRIB::NPTH = 3)
        r = max(p['drill'], p['w']) / 2
        for L in LAYERS:
            add_shape_circle(L, p['x'], p['y'], r, HARD, rt_base=HCLR, rv_base=HCLR)
            # mounting hardware keep-out: no copper within KO_R of the hole centre (standoff 5 mm, screw head 4 mm)
            add_shape_circle(L, p['x'], p['y'], KO_R, HARD, rt_base=0.0, rv_base=0.0)
        continue
    for L in p['layers']:
        if p['shape'] == 0 or (abs(p['w'] - p['h']) < 1e-6 and p['shape'] == 0):   # circle
            add_shape_circle(L, p['x'], p['y'], p['w'] / 2, owner)
        else:
            add_shape_rect(L, x0, y0, x1, y1, owner)
    if p['drill'] > 0:                        # any drill: via drill must keep hole-to-hole clearance (all nets)
        rr = p['drill'] / 2 + HCLR + VIA_DR / 2 + M
        sl = window(p['x'], p['y'], p['x'], p['y'], rr)
        dd = np.hypot(XX[sl] - p['x'], YY[sl] - p['y'])
        for L in LAYERS:
            sub = V[L][sl]; sub[dd < rr] = HARD
    if p['attr'] == 1:                        # no via inside SMD pads
        sl = window(x0, y0, x1, y1, VIA_D / 2 + M)
        dd = dist_rect(sl, x0, y0, x1, y1)
        for L in LAYERS:
            sub = V[L][sl]; sub[dd < VIA_D / 2 + M] = HARD
# U1 keep-out on B (rule area in footprint): no tracks/vias
u1 = PAD_BY_REF['U1']
ux = (min(p['x'] for p in u1) + max(p['x'] for p in u1)) / 2
uy = min(p['y'] for p in u1) + 10.16            # pad 23/1 row is at -10.16
for arr, rr in ((T['B'], TW / 2 + M), (V['B'], VIA_D / 2 + M)):
    sl = window(ux - 6.9, uy - 11.5, ux + 6.9, uy + 9.45, 1.0)
    d = dist_rect(sl, ux - 6.9, uy - 11.5, ux + 6.9, uy + 9.45)
    sub = arr[sl]; sub[d < rr] = HARD
# vias also may not sit under the module on F? (allowed: module is on B only)

SEGS = []   # (net, layer, x1,y1,x2,y2)
VIAS = []   # (net, x, y)

def commit_path(net, pts):
    """pts: list of (layer, x, y) in world coords, consecutive; layer change = via"""
    n = NID[net]
    for (La, ax, ay), (Lb, bx, by) in zip(pts, pts[1:]):
        if La != Lb:
            VIAS.append((net, ax, ay)); add_via(ax, ay, n)
        elif (ax, ay) != (bx, by):
            SEGS.append((net, La, ax, ay, bx, by)); add_segment(La, ax, ay, bx, by, n)

# ---------------- A1: diode anode -> socket pad (structured, B.Cu) ----------------
def pads_of(ref, num=None):
    return [p for p in PAD_BY_REF[ref] if num is None or p['num'] == num]

keys = sorted([r for r in PAD_BY_REF if r.startswith('SW')], key=lambda r: int(r[2:]))
for sw in keys:
    n = sw[2:]
    an = pads_of('D' + n, '2')[0]; ca = pads_of('D' + n, '1')[0]
    # socket pad with same net as anode, largest B pad
    sp = [p for p in PAD_BY_REF[sw] if p['net'] == an['net'] and p['layers'] == ['B']]
    sp = max(sp, key=lambda p: p['w'] * p['h'])
    x = an['x']
    commit_path(an['net'], [('B', x, an['y']), ('B', x, sp['y'])])

# ---------------- U1 escape stubs (reserved before anything else is routed) ----------------
STUB_END = {}
for p in PAD_BY_REF['U1']:
    if not p['net'].startswith('/'): continue
    px, py = p['x'], p['y']
    if abs(py - (uy + 11.46)) < 0.3:   continue                         # bottom row: routed straight from the pad
    if px < ux:                      ex, ey = ux - 12.2, py          # left column -> left
    else:                              ex, ey = ux + 12.2, py          # right column -> right
    commit_path(p['net'], [('B', px, py), ('B', ex, ey)])
    STUB_END[p['net']] = (gx(ex), gy(ey))

# ---------------- maze router ----------------
DIRS = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0),
        (1, 1, 1.4142), (1, -1, 1.4142), (-1, 1, 1.4142), (-1, -1, 1.4142)]

def route(net, src_cells, dst_cells, pref, via_cost=6.0, max_exp=2_500_000):
    """src/dst: sets of (L, i, j). pref: dict layer-> (cost_h, cost_v, cost_d) multipliers."""
    n = NID[net]
    okT = {L: ((T[L] == FREE) | (T[L] == n)) for L in LAYERS}
    okV = {L: ((V[L] == FREE) | (V[L] == n)) for L in LAYERS}
    okVia = okV['F'] & okV['B']
    dst = set(dst_cells)
    tx = np.mean([c[1] for c in dst]); ty = np.mean([c[2] for c in dst])
    def h(i, j):
        return min(math.hypot(i - c[1], j - c[2]) for c in dst) * 0.95 if len(dst) < 40 else math.hypot(i - tx, j - ty) * 0.5
    g = {}; prev = {}; pq = []
    for c in src_cells:
        g[c] = 0.0; heapq.heappush(pq, (h(c[1], c[2]), 0.0, c))
    exp = 0
    while pq:
        f, gc, c = heapq.heappop(pq)
        if gc > g.get(c, 1e18): continue
        if c in dst:
            path = [c]
            while path[-1] in prev: path.append(prev[path[-1]])
            return path[::-1]
        exp += 1
        if exp > max_exp: return None
        L, i, j = c
        ch, cv, cd = pref[L]
        for di, dj, base in DIRS:
            ni, nj = i + di, j + dj
            if not (0 <= ni < NX and 0 <= nj < NY): continue
            if not okT[L][nj, ni]: continue
            if di and dj:
                # diagonal: both orthogonal neighbours must be free too (keeps clearance on the corner)
                if not (okT[L][j, ni] and okT[L][nj, i]): continue
                step = base * cd
            elif di: step = base * ch
            else: step = base * cv
            nc = (L, ni, nj); ng = gc + step * RES
            # discourage turning: small penalty when direction changes
            if c in prev:
                pL, pi, pj = prev[c]
                if pL == L and (i - pi, j - pj) != (di, dj): ng += 0.15
            if ng < g.get(nc, 1e18):
                g[nc] = ng; prev[nc] = c; heapq.heappush(pq, (ng + h(ni, nj) * RES, ng, nc))
        if okVia[j, i]:
            oL = 'B' if L == 'F' else 'F'
            nc = (oL, i, j); ng = gc + via_cost
            if ng < g.get(nc, 1e18):
                g[nc] = ng; prev[nc] = c; heapq.heappush(pq, (ng + h(i, j) * RES, ng, nc))
    return None

def cells_of_pad(p, net):
    n = NID[net]; out = set()
    x0, y0, x1, y1 = p['bbox']
    for L in p['layers']:
        for j in range(gy(y0), gy(y1) + 1):
            for i in range(gx(x0), gx(x1) + 1):
                x, y = wx(i), wy(j)
                inside = (x0 + 0.05 <= x <= x1 - 0.05 and y0 + 0.05 <= y <= y1 - 0.05)
                if p['shape'] == 0: inside = math.hypot(x - p['x'], y - p['y']) <= p['w'] / 2 - 0.1
                if inside and T[L][j, i] in (FREE, n):
                    out.add((L, i, j))
    if not out:     # fall back to centre cell
        for L in p['layers']:
            out.add((L, gx(p['x']), gy(p['y'])))
    return out

def path_to_pts(path):
    pts = [(L, wx(i), wy(j)) for L, i, j in path]
    # simplify collinear runs
    out = [pts[0]]
    for k in range(1, len(pts) - 1):
        a, b_, c = out[-1], pts[k], pts[k + 1]
        if a[0] == b_[0] == c[0]:
            d1 = (round((b_[1] - a[1]) / RES), round((b_[2] - a[2]) / RES))
            d2 = (round((c[1] - b_[1]) / RES), round((c[2] - b_[2]) / RES))
            g1 = math.gcd(abs(d1[0]), abs(d1[1])) or 1; g2 = math.gcd(abs(d2[0]), abs(d2[1])) or 1
            if (d1[0] // g1, d1[1] // g1) == (d2[0] // g2, d2[1] // g2):
                continue
        out.append(b_)
    out.append(pts[-1])
    return out

TREE = {}   # net -> set of cells on its copper (for multi-terminal growth)
def tree_add(net, path=None, cells=None):
    s = TREE.setdefault(net, set())
    if cells: s |= set(cells)
    if path:
        for c in path: s.add(c)

FAIL = []
def connect(net, pad, pref, via_cost=6.0, label=''):
    src = cells_of_pad(pad, net)
    if net not in TREE or not TREE[net]:
        tree_add(net, cells=src); return True
    if src & TREE[net]:
        tree_add(net, cells=src); return True
    path = route(net, src, TREE[net], pref, via_cost)
    if path is None:
        FAIL.append((net, label)); print('FAIL', net, label, flush=True); return False
    pts = path_to_pts(path)
    commit_path(net, pts)
    tree_add(net, path=path, cells=src)
    return True

ROWP = {'B': (1.0, 1.6, 1.3), 'F': (2.5, 2.5, 2.5)}
COLP = {'F': (1.6, 1.0, 1.3), 'B': (2.5, 2.5, 2.5)}

t0 = time.time()
# rows: cathodes, left to right per row
for r in range(6):
    net = f'/ROW{r}'
    cath = [p for p in PADS if p['net'] == net and p['ref'].startswith('D')]
    cath.sort(key=lambda p: (round(p['y'] / 5), p['x']))
    # grow from the leftmost key of the most populated physical row
    for p in cath:
        connect(net, p, ROWP, 6.0, p['ref'])
    print('row', r, 'done', round(time.time() - t0, 1), 's', flush=True)
# columns: switch pin-1 THT pads, top to bottom
for c in range(14):
    net = f'/COL{c}'
    pins = [p for p in PADS if p['net'] == net and p['ref'].startswith('SW') and p['drill'] > 0]
    pins.sort(key=lambda p: p['y'])
    for p in pins:
        connect(net, p, COLP, 6.0, p['ref'])
    print('col', c, 'done', round(time.time() - t0, 1), 's', flush=True)
# controller links
U1P = {p['net']: p for p in PAD_BY_REF['U1'] if p['net'].startswith('/')}
FAN = {'F': (1.2, 1.2, 1.3), 'B': (1.2, 1.2, 1.3)}
order = sorted(U1P, key=lambda n: (0 if 'COL' in n else 1, int(''.join(ch for ch in n if ch.isdigit()))))
FIRST = ['/COL12', '/COL13', '/COL11']           # far-right columns first: they have the longest, most crowded run to U1
order = [n for n in FIRST if n in order] + [n for n in order if n not in FIRST]
for net in order:
    if net in STUB_END:
        i, j = STUB_END[net]; src = {('B', i, j)}
    else:
        src = cells_of_pad(U1P[net], net)
    path = route(net, src, TREE[net], FAN, 4.0)
    if path is None:
        FAIL.append((net, 'U1')); print('FAIL', net, 'U1')
    else:
        commit_path(net, path_to_pts(path)); tree_add(net, path=path)
    print('U1', net, round(time.time() - t0, 1), 's', flush=True)

json.dump({'segs': SEGS, 'vias': VIAS, 'fail': FAIL, 'track': TW}, open('routes.json', 'w'))
print('segments', len(SEGS), 'vias', len(VIAS), 'fails', FAIL)
