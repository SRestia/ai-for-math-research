# -*- coding: utf-8 -*-
"""B (sampling version): refute forcedness by exhibiting colourings.  Draw K independent colourings of a window with
WalkSAT; normalise c(0)=1.  A relation can only be forced if it holds in every sample:
  EQ/NEQ for displacement d : c(0) xor c(d) constant over the samples
  AP3 : (c(0), c(d), c(2d)) never all equal
  PAR : for non-orthogonal unit pairs (d, e): {0, d, e, d+e} never monochromatic
Relations that survive all samples are then handed to CDCL (glucose4 with assumptions, time-limited).
Usage: python p2_probe2.py <units> <field> <den> <R> <K> <flips>"""
import sys, time, threading, numpy as np
from usq import *
from slab import hnf_basis
from units import FIELDS
from lattice import ambient_ball, in_module, squares_by_type, load_units
from sls import walksat
from pysat.solvers import Solver

f, fld, D, R, K, flips = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(float(sys.argv[6]))
Vd, I, J = load_units(f)
basis = hnf_basis([Vd[u].reshape(-1).tolist() for u in np.unique(np.concatenate([I, J]))])
A = ambient_ball(FIELDS[fld], D, R); P = A[in_module(basis, A)]
sq = squares_by_type(P, Vd, I, J)
key = {P[i].tobytes(): i for i in range(len(P))}
o = key[np.zeros((3, NB), np.int64).tobytes()]
log = open('p2_probe.log', 'a', encoding='utf-8')
def say(s):
    print(s, flush=True); log.write(time.strftime('%H:%M:%S ') + s + '\n'); log.flush()
say('--- sampling probe %s window Q<=%.3f: %d points, %d squares (ratio %.2f)' % (f, R, len(P), len(sq), len(sq) / len(P)))
cols = []; t0 = time.time(); fails = 0
for s in range(K * 3):
    best, col = walksat(len(P), sq, maxflips=flips, noise=0.3, seed=1000 + 17 * s, tries=1)
    if best == 0:
        col = np.asarray(col); cols.append(col ^ (1 - col[o]))
    else: fails += 1
    if len(cols) >= K or time.time() - t0 > 600: break
say('WalkSAT: %d colourings found, %d failed runs, %.0fs' % (len(cols), fails, time.time() - t0))
if len(cols) < 2: sys.exit()
Cm = np.array(cols)                                            # (K, N), c(0) = 1
const = np.nonzero((Cm == Cm[0]).all(0))[0]; const = const[const != o]
say('pairs (0,d): %d displacements d in the window; relation c(0)=c(d) or c(0)!=c(d) constant over all %d samples for %d of them' % (len(P) - 1, len(cols), len(const)))
# AP3
idx2 = np.array([key.get((2 * P[i]).tobytes(), -1) for i in range(len(P))])
m = idx2 >= 0; m[o] = False
ap = np.nonzero(m)[0]; never = [i for i in ap if not ((Cm[:, i] == 1) & (Cm[:, idx2[i]] == 1)).any()]
say('AP3 (0,d,2d): %d displacements with 2d in window; never monochromatic in the samples: %d' % (len(ap), len(never)))
# parallelograms on unit pairs, non-orthogonal
U = np.concatenate([Vd, -Vd]); ui = np.array([key.get(u.tobytes(), -1) for u in U]); Uf = tofloat(U)
tested = 0; nev = []
for a in range(len(U)):
    for b in range(a + 1, len(U)):
        g = float(Uf[a] @ Uf[b])
        if ui[a] < 0 or ui[b] < 0 or abs(g) < 1e-9 or abs(abs(g) - 1) < 1e-9: continue
        k = key.get((U[a] + U[b]).tobytes())
        if k is None: continue
        tested += 1
        if not ((Cm[:, ui[a]] == 1) & (Cm[:, ui[b]] == 1) & (Cm[:, k] == 1)).any(): nev.append((ui[a], ui[b], k, round(g, 5)))
say('PAR (non-orthogonal unit pairs d,e with d+e in window): %d tested; never monochromatic in the samples: %d' % (tested, len(nev)))
# CDCL on the survivors (time-limited)
cand = [('pair', [int(o) + 1, (int(i) + 1) * (-1 if Cm[0, i] == 1 else 1)], tofloat(P[i]).round(4).tolist()) for i in const[:60]]
cand += [('AP3', [int(o) + 1, int(i) + 1, int(idx2[i]) + 1], tofloat(P[i]).round(4).tolist()) for i in never[:60]]
cand += [('PAR', [int(o) + 1, int(a) + 1, int(b) + 1, int(k) + 1], g) for a, b, k, g in nev[:60]]
if cand and not (len(sys.argv) > 7 and sys.argv[7] == "nocdcl"):
    cl = []
    for a, b, c, d in sq.tolist():
        cl.append([a + 1, b + 1, c + 1, d + 1]); cl.append([-a - 1, -b - 1, -c - 1, -d - 1])
    S = Solver(name='glucose4', bootstrap_with=cl); res = {}
    for kind, assump, info in cand:
        tm = threading.Timer(20, lambda: S.interrupt()); tm.start()
        r = S.solve_limited(assumptions=assump, expect_interrupt=True); tm.cancel(); S.clear_interrupt()
        r = {True: 'model exists (not forced)', False: 'FORCED (UNSAT)', None: 'undecided in 20s'}[r]
        res[(kind, r)] = res.get((kind, r), 0) + 1
        if r.startswith('FORCED'): say('  FORCED %s %s' % (kind, info))
    say('CDCL on surviving candidates: %s' % res)
