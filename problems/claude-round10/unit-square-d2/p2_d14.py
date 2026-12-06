# -*- coding: utf-8 -*-
"""Windows in the module of Q(sqrt2) unit vectors with denominator D (D = 14: 1701 directions, 2430 orthogonal pairs).
Point sets: W_R = { x in {0} u U u (U+U) : Q(x) <= R },  Q(x) = sum (a_i^2 + 2 b_i^2)/D^2 for x_i = (a_i + b_i sqrt2)/D
(unit vectors have Q = 1).  All arithmetic in integers.  Writes CNF and solves with cadical153 (subprocess, time limit).
Usage: python p2_d14.py D R1,R2,... timelimit"""
import sys, time, subprocess, numpy as np
D = int(sys.argv[1]); Rs = [float(x) for x in sys.argv[2].split(',')]; tl = int(sys.argv[3])
d = np.load('p2_M_Q2_den%d.npz' % D); V = d['V'].reshape(-1, 6); PA = d['PA']; PB = d['PB']
U = np.concatenate([V, -V])                                        # signed unit vectors, flattened (a1,b1,a2,b2,a3,b3)
w = np.array([1, 2, 1, 2, 1, 2])
def Qn(X): return (X * X * w).sum(-1)                                # = D^2 * Q
log = open('p2_d14.log', 'a', encoding='utf-8')
def key(X): 
    k = np.zeros(len(X), dtype=np.int64)
    for c in range(6): k = k * 1024 + (X[:, c] + 512)
    return k
for R in Rs:
    t0 = time.time(); lim = R * D * D + 1e-9
    pts = [np.zeros((1, 6), np.int64), U[Qn(U) <= lim]]
    for i in range(len(U)):
        S = U[i] + U[i:]; S = S[Qn(S) <= lim]
        if len(S): pts.append(S)
    P = np.unique(np.concatenate(pts), axis=0)
    kP = key(P); order = np.argsort(kP); sk = kP[order]
    def lookup(X):
        k = key(X); pos = np.searchsorted(sk, k); pos[pos >= len(sk)] = 0
        return np.where(sk[pos] == k, order[pos], -1)
    nb = np.stack([lookup(P + V[u]) for u in range(len(V))])       # (ndir, N) index of p + u
    nbm = np.stack([lookup(P - V[u]) for u in range(len(V))])
    sq = set()
    for a, b in zip(PA, PB):
        for na in (nb[a], nbm[a]):
            for nbb in (nb[b], nbm[b]):
                p = np.nonzero((na >= 0) & (nbb >= 0))[0]
                if not len(p): continue
                q = nbb[na[p]]; g = q >= 0
                for x, y, z, t in zip(p[g].tolist(), na[p[g]].tolist(), q[g].tolist(), nbb[p[g]].tolist()): sq.add(tuple(sorted((x, y, z, t))))
    sq = np.array(sorted(sq), dtype=np.int64).reshape(-1, 4)
    # 2-core
    alive = np.ones(len(sq), bool)
    while len(sq):
        deg = np.bincount(sq[alive].ravel(), minlength=len(P)); bad = (deg[sq] < 2).any(1) & alive
        if not bad.any(): break
        alive &= ~bad
    sqc = sq[alive]; used = np.unique(sqc); remap = -np.ones(len(P), int); remap[used] = np.arange(len(used)); E = remap[sqc]
    line = 'D=%d window Q<=%.3f: %d points, %d squares | core %d points, %d squares, ratio %.2f | enum %.0fs' % (D, R, len(P), len(sq), len(used), len(E), len(E) / max(len(used), 1), time.time() - t0)
    res = ''
    if len(E):
        tag = 'cnf/p2_d%d_Q%.3f' % (D, R)
        with open(tag + '.cnf', 'w') as g:
            g.write('p cnf %d %d\n1 0\n' % (len(used), 2 * len(E) + 1))
            for r in E.tolist():
                g.write('%d %d %d %d 0\n' % tuple(v + 1 for v in r)); g.write('%d %d %d %d 0\n' % tuple(-v - 1 for v in r))
        np.save(tag + '.points.npy', P[used]); np.save(tag + '.squares.npy', E)
        t1 = time.time()
        try:
            out = subprocess.run([sys.executable, 'satrun.py', tag + '.cnf'], capture_output=True, text=True, timeout=tl).stdout.split(); res = out[0] if out else 'ERR'
        except subprocess.TimeoutExpired: res = 'TIMEOUT'
        line += ' | cadical153 %s %.0fs' % (res, time.time() - t1)
    print(line, flush=True); log.write(time.strftime('%H:%M:%S ') + line + '\n'); log.flush()
