# -*- coding: utf-8 -*-
"""B: forced-relation probing in a lattice-ball window.
For displacement d (a module element, both 0 and d (and 2d) inside the window) test with CDCL + assumptions whether
  EQ   : c(0) = c(d) is forced      (assume c(0)=T, c(d)=F ; UNSAT => forced)
  NEQ  : c(0) != c(d) is forced     (assume c(0)=T, c(d)=T ; UNSAT => forced)
  AP3  : 0, d, 2d not all equal     (assume all three T)
  PAR  : {0, d, e, d+e} not all equal for pairs of UNIT vectors d, e that are not orthogonal (assume all four T)
c(0)=T is without loss of generality (colour swap).  Each call has a conflict budget; result U = forced, S = model found, ? = budget out.
Usage: python p2_probe.py <units file> <field> <den> <R window> <R probe> <budget>"""
import sys, time, os, numpy as np
from usq import *
from slab import hnf_basis
from units import FIELDS
from lattice import ambient_ball, in_module, squares_by_type, load_units, qval
from pysat.solvers import Solver

def Qpts(P):
    return sum(qval(P[:, k, :]) for k in range(3))

if __name__ == '__main__':
    f, fld, D, R, Rp, budget = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), int(sys.argv[6])
    name = sys.argv[7] if len(sys.argv) > 7 else 'glucose4'
    Vd, I, J = load_units(f)
    used = np.unique(np.concatenate([I, J]))
    basis = hnf_basis([Vd[u].reshape(-1).tolist() for u in used])
    A = ambient_ball(FIELDS[fld], D, R); P = A[in_module(basis, A)]
    sq = squares_by_type(P, Vd, I, J)
    key = {P[i].tobytes(): i for i in range(len(P))}
    o = key[np.zeros((3, NB), np.int64).tobytes()]
    q = Qpts(P)
    log = open('p2_probe.log', 'a', encoding='utf-8')
    def say(s):
        print(s, flush=True); log.write(time.strftime('%H:%M:%S ') + s + '\n'); log.flush()
    say('--- probe %s window Q<=%.3f: %d points, %d squares; probes with Q(d)<=%.3f; solver %s, budget %d conflicts' % (f, R, len(P), len(sq), Rp, name, budget))
    cl = []
    for a, b, c, d in sq.tolist():
        cl.append([a + 1, b + 1, c + 1, d + 1]); cl.append([-a - 1, -b - 1, -c - 1, -d - 1])
    S = Solver(name=name, bootstrap_with=cl)
    def test(assump):
        S.conf_budget(budget)
        r = S.solve_limited(assumptions=[int(x) for x in assump])
        return {True: 'S', False: 'U', None: '?'}[r]
    t0 = time.time()
    say('base instance with c(0)=T: %s (%.1fs)' % (test([o + 1]), time.time() - t0))
    # displacements: one representative of {d, -d}
    cand = [i for i in np.argsort(q) if 0 < q[i] <= Rp + 1e-9]
    seen = set(); ds = []
    for i in cand:
        if P[i].tobytes() in seen: continue
        seen.add((-P[i]).tobytes()); ds.append(i)
    res = {'EQ': {}, 'NEQ': {}, 'AP3': {}}
    forced = []
    for i in ds:
        r1 = test([o + 1, -(i + 1)]); r2 = test([o + 1, i + 1])
        res['EQ'][r1] = res['EQ'].get(r1, 0) + 1; res['NEQ'][r2] = res['NEQ'].get(r2, 0) + 1
        if r1 == 'U': forced.append(('EQ', i))
        if r2 == 'U': forced.append(('NEQ', i))
        j = key.get((2 * P[i]).tobytes())
        if j is not None:
            r3 = test([o + 1, i + 1, j + 1]); res['AP3'][r3] = res['AP3'].get(r3, 0) + 1
            if r3 == 'U': forced.append(('AP3', i))
    say('pair/AP probes: %d displacements (mod sign), Q(d) levels %s; results EQ %s NEQ %s AP3 %s; %.0fs' % (
        len(ds), np.unique(np.round(q[ds], 4)).tolist(), res['EQ'], res['NEQ'], res['AP3'], time.time() - t0))
    # parallelograms on non-orthogonal unit pairs
    U = np.concatenate([Vd, -Vd]); ui = [key.get(u.tobytes()) for u in U]
    cnt = {}; npar = 0
    Uf = tofloat(U)
    for a in range(len(U)):
        for b in range(a + 1, len(U)):
            if ui[a] is None or ui[b] is None: continue
            g = float(Uf[a] @ Uf[b])
            if abs(g) < 1e-9 or abs(abs(g) - 1) < 1e-9: continue
            k = key.get((U[a] + U[b]).tobytes())
            if k is None: continue
            r = test([o + 1, ui[a] + 1, ui[b] + 1, k + 1]); npar += 1
            cnt[r] = cnt.get(r, 0) + 1
            if r == 'U': forced.append(('PAR', ui[a], ui[b], round(g, 6)))
    say('parallelogram probes on non-orthogonal unit pairs: %d tested; results %s; %.0fs' % (npar, cnt, time.time() - t0))
    say('forced relations found: %d' % len(forced))
    for fr in forced[:40]:
        say('  %s d=%s' % (fr[0], [tofloat(P[x]).round(4).tolist() for x in fr[1:3] if isinstance(x, (int, np.integer))] + list(fr[3:])))
    np.save('p2_probe_forced_%s_%.3f.npy' % (f.replace('.npy', ''), R), np.array([(fr[0], *[int(x) for x in fr[1:3] if isinstance(x, (int, np.integer))]) for fr in forced], dtype=object), allow_pickle=True)
