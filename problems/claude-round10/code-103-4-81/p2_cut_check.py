"""Soundness checks for the two cuts used in phase 2 (opts lbcut, holeline).  Does not import p2_model for part A.
A. Exhaustive check in PG(2,5) of the lemma behind 'holeline': for EVERY 22-subset T of the plane with at most 5 points
   on every line (equivalently: every 9-subset B = complement that meets all 31 lines; all C(31,9) = 20160075 subsets are
   enumerated), no line has exactly one point of T and at most one line has no point of T.
B. LP check of 'lbcut' (uses p2_model): for one class each of m = 13 and m = 18, the minimum of |K∩P| over the LP
   relaxation of the base model equals 15 - m + 5r (r = number of S-points on P∩H) for every plane P != H that is not
   fixed, i.e. the bound used is exactly 'LP bound + 1' and the LP bound is one of the forbidden sizes 2, 7, 12, 17.
usage: python p2_cut_check.py
"""
import itertools, json, time
import numpy as np
from numba import njit

Q = 5
pts = [v for v in itertools.product(range(Q), repeat=3) if any(v) and next(x for x in v if x) == 1]
line_masks = np.array([sum(1 << i for i, p in enumerate(pts) if sum(a * b for a, b in zip(l, p)) % Q == 0) for l in pts],
                      dtype=np.int64)


@njit(cache=True)
def popc(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


@njit(cache=True)
def scan(line_masks):
    n_sub = 0; n_block = 0; n_with_line = 0; n_viol = 0
    x = (1 << 9) - 1
    limit = 1 << 31
    while x < limit:
        n_sub += 1
        ok = True
        for j in range(31):
            if x & line_masks[j] == 0:
                ok = False
                break
        if ok:
            n_block += 1
            empty = 0; one = 0
            for j in range(31):
                k = 6 - popc(x & line_masks[j])   # points of T = complement on this line
                if k == 0:
                    empty += 1
                elif k == 1:
                    one += 1
            if empty > 0:
                n_with_line += 1
            if one > 0 or empty > 1:
                n_viol += 1
        c = x & -x
        r = x + c
        x = (((r ^ x) >> 2) // c) | r
    return n_sub, n_block, n_with_line, n_viol


t = time.time()
n_sub, n_block, n_with_line, n_viol = scan(line_masks)
resA = dict(subsets_enumerated=int(n_sub), expected=20160075, blocking_9_sets=int(n_block),
            containing_a_line=int(n_with_line), without_line=int(n_block - n_with_line),
            lemma_violations=int(n_viol), seconds=round(time.time() - t, 1))
print("A", json.dumps(resA), flush=True)

from scipy.optimize import linprog
import p2_model as pm
resB = []
for m, ci in ((13, 11), (18, 24)):
    cls = pm.load_classes(m)[ci]
    base = pm.make_spec(m, cls["points"], {})
    cut = pm.make_spec(m, cls["points"], {"lbcut": 1})
    A, lo, hi, lb, ub = pm._matrices(base)
    eq = lo == hi
    A_ub = np.vstack([A[~eq & np.isfinite(hi)], -A[~eq & np.isfinite(lo)]])
    b_ub = np.concatenate([hi[~eq & np.isfinite(hi)], -lo[~eq & np.isfinite(lo)]])
    S = set(base["S"]); mism = 0; nchk = 0; hist = {}
    for h, lbv in cut["plane_lb"].items():
        r = sum(1 for p in S if pm.g.inc[h, p])
        res = linprog(pm.g.inc[h].astype(float), A_ub=A_ub, b_ub=b_ub, A_eq=A[eq], b_eq=hi[eq], bounds=list(zip(lb, ub)), method="highs")
        nchk += 1
        lpmin = round(res.fun, 6) if res.status == 0 else None
        if lpmin is None or abs(lpmin - (15 - m + 5 * r)) > 1e-6 or lbv != 16 - m + 5 * r or (15 - m + 5 * r) % 5 != 2:
            mism += 1
        hist[(r, lpmin, lbv)] = hist.get((r, lpmin, lbv), 0) + 1
    rec = dict(m=m, cls=ci, planes_checked=nchk, mismatches=mism, r_lpmin_cut_hist={str(k): v for k, v in sorted(hist.items())})
    resB.append(rec)
    print("B", json.dumps(rec), flush=True)
json.dump(dict(A=resA, B=resB), open("logs/p2_cut_check.json", "w"), indent=1)
