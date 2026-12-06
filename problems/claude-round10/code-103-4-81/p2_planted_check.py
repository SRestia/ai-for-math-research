"""Planted consistency check of the constraint generator with the cuts (opts lbcut + holeline).  No solver involved.
The phase-1 near-miss K* (103 points, every plane <= 22 except ONE 23-point plane P*, lines <= 5 except two 6-lines) is
moved so that one of its 18-point planes becomes H = {x0 = 0} and a hole sits at the affine origin.  Then every constraint
row of the m = 18 model for S = K*∩H is evaluated on K*.  K* is not an arc, so some rows must fail - but only rows whose
derivation uses the plane P* or a 6-point line:
  plane <= 22            : only P*
  line <= 5              : only the 6-point lines
  plane == 22 / plane lb : only planes Q with Q∩H = P*∩H (the pencil that contains P*), or lower bounds hit exactly
                           by a plane of size 2/7/12/17 (sizes impossible in an arc; K* has eight 17-point planes)
  hole-line rows of Q    : only if Q does not really have 22 points or Q contains a 6-point line
Any other violated row would mean a wrong cut or a bug.   usage: python p2_planted_check.py
"""
import itertools, json
import numpy as np
import p2_model as pm
from pg import normalize

g = pm.g
cols = json.load(open("nearmiss_103_one23plane_columns.json"))
if isinstance(cols, dict):
    cols = cols["columns"]
K0 = [tuple(c) for c in cols]


def inv_mod5(M):
    M = [list(r) + [int(i == j) for j in range(4)] for i, r in enumerate(M)]
    for c in range(4):
        piv = next(r for r in range(c, 4) if M[r][c] % 5)
        M[c], M[piv] = M[piv], M[c]
        iv = pow(M[c][c], 3, 5)
        M[c] = [(v * iv) % 5 for v in M[c]]
        for r in range(4):
            if r != c and M[r][c] % 5:
                f = M[r][c]
                M[r] = [(a - f * b) % 5 for a, b in zip(M[r], M[c])]
    return [r[4:] for r in M]


cnt0 = [sum(1 for p in K0 if sum(a * b for a, b in zip(g.points[h], p)) % 5 == 0) for h in range(g.n)]
total_unexcused = 0
out = []
for h0 in [h for h in range(g.n) if cnt0[h] == 18]:
    a = g.points[h0]
    # T: first row = a, completed to an invertible matrix
    rows = [list(a)]
    for e in ([1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]):
        cand = rows + [e]
        Mx = np.array(cand)
        # rank mod 5 by brute force: all nontrivial combinations nonzero
        dep = any(not any((sum(c * r[j] for c, r in zip(cs, cand)) % 5) for j in range(4))
                  for cs in itertools.product(range(5), repeat=len(cand)) if any(cs))
        if not dep:
            rows = cand
        if len(rows) == 4:
            break
    T = rows
    K1 = [tuple(sum(T[i][j] * p[j] for j in range(4)) % 5 for i in range(4)) for p in K0]
    K1 = [normalize(p) for p in K1]
    aff = {p for p in K1 if p[0] == 1}
    hole = next(q for q in itertools.product(range(5), repeat=3) if (1,) + q not in aff)
    K2 = [p if p[0] == 0 else (1,) + tuple((p[i + 1] - hole[i]) % 5 for i in range(3)) for p in K1]
    Kidx = {g.index[p] for p in K2}
    assert len(Kidx) == 103 and pm.ORIGIN not in Kidx
    S = [list(p[1:]) for p in K2 if p[0] == 0]
    assert len(S) == 18
    cnt = [len(Kidx & set(g.hyp_points[h])) for h in range(g.n)]
    assert sorted(cnt) == sorted(cnt0)
    pstar = cnt.index(23)
    six = [l for l in pm.LINES if len(Kidx & set(l)) == 6]
    try:
        spec = pm.make_spec(18, S, {"lbcut": 1, "holeline": 1})
    except AssertionError as e:
        out.append(dict(plane=h0, skipped="section has a line with 6 points")); continue
    A, lo, hi, lb, ub = pm._matrices(spec)
    v = np.zeros(A.shape[1])
    for p in Kidx:
        v[p] = 1
    k = g.n
    grp_plane = []
    planes22 = [h for h, val in spec["plane_eq"].items() if val == 22]
    gi = 0
    for h in planes22:
        on_H = [p for p in g.hyp_points[h] if p in pm.HSET]
        if len([p for p in on_H if p not in set(spec["S"])]) == 0:
            continue
        grp = spec["hole_groups"][gi]; gi += 1
        for L in grp:
            v[k] = 1.0 if not (Kidx & set(L)) else 0.0
            grp_plane.append(h); k += 1
    assert k == A.shape[1]
    val = A @ v
    viol = np.flatnonzero((val < lo - 1e-9) | (val > hi + 1e-9))
    Hline = lambda h: frozenset(p for p in g.hyp_points[h] if p in pm.HSET)
    star_line = Hline(pstar)
    plane_rows = [h for h in range(g.n) if h != pm.HIDX]
    n_plane = len(plane_rows); n_line = len(pm.LINES)
    kinds = {}; unexcused = []; detail = []
    for r in viol:
        if r == 0:
            kind, ok = "size", False
        elif r <= n_plane:
            h = plane_rows[r - 1]
            if h == pstar:
                kind, ok = "plane<=22 (P*)", True
            else:
                kind = "plane ==22 / lower bound"
                ok = Hline(h) == star_line
                if not ok and h in spec["plane_lb"] and cnt[h] == spec["plane_lb"][h] - 1 and cnt[h] in pm.BAD_BASE:
                    # the plane has one of the sizes 2, 7, 12, 17 that are impossible in an arc (KLR Lemma 6.4(c));
                    # K* has such planes (e.g. eight 17-point planes) because it is not an arc
                    kind = "lower bound hit by a plane of forbidden size 2/7/12/17"; ok = True
                if not ok:
                    detail.append(dict(plane=h, count=cnt[h], r=len(Hline(h) & set(spec["S"])),
                                       eq=spec["plane_eq"].get(h), lb=spec["plane_lb"].get(h)))
        elif r <= n_plane + n_line:
            kind = "line<=5"; ok = len(Kidx & set(pm.LINES[r - 1 - n_plane])) == 6
        else:
            # hole rows: 2 per line + 1 per group, in group order; recover the plane via the z columns in the row
            zc = [c for c in np.flatnonzero(A[r]) if c >= g.n]
            h = grp_plane[zc[0] - g.n]
            kind = "hole-line rows"
            ok = cnt[h] != 22 or any(set(l) <= set(g.hyp_points[h]) for l in six)
        kinds[kind] = kinds.get(kind, 0) + 1
        if not ok:
            unexcused.append(int(r))
    total_unexcused += len(unexcused)
    out.append(dict(plane=h0, rows=int(A.shape[0]), violated=int(len(viol)), by_kind=kinds, unexcused=unexcused,
                    five_lines_in_H=sum(1 for a_, r_ in pm.h_lines(set(spec["S"])) if r_ == 5),
                    hole_groups=len(spec["hole_groups"]), lb_rows=len(spec["plane_lb"]), unexcused_detail=detail))
    print(json.dumps(out[-1]), flush=True)
print("TOTAL unexcused violated rows:", total_unexcused)
json.dump(dict(results=out, total_unexcused=total_unexcused), open("logs/p2_planted_check.json", "w"), indent=1)
