"""Role B: SAT spot-check of completeness of the enumerated list (full SAT enumeration proved
too slow: ~5 s per depth-4 cube x ~87k cubes).

Transversal CNF (x_cell; exactly one per row/col/L-symbol/M-symbol, PySAT pairwise CardEnc),
plus a blocking clause for every transversal in B_transversals.txt. For a random sample of
MRV depth-4 cubes the solver must answer UNSAT (no transversal missing from the list).
Positive control: for random listed transversals, drop their blocking clause (via selector
literal) and solve under the cube made of its first 4 MRV-free cells -> must find it again.
usage: python B_sat_spotcheck.py <ncubes> <npos> <seed>
"""
import random
import sys
import time

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

N = 22
BASE = "G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
OUT = BASE + "verify2/"
rd = lambda p: [list(map(int, l.split())) for l in open(p) if l.strip()]
L = rd(BASE + "FOUND_L.txt"); M = rd(BASE + "FOUND_M.txt")
A = [(i, j, L[i][j], M[i][j]) for i in range(N) for j in range(N)]
LINES = [[k for k in range(N * N) if A[k][d] == v] for d in range(4) for v in range(N)]
TR = [tuple(map(int, l.split(","))) for l in open(OUT + "B_transversals.txt") if l.strip()]
ncubes, npos, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
random.seed(seed)


def cubes(depth):
    out = []

    def rec(used, ch):
        if len(ch) == depth:
            out.append(list(ch)); return
        best, bc = None, 99
        for ln in range(4 * N):
            d, v = divmod(ln, N)
            if v in used[d]:
                continue
            av = [k for k in LINES[ln] if all(A[k][e] not in used[e] for e in range(4))]
            if len(av) < bc:
                bc, best = len(av), av
            if bc == 0:
                return
        for k in best:
            for e in range(4): used[e].add(A[k][e])
            ch.append(k); rec(used, ch); ch.pop()
            for e in range(4): used[e].discard(A[k][e])

    rec([set(), set(), set(), set()], [])
    return out


C = cubes(4)
print("depth-4 MRV cubes:", len(C), flush=True)
pool = IDPool()
x = [pool.id(("x", k)) for k in range(N * N)]
sel = [pool.id(("s", t)) for t in range(len(TR))]
cl = []
for ln in LINES:
    cl += CardEnc.equals(lits=[x[k] for k in ln], bound=1, vpool=pool, encoding=EncType.pairwise).clauses
for t, tr in enumerate(TR):
    cl.append([-x[i * N + tr[i]] for i in range(N)] + [sel[t]])  # active when sel[t] false
allsel_off = [-s for s in sel]
bad = 0
with Solver(name="cadical195", bootstrap_with=cl) as s:
    T0 = time.time()
    # cubes that contain a known transversal must be included sometimes: sample half from those
    tset = [set(i * N + tr[i] for i in range(N)) for tr in TR]
    Cset = {frozenset(c): c for c in C}
    tcube = []
    for ts in tset:  # follow the MRV tree along the transversal (unique cube containing it)
        used = [set(), set(), set(), set()]; ch = []
        for _ in range(4):
            best, bc = None, 99
            for ln in range(4 * N):
                d, v = divmod(ln, N)
                if v in used[d]:
                    continue
                av = [k for k in LINES[ln] if all(A[k][e] not in used[e] for e in range(4))]
                if len(av) < bc:
                    bc, best = len(av), av
            k = [k for k in best if k in ts][0]
            ch.append(k)
            for e in range(4): used[e].add(A[k][e])
        assert frozenset(ch) in Cset
        tcube.append(Cset[frozenset(ch)])
    hit = list({tuple(c): c for c in tcube}.values())
    print("cubes containing a listed transversal:", len(hit), flush=True)
    samp = random.sample(C, ncubes // 2) + random.sample(hit, ncubes - ncubes // 2)
    for c in samp:
        t = time.time()
        r = s.solve(assumptions=[x[k] for k in c] + allsel_off)
        if r:
            bad += 1
            m = set(l for l in s.get_model() if l > 0)
            print("MISSING transversal found:", [next(j for j in range(N) if x[i * N + j] in m) for i in range(N)])
        print(f"neg cube {c}: {'SAT' if r else 'UNSAT'} {time.time()-t:.1f}s", flush=True)
    for t in random.sample(range(len(TR)), npos):
        cube = tcube[t]
        assum = [x[k] for k in cube] + [-sx if u != t else sx for u, sx in enumerate(sel)]
        tt = time.time()
        r = s.solve(assumptions=assum)
        ok = False
        if r:
            m = set(l for l in s.get_model() if l > 0)
            ok = tuple(next(j for j in range(N) if x[i * N + j] in m) for i in range(N)) == TR[t]
        print(f"pos control #{t}: found={ok} {time.time()-tt:.1f}s", flush=True)
        bad += (not ok)
print(f"spot-check done: problems={bad}, total {time.time()-T0:.1f}s")
