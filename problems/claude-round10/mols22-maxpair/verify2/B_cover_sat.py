"""Role B, step 2: exact-cover SAT over the enumerated common transversals (CaDiCaL).

Input: B_bit_part0of2.txt + B_bit_part1of2.txt (my own enumeration, B_bit_enum.py).
Re-checks every line is a common transversal of (L, M), dedups, writes the canonical list
B_transversals.txt (one per line, 22 comma-separated columns for rows 0..21, lines sorted
lexicographically, trailing newline) and prints its sha256.
Then: vars y_t; each of the 484 cells covered by >= 1 chosen transversal; for each pair of
transversals sharing a cell, (-y_a v -y_b). Solve with cadical195.
"""
import hashlib
import time
from itertools import combinations

from pysat.solvers import Solver

N = 22
BASE = "G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
OUT = BASE + "verify2/"


def rd(p):
    return [list(map(int, l.split())) for l in open(p) if l.strip()]


L = rd(BASE + "FOUND_L.txt")
M = rd(BASE + "FOUND_M.txt")

trans = set()
raw = 0
for part in ("B_bit_part0of2.txt", "B_bit_part1of2.txt"):
    for line in open(OUT + part):
        line = line.strip()
        if not line:
            continue
        raw += 1
        t = tuple(int(v) for v in line.split(","))
        assert len(t) == N
        assert sorted(t) == list(range(N))
        assert sorted(L[i][t[i]] for i in range(N)) == list(range(N))
        assert sorted(M[i][t[i]] for i in range(N)) == list(range(N))
        trans.add(t)
print(f"raw lines {raw}, distinct common transversals {len(trans)}")

lines_int = [",".join(map(str, t)) for t in sorted(trans)]
lines_str = sorted(lines_int)
for tag, lines in (("intlex", lines_int), ("strlex", lines_str)):
    data = ("\n".join(lines) + "\n").encode()
    fn = "B_transversals.txt" if tag == "strlex" else "B_transversals_intlex.txt"
    open(OUT + fn, "wb").write(data)
    print(f"sha256 [{tag}] {hashlib.sha256(data).hexdigest()}  -> {fn}")
print("intlex order == strlex order:", lines_int == lines_str)

trans = sorted(trans)
T = len(trans)
cover = {(i, j): [] for i in range(N) for j in range(N)}
for k, t in enumerate(trans):
    for i in range(N):
        cover[(i, t[i])].append(k)
cnts = [len(v) for v in cover.values()]
print(f"per-cell #transversals: min {min(cnts)} max {max(cnts)}; cells with 0: {cnts.count(0)}")

cnf = [[k + 1 for k in cover[c]] for c in sorted(cover)]
pairs = set()
for v in cover.values():
    pairs.update(combinations(v, 2))
cnf += [[-(a + 1), -(b + 1)] for a, b in pairs]
print(f"CNF: {T} vars, {len(cnf)} clauses ({len(pairs)} intersecting pairs)")
with open(OUT + "B_cover.cnf", "w") as f:
    f.write(f"p cnf {T} {len(cnf)}\n")
    for c in cnf:
        f.write(" ".join(map(str, c)) + " 0\n")

t0 = time.time()
if 0 in cnts:
    res = False
    print("some cell lies on no common transversal -> trivially UNSAT (empty cover clause)")
else:
    with Solver(name="cadical195", bootstrap_with=cnf) as s:
        res = s.solve()
        if res:
            m = s.get_model()
            ch = [k for k in range(T) if m[k] > 0]
            cells = set()
            for k in ch:
                for i in range(N):
                    assert (i, trans[k][i]) not in cells
                    cells.add((i, trans[k][i]))
            assert len(cells) == N * N
            open(OUT + "B_cover_solution.txt", "w").write(
                "".join(",".join(map(str, trans[k])) + "\n" for k in ch))
        print("solver stats:", s.accum_stats())
print(f"exact cover exists: {res}  (CaDiCaL {time.time()-t0:.1f}s)")
