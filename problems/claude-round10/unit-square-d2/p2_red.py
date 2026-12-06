# -*- coding: utf-8 -*-
"""Reduction of a module (units file, quadratic field Q(sqrt m)) modulo a degree-one prime above p:
ring hom  Z[1/24][sqrt m] -> F_p,  sqrt m -> r  (r^2 = m mod p; r = 0 if p | m).   Needs p >= 5.
The image of the orthogonal unit pairs is a set of orthonormal pairs of F_p^3; if the hypergraph they span on F_p^3
is 2-colourable, the colouring pulls back to the whole module (all windows).
Usage: python p2_red.py units_Q5_8.npy p1,p2,... [timelimit]"""
import sys, time, itertools, subprocess, numpy as np
from p2_common import load

def run(uf, p, tl):
    V, B, C, PA, PB = load(uf)
    m = {'Q2': 2, 'Q3': 3, 'Q5': 5, 'Q6': 6}[uf.split('_')[1]]
    roots = sorted(set(r for r in range(p) if (r * r - m) % p == 0))
    out = []
    inv24 = pow(24, -1, p)
    for r in roots:
        U = ((V[:, :, 0] + V[:, :, 1] * r) * inv24) % p                       # (ndir, 3) in F_p
        assert ((U * U).sum(1) % p == 1).all() and ((U[PA] * U[PB]).sum(1) % p == 0).all()
        pairs = set()
        for a, b in zip(U[PA].tolist(), U[PB].tolist()):
            for sa in (1, -1):
                for sb in (1, -1):
                    x = tuple((sa * t) % p for t in a); y = tuple((sb * t) % p for t in b)
                    pairs.add((x, y) if x < y else (y, x))
        idx = lambda x: (x[0] % p) * p * p + (x[1] % p) * p + (x[2] % p)
        edges = set()
        for u, v in pairs:
            for x in itertools.product(range(p), repeat=3):
                edges.add(frozenset((idx(x), idx((x[0] + u[0], x[1] + u[1], x[2] + u[2])), idx((x[0] + v[0], x[1] + v[1], x[2] + v[2])),
                                     idx((x[0] + u[0] + v[0], x[1] + u[1] + v[1], x[2] + u[2] + v[2])))))
        cnf = 'cnf/p2_red_%s_%d_%d.cnf' % (uf.replace('.npy', ''), p, r)
        with open(cnf, 'w') as g:
            g.write('p cnf %d %d\n1 0\n' % (p ** 3, 2 * len(edges) + 1))
            for e in edges:
                e = sorted(e); g.write(' '.join(str(v + 1) for v in e) + ' 0\n'); g.write(' '.join(str(-v - 1) for v in e) + ' 0\n')
        t0 = time.time()
        try:
            res = subprocess.run([sys.executable, 'satrun.py', cnf], capture_output=True, text=True, timeout=tl).stdout.split()
            res = res[0] if res else 'ERR'
        except subprocess.TimeoutExpired:
            res = 'TIMEOUT'
        line = '%s mod p=%d (sqrt%d -> %d): %d distinct unit images, %d orthonormal pairs in F_p^3 (signed, unordered), %d squares on %d points: %s %.0fs [%s]' % (
            uf, p, m, r, len(set(map(tuple, U.tolist())) | set(map(tuple, ((-U) % p).tolist()))), len(pairs), len(edges), p ** 3, res, time.time() - t0, cnf)
        print(line, flush=True); open('p2_red.log', 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + line + '\n')
    if not roots:
        print('%s: p=%d has no degree-one prime (inert)' % (uf, p))

if __name__ == '__main__':
    tl = int(sys.argv[3]) if len(sys.argv) > 3 else 600
    for p in [int(x) for x in sys.argv[2].split(',')]:
        run(sys.argv[1], p, tl)
