"""Independent check of the section classification (does not import pg.py or s3_classify.py).
For m in (8, 13, 18), cap = floor((m+7)/5):
  (1) numba DFS (no group): number of m-subsets of PG(2,5) with at most cap points on every line;
  (2) own construction of PGL(3,5) (372000 matrices): stabilizer order of every class representative, recomputed;
      check that representatives are valid, that sum over classes of 372000/|stab| equals the DFS count,
      and that the representatives are pairwise inequivalent (cheap invariant + exact orbit test where invariants tie).
usage: python p2_count_check.py
"""
import itertools, json, time
import numpy as np
from numba import njit

Q = 5
pts = [v for v in itertools.product(range(Q), repeat=3) if any(v) and next(x for x in v if x) == 1]
assert len(pts) == 31
pidx = {p: i for i, p in enumerate(pts)}
line_pts = np.array([[i for i, p in enumerate(pts) if sum(a * b for a, b in zip(l, p)) % Q == 0] for l in pts], dtype=np.int64)
assert line_pts.shape == (31, 6)
pt_lines = np.array([[j for j in range(31) if i in line_pts[j]] for i in range(31)], dtype=np.int64)
assert pt_lines.shape == (31, 6)


@njit(cache=True)
def count(m, cap, pt_lines):
    cnt = np.zeros(31, dtype=np.int64)
    total = 0
    # iterative DFS over points 0..30: state = decision per level
    choice = np.full(32, -1, dtype=np.int64)  # -1 not visited, 1 tried include, 0 tried exclude
    size = 0
    lvl = 0
    while lvl >= 0:
        if size == m:
            total += 1
            # backtrack
            lvl -= 1
            while lvl >= 0 and choice[lvl] == 0:
                choice[lvl] = -1
                lvl -= 1
            if lvl < 0:
                break
            # undo include at lvl, switch to exclude
            for k in range(6):
                cnt[pt_lines[lvl, k]] -= 1
            size -= 1
            choice[lvl] = 0
            lvl += 1
            continue
        if lvl == 31 or size + (31 - lvl) < m:
            lvl -= 1
            while lvl >= 0 and choice[lvl] == 0:
                choice[lvl] = -1
                lvl -= 1
            if lvl < 0:
                break
            for k in range(6):
                cnt[pt_lines[lvl, k]] -= 1
            size -= 1
            choice[lvl] = 0
            lvl += 1
            continue
        # try include point lvl
        ok = True
        for k in range(6):
            if cnt[pt_lines[lvl, k]] >= cap:
                ok = False
                break
        if ok:
            for k in range(6):
                cnt[pt_lines[lvl, k]] += 1
            size += 1
            choice[lvl] = 1
        else:
            choice[lvl] = 0
        lvl += 1
    return total


# ---- PGL(3,5), built independently
t0 = time.time()
digits = np.array(list(itertools.product(range(Q), repeat=9)), dtype=np.int64).reshape(-1, 3, 3)
d = (digits[:, 0, 0] * (digits[:, 1, 1] * digits[:, 2, 2] - digits[:, 1, 2] * digits[:, 2, 1])
     - digits[:, 0, 1] * (digits[:, 1, 0] * digits[:, 2, 2] - digits[:, 1, 2] * digits[:, 2, 0])
     + digits[:, 0, 2] * (digits[:, 1, 0] * digits[:, 2, 1] - digits[:, 1, 1] * digits[:, 2, 0])) % Q
GL = digits[d != 0]
assert len(GL) == 1488000
lookup = np.full(125, -1, dtype=np.int64)
for i, p in enumerate(pts):
    for s in range(1, Q):
        v = [(s * c) % Q for c in p]
        lookup[v[0] * 25 + v[1] * 5 + v[2]] = i
P = np.array(pts, dtype=np.int64)
img = np.einsum("gij,pj->gpi", GL, P) % Q
perm = lookup[img[:, :, 0] * 25 + img[:, :, 1] * 5 + img[:, :, 2]].astype(np.int8)
perm = np.unique(perm, axis=0)  # scalar multiples give the same permutation
assert len(perm) == 372000, len(perm)
print(f"PGL(3,5) built independently: {len(perm)} permutations, {time.time()-t0:.1f}s", flush=True)

res = {}
for m in (8, 13, 18):
    cap = (m + 7) // 5
    t = time.time()
    n_dfs = int(count(m, cap, pt_lines))
    t_dfs = time.time() - t
    data = json.load(open(f"classes_m{m}.json"))
    cl = data["classes"]
    tot = 0; bad = []; inv = {}
    sets = []
    for ci, c in enumerate(cl):
        S = sorted(pidx[tuple(p)] for p in c["points"])
        assert len(set(S)) == m
        on = np.zeros(31, dtype=bool); on[S] = True
        lc = on[line_pts].sum(axis=1)
        assert lc.max() <= cap
        hist = {str(k): int((lc == k).sum()) for k in sorted(set(lc.tolist()))}
        stab = int(on[perm[:, S]].all(axis=1).sum())
        if stab != c["stab"] or hist != c["line_hist"]:
            bad.append(ci)
        tot += 372000 // stab
        assert 372000 % stab == 0
        # invariant: line hist + sorted multiset of (for each point of S: sorted line counts through it)
        key = (tuple(sorted(hist.items())), tuple(sorted(tuple(sorted(lc[pt_lines[p]].tolist())) for p in S)), stab)
        inv.setdefault(key, []).append(ci)
        sets.append(on)
    # exact inequivalence inside invariant ties: orbit of one rep as bitmasks, test membership of the others
    w = (1 << np.arange(31, dtype=np.int64))
    n_exact = 0
    for key, lst in inv.items():
        if len(lst) < 2:
            continue
        masks = {int(sets[ci].astype(np.int64) @ w): ci for ci in lst}
        for ci in lst[:-1]:
            S = np.flatnonzero(sets[ci])
            orb = set(np.bitwise_or.reduce(w[perm[:, S].astype(np.int64)], axis=1).tolist())
            for mk, cj in masks.items():
                if cj != ci and mk in orb:
                    bad.append(("equivalent", ci, cj))
            n_exact += 1
    res[m] = dict(m=m, cap=cap, dfs_count=n_dfs, dfs_seconds=round(t_dfs, 1), n_classes=len(cl), orbit_sum=tot,
                  phase1_total=data["total_labeled_sets"], match=(n_dfs == tot == data["total_labeled_sets"]),
                  stab_or_hist_mismatch_or_equivalent=bad, invariant_classes=len(inv), exact_orbit_tests=n_exact)
    print(json.dumps(res[m]), flush=True)
json.dump(res, open("logs/p2_count_check.json", "w"), indent=1)
