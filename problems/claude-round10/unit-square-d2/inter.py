# -*- coding: utf-8 -*-
"""Intermediate lattices M2 < M' < M4 (M_D = span of all unit vectors of (1/D)Z[sqrt2]^3)."""
import sys, time, itertools
import numpy as np
from usq import *
from slab import *
from units import *
from torus import torus_instance
from pysat.solvers import Solver
fbig, fsmall = sys.argv[1], sys.argv[2]
Vd, I, J = orth_pairs(np.concatenate([np.load(fbig), -np.load(fbig)]))
V2, I2, J2 = orth_pairs(np.concatenate([np.load(fsmall), -np.load(fsmall)]))
rows = [v.reshape(-1).tolist() for v in Vd]
basis = hnf_basis(rows)
C = np.array([coords(basis, x) for x in rows], dtype=np.int64)
C2 = np.array([coords(basis, v.reshape(-1).tolist()) for v in V2], dtype=np.int64)
b2 = hnf_basis(C2.tolist())
idx = 1
for col, p in b2: idx *= abs(p[col])
print('rank M4 = %d, rank M2 = %d, index [M4:M2] = %d, pivots %s' % (C.shape[1], len(b2), idx, [p[col] for col, p in b2]))
def cls(v, bas):
    v = list(map(int, v))
    for col, p in bas:
        q = v[col] // p[col]
        v = [a - q * b for a, b in zip(v, p)]
    return tuple(v)
classes = [cls(c, b2) for c in C]
zero = tuple([0] * C.shape[1])
dist = sorted(set(classes))
print('distinct classes of unit directions in M4/M2:', len(dist), ' (directions in M2: %d)' % sum(1 for c in classes if c == zero))
def torus_alive(Cs, PA, PB, Ns=(2, 3, 4)):
    out = ''
    for N in Ns:
        tot, E = torus_instance(Cs, PA, PB, N)
        cl = set(tuple(sorted(set(r))) for r in np.sort(E, axis=1).tolist())
        if any(len(c) == 1 for c in cl): res = False
        else:
            s = Solver(name='cadical153')
            for c in cl:
                s.add_clause([v + 1 for v in c]); s.add_clause([-v - 1 for v in c])
            res = s.solve(); s.delete()
        out += ' N=%d:%s' % (N, 'SAT' if res else 'UNSAT')
        if res: return False, out
    return True, out
results = []
gens = [c for c in dist if c != zero]
tested = set()
cands = [(g,) for g in gens] + list(itertools.combinations(gens, 2))
for gs in cands:
    bas = hnf_basis(C2.tolist() + [list(g) for g in gs])
    ind = 1
    for col, p in bas: ind *= abs(p[col])
    key = tuple(tuple(p) for col, p in bas)
    if key in tested: continue
    tested.add(key)
    inside = np.array([cls(c, bas) == zero for c in C])
    m = inside[I] & inside[J]
    results.append((idx // ind, int(m.sum()), int(inside.sum()), gs, bas))
results.sort(key=lambda r: (-r[1] / r[0]))
print('intermediate lattices tested:', len(results))
k = 0
for (rel, npairs, nun, gs, bas) in results[:40]:
    inside = np.array([cls(c, bas) == zero for c in C])
    m = inside[I] & inside[J]
    usedp = np.unique(np.concatenate([I[m], J[m]]))
    sub_rows = [Vd[u].reshape(-1).tolist() for u in usedp]
    sb = hnf_basis(sub_rows)
    Cs = np.array([coords(sb, x) for x in sub_rows], dtype=np.int64)
    remap = -np.ones(len(Vd), int); remap[usedp] = np.arange(len(usedp))
    alive, out = torus_alive(Cs, remap[I[m]], remap[J[m]])
    line = '  [M\':M2]=%d units=%d pairs=%d pairs/index=%.1f torus%s => %s' % (rel, nun, npairs, npairs / rel, out, 'ALIVE' if alive else 'dead')
    print(line, flush=True); open('inter.log', 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + line + '\n')
    if alive:
        np.save('inter_%d_idx%d_p%d.npy' % (k, rel, npairs), Vd[usedp]); k += 1
        if k >= 6: break
