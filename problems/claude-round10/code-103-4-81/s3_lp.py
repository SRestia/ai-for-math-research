"""LP relaxation / MILP (HiGHS via scipy) for the per-class problems. Independent of CP-SAT.
usage: python s3_lp.py lp                -> LP relaxation feasibility for every class of m=3,8,13,18
       python s3_lp.py milp <m> <cls0> <cls1> <time_limit>   -> HiGHS MILP on classes [cls0,cls1)
Model = "extra" model of s3_case.py minus the disequalities (planes <=22, lines <=5, cap-line planes ==22,
origin not in K).
"""
import sys, json, time
import numpy as np
from scipy.optimize import linprog, milp, LinearConstraint, Bounds
from pg import PG

g = PG(4)
Hidx = g.index[(1, 0, 0, 0)]
Hpts = set(g.hyp_points[Hidx])
lines = g.lines()
origin = g.index[(1, 0, 0, 0)]


def build(m_, pts):
    cap = (m_ + 7) // 5
    S = {g.index[(0, *p)] for p in pts}
    lb = np.zeros(g.n); ub = np.ones(g.n)
    for p in Hpts:
        lb[p] = ub[p] = 1.0 if p in S else 0.0
    ub[origin] = 0.0
    A_ub = []; b_ub = []; A_eq = [np.ones(g.n)]; b_eq = [103.0]
    for h in range(g.n):
        if h == Hidx:
            continue
        row = g.inc[h].astype(float)
        r = sum(1 for p in S if g.inc[h, p])
        if r == cap:
            A_eq.append(row); b_eq.append(22.0)
        else:
            A_ub.append(row); b_ub.append(22.0)
    for l in lines:
        row = np.zeros(g.n); row[list(l)] = 1.0
        A_ub.append(row); b_ub.append(5.0)
    return np.array(A_ub), np.array(b_ub), np.array(A_eq), np.array(b_eq), lb, ub


def classes(m_):
    if m_ == 3:
        return [dict(points=[[1, 0, 0], [0, 1, 0], [0, 0, 1]])]
    return json.load(open(f"classes_m{m_}.json"))["classes"]


if sys.argv[1] == "lp":
    for m_ in (3, 8, 13, 18):
        nin = 0; cl = classes(m_); t = time.time()
        for c in cl:
            A_ub, b_ub, A_eq, b_eq, lb, ub = build(m_, c["points"])
            r = linprog(np.zeros(g.n), A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=list(zip(lb, ub)), method="highs")
            nin += (r.status == 2)
        print(json.dumps(dict(m=m_, n_classes=len(cl), lp_infeasible=nin, seconds=round(time.time() - t, 1))), flush=True)
else:
    m_ = int(sys.argv[2]); c0 = int(sys.argv[3]); c1 = int(sys.argv[4]); tl = float(sys.argv[5])
    cl = classes(m_)
    for ci in range(c0, min(c1, len(cl))):
        A_ub, b_ub, A_eq, b_eq, lb, ub = build(m_, cl[ci]["points"])
        t = time.time()
        r = milp(np.zeros(g.n), constraints=[LinearConstraint(A_ub, -np.inf, b_ub), LinearConstraint(A_eq, b_eq, b_eq)],
                 integrality=np.ones(g.n), bounds=Bounds(lb, ub), options=dict(time_limit=tl))
        rec = dict(solver="highs_milp", m=m_, cls=ci, status=int(r.status), message=r.message, seconds=round(time.time() - t, 1))
        open("logs/s3_milp.jsonl", "a").write(json.dumps(rec) + "\n")
        print(json.dumps(rec), flush=True)
