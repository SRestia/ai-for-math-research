"""Feasibility test for "K is a (103,22)-arc and K∩H is a given m-set S" (H = {x0=0}), one class of S at a time.
usage: python s3_case.py <m> <first_class> <last_class_exclusive> <time_limit> <workers> <mode> [gb]
  mode: raw   = only: K∩H = S, |K| = 103, every plane <= 22
        extra = raw + implied necessary conditions (every line <= 5; planes through a cap-line of S have == 22;
                no planes with 2,7,12,17 points) + symmetry breaking "affine origin not in K" (translations of
                AG(3,5) = PG(3,5)\\H fix H pointwise and are transitive on affine points; K misses some affine point).
  gb (optional, default 22): bound used for planes whose line at infinity misses S entirely (23 = relaxed control).
Appends one JSON line per class to logs/s3_case_m<m>_<mode>.jsonl
"""
import sys, time, json
from ortools.sat.python import cp_model
from pg import PG

m_ = int(sys.argv[1]); c0 = int(sys.argv[2]); c1 = int(sys.argv[3]); tl = float(sys.argv[4])
workers = int(sys.argv[5]); mode = sys.argv[6]
gb = int(sys.argv[7]) if len(sys.argv) > 7 else 22
cap = (m_ + 7) // 5
data = json.load(open(f"classes_m{m_}.json"))
g = PG(4)
Hidx = g.index[(1, 0, 0, 0)]
Hpts = set(g.hyp_points[Hidx])
lines = g.lines() if mode == "extra" else None
logname = f"logs/s3_case_m{m_}_{mode}{'' if gb == 22 else '_gb%d' % gb}.jsonl"
for ci in range(c0, min(c1, data["n_classes"])):
    cls = data["classes"][ci]
    S = {g.index[(0, *p)] for p in cls["points"]}
    assert len(S) == m_ and S <= Hpts
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{i}") for i in range(g.n)]
    for p in Hpts:
        md.Add(x[p] == (1 if p in S else 0))
    md.Add(sum(x) == 103)
    for h in range(g.n):
        if h == Hidx:
            continue
        r = sum(1 for p in S if g.inc[h, p])
        assert r <= cap
        e = sum(x[p] for p in g.hyp_points[h])
        md.Add(e <= (22 if r > 0 else gb))
        if mode == "extra" and gb == 22:
            if r == cap:
                md.Add(e == 22)
            for bad in (2, 7, 12, 17):
                md.Add(e != bad)
    if mode == "extra":
        for l in lines:
            md.Add(sum(x[p] for p in l) <= 5)
        md.Add(x[g.index[(1, 0, 0, 0)]] == 0)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = workers
    t = time.time()
    st = s.Solve(md)
    dt = time.time() - t
    sol = None; chk = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        sol = [i for i in range(g.n) if s.Value(x[i])]
        cnt = [len(set(sol) & set(g.hyp_points[h])) for h in range(g.n)]
        chk = dict(size=len(sol), max_plane=max(cnt), H_count=cnt[Hidx])
    rec = dict(m=m_, cls=ci, mask=cls["mask"], stab=cls["stab"], line_hist=cls["line_hist"], mode=mode, gb=gb,
               status=s.StatusName(st), seconds=round(dt, 2), workers=workers, time_limit=tl,
               conflicts=s.NumConflicts(), branches=s.NumBranches(), check=chk, solution=sol)
    with open(logname, "a") as f:
        f.write(json.dumps(rec) + "\n")
    print(json.dumps({k: v for k, v in rec.items() if k != "solution"}), flush=True)
