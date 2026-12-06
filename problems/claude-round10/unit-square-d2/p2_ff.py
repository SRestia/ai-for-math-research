# -*- coding: utf-8 -*-
"""Finite-field criterion.  For a prime p: is F_p^3 2-colourable with no monochromatic "unit square"
{x, x+u, x+v, x+u+v},  u.u = v.v = 1, u.v = 0 (all in F_p)?   If yes, every point set whose coordinates lie in a ring
with a homomorphism to F_p is colourable (pull the colouring back).
 mode full p   : SAT on all p^3 points (all orthonormal pairs).
 mode lin p    : colourings c(x) = chi(lam.x), lam in F_p^3, chi arbitrary on F_p: for each lam up to symmetry, SAT on p points.
"""
import sys, time, itertools, numpy as np
from pysat.solvers import Solver

def units(p):
    return [(a, b, c) for a in range(p) for b in range(p) for c in range(p) if (a * a + b * b + c * c) % p == 1]

def orth_pairs(p):
    U = units(p); out = []
    for i, u in enumerate(U):
        for v in U[i + 1:]:
            if (u[0] * v[0] + u[1] * v[1] + u[2] * v[2]) % p == 0: out.append((u, v))
    return U, out

def nae(clauses_sets, n, fix=True, solver='cadical153'):
    cl = [[1]] if fix else []
    for e in clauses_sets:
        e = sorted(e); cl.append([v + 1 for v in e]); cl.append([-v - 1 for v in e])
    s = Solver(name=solver, bootstrap_with=cl); r = s.solve(); m = s.get_model() if r else None; s.delete()
    return r, m

if __name__ == '__main__':
    mode = sys.argv[1]; logf = open('p2_ff.log', 'a', encoding='utf-8')
    for p in [int(x) for x in sys.argv[2].split(',')]:
        t0 = time.time(); U, OP = orth_pairs(p)
        if mode == 'full':
            idx = lambda x: (x[0] % p) * p * p + (x[1] % p) * p + (x[2] % p)
            edges = set()
            # u, v and signs: (u,v),(u,-v),(-u,v),(-u,-v) are translates of each other's squares only partly; enumerate all x
            for u, v in OP:
                for x in itertools.product(range(p), repeat=3):
                    e = frozenset((idx(x), idx((x[0] + u[0], x[1] + u[1], x[2] + u[2])), idx((x[0] + v[0], x[1] + v[1], x[2] + v[2])),
                                   idx((x[0] + u[0] + v[0], x[1] + u[1] + v[1], x[2] + u[2] + v[2]))))
                    edges.add(e)
            sizes = sorted(set(len(e) for e in edges))
            r, m = nae(edges, p ** 3)
            line = 'F_%d^3 full: %d unit vectors, %d orthonormal pairs (unordered), %d distinct squares (vertex counts %s): %s  %.0fs' % (
                p, len(U), len(OP), len(edges), sizes, 'COLOURABLE' if r else 'NOT colourable', time.time() - t0)
            if r: np.save('p2_ff_col_%d.npy' % p, np.array([1 if x > 0 else 0 for x in m[:p ** 3]], dtype=np.int8))
        else:
            found = []
            seen = set()
            for lam in itertools.product(range(p), repeat=3):
                if lam == (0, 0, 0): continue
                key = tuple(sorted(min(x, p - x) for x in lam))          # coordinate permutations and sign changes are symmetries
                if key in seen: continue
                seen.add(key)
                ab = set(((lam[0] * u[0] + lam[1] * u[1] + lam[2] * u[2]) % p, (lam[0] * v[0] + lam[1] * v[1] + lam[2] * v[2]) % p) for u, v in OP)
                if (0, 0) in ab: continue
                edges = set(frozenset((x, (x + a) % p, (x + b) % p, (x + a + b) % p)) for a, b in ab for x in range(p))
                r, m = nae(edges, p)
                if r: found.append((key, (sum(x * x for x in lam)) % p, len(ab), [i for i in range(p) if m[i] > 0]))
            line = 'F_%d^3 linear type chi(lam.x): %d lam classes tested, %d work: %s  %.0fs' % (p, len(seen), len(found), found[:4], time.time() - t0)
        print(line, flush=True); logf.write(time.strftime('%H:%M:%S ') + line + '\n'); logf.flush()
