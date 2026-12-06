# -*- coding: utf-8 -*-
import sys, time, itertools
from fractions import Fraction as F
import numpy as np
from usq import *
LOG = 'controls.log'
h = F(1, 2)
def s2(c): return el(0, c)          # c*sqrt2
def s3(c): return el(0, 0, c)
which = sys.argv[1:]

if 'k6' in which:
    # Burr: midpoints-type configuration (e_i+e_j)/sqrt2 in R^6; squares = 4-cycles of K6; R(C4,C4)=6 => UNSAT
    for n in (5, 6):
        pts = []
        for i, j in itertools.combinations(range(n), 2):
            v = [el(0)] * n; v[i] = s2(h); v[j] = s2(h)
            pts.append(np.stack(v))
        ps = PointSet(np.array(pts))
        report('K%d edge configuration in R^%d' % (n, n), ps, log=LOG)

if 'hhl' in which:
    e = vec(1, 0, 0)
    vs = [vec(0, 1, 0), vec(0, h, s3(h)), vec(0, -h, s3(h))]
    ws = [vec(0, 0, 1), vec(0, s3(-h), h), vec(0, s3(-h), -h)]
    lab = {}
    z = vec(0, 0, 0)
    order = [z, ws[0], vs[0], vs[0] + ws[0], e, e + ws[0], e + vs[0], e + vs[0] + ws[0],
             ws[1], vs[1], vs[1] + ws[1], e + ws[1], e + vs[1], e + vs[1] + ws[1],
             ws[2], vs[2], vs[2] + ws[2], e + ws[2], e + vs[2], e + vs[2] + ws[2]]
    P = np.array(order)
    ps = PointSet(P); assert ps.N == 20
    sq = ps.squares()
    # copies of T and S by exact squared-distance multiset {1,1,1,1,2,2}
    TWO2 = 2 * ONE2
    S = []; T = []
    for c in itertools.combinations(range(20), 4):
        ds = []
        for a, b in itertools.combinations(c, 2):
            d = P[a] - P[b]; ds.append(tuple(fdot(d, d)))
        n1 = sum(1 for x in ds if x == tuple(ONE2)); n2 = sum(1 for x in ds if x == tuple(TWO2))
        if n1 == 4 and n2 == 2:
            prs = [p for p, x in zip(itertools.combinations(c, 2), ds) if x == tuple(TWO2)]
            (S if not set(prs[0]) & set(prs[1]) else T).append(c)
    print('HHL 20 pts: squares via enumerator=%d ; multiset S=%d T=%d' % (len(sq), len(S), len(T)))
    assert set(S) == set(tuple(sorted(x)) for x in sq.tolist())
    col = np.arange(1 << 20, dtype=np.int64)
    def nonconst(sets):
        ok = np.ones(1 << 20, bool)
        for c in sets:
            m = sum(1 << i for i in c)
            x = col & m
            ok &= (x != 0) & (x != m)
        return ok
    okS = nonconst(S); okT = nonconst(T)
    line = 'HHL 20 pts: colourings with no mono S = %d ; no mono S and no mono T = %d ; no mono T = %d' % (okS.sum(), (okS & okT).sum(), okT.sum())
    print(line); open(LOG, 'a', encoding='utf-8').write(line + '\n')

if 'plane' in which:
    # negative controls in the plane (embedded in R^3, z=0)
    U = [vec(1, 0, 0), vec(0, 1, 0), vec(h, s3(h), 0), vec(s3(-h), h, 0), vec(s3(h), h, 0), vec(-h, s3(h), 0),
         vec(s2(h), s2(h), 0), vec(s2(-h), s2(h), 0)]
    U = np.array(U + [-u for u in U])
    for k in (2, 3, 4):
        ps = PointSet(minkowski(U[[0, 1, 8, 9]], k * 3)); report('plane Z^2 radius %d' % (k * 3), ps, log=LOG)
    for k in (2, 3, 4):
        ps = PointSet(minkowski(U[[0,1,2,3,4,5,8,9,10,11,12,13]], k)); report('plane 12 dirs (30deg) radius %d' % k, ps, log=LOG)
    for k in (2, 3):
        ps = PointSet(minkowski(U, k)); report('plane 16 dirs (30deg+45deg) radius %d' % k, ps, log=LOG)

if 'r4' in which:
    # D4 lattice (min distance 1) boxes
    for m in (2, 3, 4):
        pts = []
        for c in itertools.product(range(m + 1), repeat=4):
            if sum(c) % 2 == 0:
                pts.append(np.stack([s2(F(x, 2)) for x in c]))
        ps = PointSet(np.array(pts)); report('R4: D4 box side %d' % m, ps, log=LOG)

if 'c600' in which:
    q = F(1, 4)
    phi2 = el(q, 0, 0, 0, q)      # phi/2
    iph2 = el(-q, 0, 0, 0, q)     # 1/(2phi)
    V = []
    for i in range(4):
        for s in (1, -1):
            v = [el(0)] * 4; v[i] = el(s); V.append(np.stack(v))
    for sg in itertools.product((1, -1), repeat=4):
        V.append(np.stack([el(F(s, 2)) for s in sg]))
    def parity(p):
        return sum(1 for i in range(4) for j in range(i) if p[j] > p[i]) % 2
    base = [phi2, el(h), iph2, el(0)]
    for p in itertools.permutations(range(4)):
        if parity(p): continue
        for sg in itertools.product((1, -1), repeat=3):
            sgn = list(sg) + [1]
            v = [None] * 4
            for k in range(4):
                v[p[k]] = base[k] * sgn[k]
            V.append(np.stack(v))
    V = PointSet(np.array(V)).P
    print('600-cell vertices', len(V), 'all unit:', np.all(fdot(V, V) == ONE2))
    ps = PointSet(V); report('R4: 600-cell vertices', ps, log=LOG)
    ps = PointSet(np.concatenate([V, np.zeros((1, 4, NB), np.int64)])); report('R4: 600-cell + centre', ps, log=LOG)
    if 'big' in which:
        ps = PointSet(minkowski(V, 2)); report('R4: 600-cell Minkowski radius 2', ps, log=LOG)
