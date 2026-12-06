"""Model-variant experiments for one class. usage: python s3_exp.py <m> <cls> <time_limit> <workers> <flags>
flags: comma list out of
  diseq    planes != 2,7,12,17
  coupled  5*|K∩L| <= 7 + |K∩π| for every incident (line L, plane π)   (Lemma 6.4(a) in linear form)
  lin2     CP-SAT linearization_level = 2
  minm     assume H has the smallest size among planes of size 3,8,13,18 (no plane of a smaller such size)
  nosb     drop "origin not in K"
Always: K∩H = S, |K| = 103, planes <= 22, lines <= 5, cap-line planes == 22.
"""
import sys, time, json
from ortools.sat.python import cp_model
from pg import PG

m_ = int(sys.argv[1]); ci = int(sys.argv[2]); tl = float(sys.argv[3]); workers = int(sys.argv[4])
flags = set(sys.argv[5].split(",")) if len(sys.argv) > 5 else set()
cap = (m_ + 7) // 5
cls = json.load(open(f"classes_m{m_}.json"))["classes"][ci]
g = PG(4)
Hidx = g.index[(1, 0, 0, 0)]
Hpts = set(g.hyp_points[Hidx])
S = {g.index[(0, *p)] for p in cls["points"]}
md = cp_model.CpModel()
x = [md.NewBoolVar(f"x{i}") for i in range(g.n)]
for p in Hpts:
    md.Add(x[p] == (1 if p in S else 0))
md.Add(sum(x) == 103)
pe = {}
for h in range(g.n):
    e = sum(x[p] for p in g.hyp_points[h])
    pe[h] = e
    if h == Hidx:
        continue
    r = sum(1 for p in S if g.inc[h, p])
    md.Add(e <= 22)
    if r == cap:
        md.Add(e == 22)
    if "diseq" in flags:
        for bad in (2, 7, 12, 17):
            md.Add(e != bad)
    if "minm" in flags:
        for bad in (3, 8, 13, 18):
            if bad < m_:
                md.Add(e != bad)
lines = g.lines()
for l in lines:
    le = sum(x[p] for p in l)
    md.Add(le <= 5)
    if "coupled" in flags:
        ls = set(l)
        for h in range(g.n):
            if h != Hidx and all(g.inc[h, p] for p in l):
                md.Add(5 * le <= 7 + pe[h])
if "nosb" not in flags:
    md.Add(x[g.index[(1, 0, 0, 0)]] == 0)
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = tl
s.parameters.num_workers = workers
if "lin2" in flags:
    s.parameters.linearization_level = 2
t = time.time()
st = s.Solve(md)
rec = dict(m=m_, cls=ci, flags=sorted(flags), status=s.StatusName(st), seconds=round(time.time() - t, 2), workers=workers,
           time_limit=tl, conflicts=s.NumConflicts(), branches=s.NumBranches())
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    rec["solution"] = [i for i in range(g.n) if s.Value(x[i])]
open("logs/s3_exp.jsonl", "a").write(json.dumps(rec) + "\n")
print(json.dumps(rec), flush=True)
