# -*- coding: utf-8 -*-
"""Periodic colourings: 2-colour M/NM (M = module spanned by the unit directions) so that every square
{x, x+a, x+b, x+a+b} (a,b orthogonal units) is non-monochromatic.  SAT => the whole module (all windows) is colourable."""
import sys, time, subprocess, itertools
import numpy as np
from usq import *
from slab import *
from units import *
from sls import walksat

def torus_instance(C, PA, PB, N):
    n = C.shape[1]
    tot = N ** n
    idx = np.arange(tot, dtype=np.int64)
    X = np.empty((tot, n), dtype=np.int64); x = idx.copy()
    for j in range(n):
        X[:, j] = x % N; x //= N
    w = N ** np.arange(n, dtype=np.int64)
    edges = []
    for a, b in zip(PA, PB):
        A = C[a]; B = C[b]
        e = np.stack([idx, ((X + A) % N) @ w, ((X + A + B) % N) @ w, ((X + B) % N) @ w], axis=1)
        edges.append(e)
    return tot, np.concatenate(edges)

if __name__ == '__main__':
    f = sys.argv[1]; Ns = [int(x) for x in sys.argv[2].split(',')]; tl = int(sys.argv[3])
    Vd = np.load(f)
    Vd, I, J = orth_pairs(np.concatenate([Vd, -Vd]))
    found, (C, PA, PB, used) = analyse_units(f, Vd, I, J, Ns=(2,), restarts=1, log=None)
    for N in Ns:
        tot, E = torus_instance(C, PA, PB, N)
        Es = np.sort(E, axis=1)
        distinct = (np.diff(Es, axis=1) != 0).sum(1) + 1
        line = '%s torus M/%dM: vars=%d squares=%d (degenerate: %d, fully collapsed: %d)' % (f, N, tot, len(E), int((distinct < 4).sum()), int((distinct == 1).sum()))
        res = None
        if (distinct == 1).any():
            res = 'UNSAT(collapsed square)'
        else:
            if (distinct == 4).all():
                t1 = time.time(); best, col = walksat(tot, E, maxflips=3_000_000, tries=1)
                line += ' | walksat %s (best %d) %.0fs' % ('SAT' if best == 0 else 'none', best, time.time() - t1)
                if best == 0:
                    res = 'SAT'; np.save('torus_%s_%d.col.npy' % (f.replace('.npy', ''), N), col)
            if res is None:
                cnf = 'cnf/torus_%s_%d.cnf' % (f.replace('.npy', ''), N)
                with open(cnf, 'w') as g:
                    cls = set()
                    for row in Es.tolist():
                        cls.add(tuple(sorted(set(row))))
                    g.write('p cnf %d %d\n1 0\n' % (tot, 2 * len(cls) + 1))
                    for c in cls:
                        g.write(' '.join(str(v + 1) for v in c) + ' 0\n'); g.write(' '.join(str(-v - 1) for v in c) + ' 0\n')
                t2 = time.time()
                try:
                    out = subprocess.run([sys.executable, 'satrun.py', cnf], capture_output=True, text=True, timeout=tl).stdout.split()
                    res = out[0] if out else 'ERR'
                except subprocess.TimeoutExpired:
                    res = 'TIMEOUT'
                line += ' | cadical153 %s %.0fs' % (res, time.time() - t2)
        line += ' => ' + str(res)
        print(line, flush=True); open('torus.log', 'a', encoding='utf-8').write(time.strftime('%H:%M:%S ') + line + '\n')
