"""Empirical check of the lemma behind opts holeline (not a proof; the proof is in p2_model.py):
in a point set of PG(3,5), a plane with exactly 22 points in which every line has <= 5 points has no line with
exactly 1 point and at most one line with 0 points.
Test sets: the phase-1 near-miss (103 points, one 23-plane) and the (104,23)-arc control, plus random 103-sets
found by CP-SAT are not needed: every 22-plane of those two sets whose lines all have <= 5 points is checked.
usage: python p2_lemma_check.py
"""
import json
from pg import PG
g = PG(4)
lines = g.lines()
for fn in ("nearmiss_103_one23plane_columns.json", "control_104_23_columns.json", "CONTROL_class104.json"):
    try:
        cols = json.load(open(fn))
    except Exception as e:
        print(fn, "missing"); continue
    if isinstance(cols, dict):
        cols = cols["columns"]
    K = {g.index[tuple(c)] for c in cols}
    n22 = nchk = nbad = n0 = 0
    for h in range(g.n):
        P = set(g.hyp_points[h])
        if len(K & P) != 22:
            continue
        n22 += 1
        ls = [l for l in lines if set(l) <= P]
        assert len(ls) == 31
        cnt = [len(K & set(l)) for l in ls]
        if max(cnt) > 5:
            continue
        nchk += 1
        if 1 in cnt or cnt.count(0) > 1:
            nbad += 1
        n0 += cnt.count(0)
    print(fn, "22-planes", n22, "with all lines <=5:", nchk, "violating lemma:", nbad, "planes with an empty line:", n0)
