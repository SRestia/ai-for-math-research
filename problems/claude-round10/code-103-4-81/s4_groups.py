"""Step 4: prescribed-automorphism search. K is required to be a union of point orbits of a cyclic subgroup <g> of
PGL(4,5); unknowns = one 0/1 variable per point orbit; constraints = one per plane orbit.
Group elements: random elements of GL(4,5) and all their proper powers, plus a hand-made list; one representative is
kept per signature (projective order, cycle type on points, cycle type on planes).
usage: python s4_groups.py <n_random> <time_limit_per_group> <workers> [seed]
Output: logs/s4_groups.jsonl (one line per signature), solutions (if any) to found_<k>.json
"""
import sys, time, json, random
import numpy as np
from ortools.sat.python import cp_model
from pg import PG, Q, normalize

nrand = int(sys.argv[1]); tl = float(sys.argv[2]); workers = int(sys.argv[3])
seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
random.seed(seed)
g = PG(4)
N = g.n
plane_key = {frozenset(g.hyp_points[h]): h for h in range(N)}


def matmul(A, B):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(4)) % Q for j in range(4)) for i in range(4))


def det(A):
    M = [list(r) for r in A]; d = 1
    for c in range(4):
        piv = next((r for r in range(c, 4) if M[r][c]), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]; d = -d
        d = d * M[c][c] % Q
        inv = pow(M[c][c], Q - 2, Q)
        for r in range(c + 1, 4):
            f = M[r][c] * inv % Q
            M[r] = [(a - f * b) % Q for a, b in zip(M[r], M[c])]
    return d % Q


def point_perm(A):
    return tuple(g.index[normalize([sum(A[i][j] * p[j] for j in range(4)) for i in range(4)])] for p in g.points)


def plane_perm(pp):
    return tuple(plane_key[frozenset(pp[p] for p in g.hyp_points[h])] for h in range(N))


def cycles(perm):
    seen = [False] * N; out = []
    for i in range(N):
        if not seen[i]:
            c = []; j = i
            while not seen[j]:
                seen[j] = True; c.append(j); j = perm[j]
            out.append(c)
    return out


def perm_pow(perm, k):
    out = tuple(range(N))
    base = perm
    while k:
        if k & 1:
            out = tuple(base[i] for i in out)
        base = tuple(base[i] for i in base)
        k >>= 1
    return out


def blk(*blocks):
    n = sum(len(b) for b in blocks); M = [[0] * n for _ in range(n)]; o = 0
    for b in blocks:
        for i in range(len(b)):
            for j in range(len(b)):
                M[o + i][o + j] = b[i][j]
        o += len(b)
    return tuple(tuple(r) for r in M)


def comp(coeffs):  # companion matrix of x^n + c_{n-1}x^{n-1}+...+c_0, coeffs = [c_0..c_{n-1}]
    n = len(coeffs); M = [[0] * n for _ in range(n)]
    for i in range(1, n):
        M[i][i - 1] = 1
    for i in range(n):
        M[i][n - 1] = (-coeffs[i]) % Q
    return M


def jordan(n, lam=1):
    return [[lam if i == j else (1 if j == i + 1 else 0) for j in range(n)] for i in range(n)]


hand = []
for a in range(1, 5):
    for b in range(1, 5):
        for c in range(1, 5):
            hand.append(blk([[1]], [[a]], [[b]], [[c]]))
for lam in range(1, 5):
    hand += [blk(jordan(2), [[lam]], [[1]]), blk(jordan(2), jordan(2, lam)), blk(jordan(3), [[lam]]),
             blk(jordan(2), [[lam]], [[lam]]), blk(jordan(2, lam), [[1]], [[2]])]
hand.append(blk(jordan(4)))
for c0 in range(1, 5):
    for c1 in range(5):
        A2 = comp([c0, c1])
        hand += [blk(A2, [[1]], [[1]]), blk(A2, [[1]], [[2]]), blk(A2, [[1]], [[4]]), blk(A2, jordan(2)), blk(A2, A2)]
        for d0 in range(1, 5):
            for d1 in range(5):
                hand.append(blk(A2, comp([d0, d1])))
for c0 in range(1, 5):
    for c1 in range(5):
        for c2 in range(5):
            hand.append(blk(comp([c0, c1, c2]), [[1]]))
mats = [A for A in hand if det(A)]
while len(mats) < len(hand) + nrand:
    A = tuple(tuple(random.randrange(Q) for _ in range(4)) for _ in range(4))
    if det(A):
        mats.append(A)

sigs = {}
t0 = time.time()
for A in mats:
    pp = point_perm(A)
    cyc = cycles(pp)
    order = int(np.lcm.reduce([len(c) for c in cyc]))
    for d in range(1, order):
        if order % d:
            continue
        pd = perm_pow(pp, d)
        cp = cycles(pd)
        ql = plane_perm(pd)
        cq = cycles(ql)
        sig = (order // d, tuple(sorted(len(c) for c in cp)), tuple(sorted(len(c) for c in cq)))
        if sig not in sigs:
            sigs[sig] = (A, d, cp, cq)
print(f"{len(mats)} matrices -> {len(sigs)} signatures of nontrivial cyclic groups, {time.time()-t0:.1f}s", flush=True)


def subset_sum_ok(sizes, target=103):
    reach = 1
    for s in sizes:
        reach |= reach << s
    return bool(reach >> target & 1)


nfound = 0
results = []
for sig in sorted(sigs, key=lambda s: (len(s[1]), -s[0])):
    A, d, cp, cq = sigs[sig]
    order = sig[0]
    sizes = [len(c) for c in cp]
    rec = dict(order=order, generator=[list(r) for r in A], power=d, n_point_orbits=len(cp), n_plane_orbits=len(cq),
               point_orbit_sizes={str(s): sizes.count(s) for s in sorted(set(sizes))})
    if not subset_sum_ok(sizes):
        rec.update(status="INFEASIBLE_BY_ORBIT_SIZES", seconds=0)
    else:
        md = cp_model.CpModel()
        y = [md.NewBoolVar(f"y{i}") for i in range(len(cp))]
        md.Add(sum(len(c) * y[i] for i, c in enumerate(cp)) == 103)
        orb_of = [0] * N
        for i, c in enumerate(cp):
            for p in c:
                orb_of[p] = i
        for c in cq:
            h = c[0]
            coef = {}
            for p in g.hyp_points[h]:
                coef[orb_of[p]] = coef.get(orb_of[p], 0) + 1
            md.Add(sum(v * y[i] for i, v in coef.items()) <= 22)
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = tl
        s.parameters.num_workers = workers
        t = time.time()
        st = s.Solve(md)
        rec.update(status=s.StatusName(st), seconds=round(time.time() - t, 2), conflicts=s.NumConflicts())
        if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
            pts = sorted(p for i, c in enumerate(cp) if s.Value(y[i]) for p in c)
            nfound += 1
            json.dump(dict(columns=[list(g.points[p]) for p in pts], generator=rec["generator"], power=d, order=order),
                      open(f"found_{nfound}.json", "w"))
            rec["found_file"] = f"found_{nfound}.json"
            print("!!! FOUND", rec, flush=True)
    results.append(rec)
    with open("logs/s4_groups.jsonl", "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "generator"}), flush=True)
summary = {}
for r in results:
    summary[r["status"]] = summary.get(r["status"], 0) + 1
print("SUMMARY", json.dumps(summary), "found:", nfound, flush=True)
