"""Role B independent verifier (written from scratch).

Step 0: read L, M; check both are Latin squares of order 22 and orthogonal.
Step 1: enumerate all common transversals of (L, M) with SAT
        (x[i][j]; exactly one per row / column / L-symbol / M-symbol via
        PySAT CardEnc; blocking clause per solution until UNSAT).
        Output: count + sha256 of list (each transversal = column of row 0..21,
        comma separated, lines sorted lexicographically as strings? -> see below,
        trailing newline).
Step 2: exact-cover SAT over the transversals (each cell covered by >= 1
        chosen transversal; intersecting pairs not both chosen), solved with
        CaDiCaL.
"""
import hashlib
import sys
import time
from itertools import combinations

from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver

N = 22
BASE = "G:/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair/"
OUT = BASE + "verify2/"


def read_sq(path):
    rows = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line:
                rows.append([int(t) for t in line.split()])
    return rows


def check_latin(S, name):
    assert len(S) == N, name
    for r in S:
        assert len(r) == N and sorted(r) == list(range(N)), name
    for j in range(N):
        assert sorted(S[i][j] for i in range(N)) == list(range(N)), name


def main():
    L = read_sq(BASE + "FOUND_L.txt")
    M = read_sq(BASE + "FOUND_M.txt")
    check_latin(L, "L")
    check_latin(M, "M")
    pairs = {(L[i][j], M[i][j]) for i in range(N) for j in range(N)}
    assert len(pairs) == N * N, "not orthogonal"
    print("latin+orthogonal OK", flush=True)

    # ---- Step 1: enumerate common transversals ----
    pool = IDPool()
    x = [[pool.id(("x", i, j)) for j in range(N)] for i in range(N)]
    groups = []
    for i in range(N):
        groups.append([x[i][j] for j in range(N)])  # row
    for j in range(N):
        groups.append([x[i][j] for i in range(N)])  # column
    for s in range(N):
        groups.append([x[i][j] for i in range(N) for j in range(N) if L[i][j] == s])
    for s in range(N):
        groups.append([x[i][j] for i in range(N) for j in range(N) if M[i][j] == s])
    for g in groups:
        assert len(g) == N
    clauses = []
    for g in groups:
        enc = CardEnc.equals(lits=g, bound=1, vpool=pool, encoding=EncType.seqcounter)
        clauses.extend(enc.clauses)

    t0 = time.time()
    trans = []
    with Solver(name="cadical195", bootstrap_with=clauses) as s:
        while s.solve():
            model = s.get_model()
            val = set(l for l in model if l > 0)
            cols = []
            for i in range(N):
                cs = [j for j in range(N) if x[i][j] in val]
                assert len(cs) == 1
                cols.append(cs[0])
            # independent re-check of the solution
            assert sorted(cols) == list(range(N))
            assert sorted(L[i][cols[i]] for i in range(N)) == list(range(N))
            assert sorted(M[i][cols[i]] for i in range(N)) == list(range(N))
            trans.append(tuple(cols))
            s.add_clause([-x[i][cols[i]] for i in range(N)])
            if len(trans) % 500 == 0:
                print(f"  found {len(trans)} ({time.time()-t0:.1f}s)", flush=True)
    assert len(set(trans)) == len(trans)
    print(f"common transversals: {len(trans)} (enum {time.time()-t0:.1f}s)", flush=True)

    # canonical list: lexicographic order on the integer tuples and on strings
    lines_int = [",".join(map(str, t)) for t in sorted(trans)]
    lines_str = sorted(",".join(map(str, t)) for t in trans)
    for tag, lines in (("intlex", lines_int), ("strlex", lines_str)):
        data = ("\n".join(lines) + "\n").encode()
        h = hashlib.sha256(data).hexdigest()
        with open(OUT + f"B_transversals_{tag}.txt", "wb") as f:
            f.write(data)
        print(f"sha256[{tag}] = {h}", flush=True)
    print("intlex==strlex order:", lines_int == lines_str, flush=True)

    # cell coverage stats
    cover = {}
    for k, t in enumerate(trans):
        for i in range(N):
            cover.setdefault((i, t[i]), []).append(k)
    uncovered = [(i, j) for i in range(N) for j in range(N) if (i, j) not in cover]
    print(f"cells uncovered by any transversal: {len(uncovered)}", flush=True)
    if cover:
        cnts = [len(v) for v in cover.values()]
        print(f"per-cell transversal count min/max: {min(cnts)}/{max(cnts)}", flush=True)

    # ---- Step 2: exact cover SAT ----
    T = len(trans)
    y = [k + 1 for k in range(T)]
    cnf = []
    trivially_unsat = False
    for i in range(N):
        for j in range(N):
            lst = cover.get((i, j), [])
            if not lst:
                trivially_unsat = True
                cnf.append([])  # empty clause
            else:
                cnf.append([y[k] for k in lst])
    conflict = set()
    for lst in cover.values():
        for a, b in combinations(lst, 2):
            conflict.add((a, b))
    for a, b in conflict:
        cnf.append([-y[a], -y[b]])
    print(f"exact-cover CNF: {T} vars, {len(cnf)} clauses "
          f"({len(conflict)} intersecting pairs); trivially_unsat={trivially_unsat}", flush=True)
    with open(OUT + "B_cover.cnf", "w") as f:
        f.write(f"p cnf {T} {len(cnf)}\n")
        for c in cnf:
            f.write(" ".join(map(str, c)) + " 0\n")

    t1 = time.time()
    if trivially_unsat:
        res = False
    else:
        with Solver(name="cadical195", bootstrap_with=cnf) as s:
            res = s.solve()
            if res:
                model = s.get_model()
                chosen = [k for k in range(T) if model[k] > 0]
                print("SAT: chosen", len(chosen), flush=True)
                # verify the cover
                cells = set()
                for k in chosen:
                    for i in range(N):
                        c = (i, trans[k][i])
                        assert c not in cells
                        cells.add(c)
                assert len(cells) == N * N
                with open(OUT + "B_cover_solution.txt", "w") as f:
                    for k in chosen:
                        f.write(",".join(map(str, trans[k])) + "\n")
    print(f"exact cover exists: {res} (solve {time.time()-t1:.1f}s)", flush=True)


if __name__ == "__main__":
    main()
