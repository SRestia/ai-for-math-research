"""Near-miss measurement on the whole problem (no case split): 103 distinct points of PG(3,5), every plane <= 23,
minimise the number of planes with 23 points. Objective 0 <=> a (103,22)-arc. usage: python s5_nearmiss.py <tl> <workers>"""
import sys, time, json
from ortools.sat.python import cp_model
from pg import PG
tl = float(sys.argv[1]); workers = int(sys.argv[2])
g = PG(4)
md = cp_model.CpModel()
x = [md.NewBoolVar(f"x{i}") for i in range(g.n)]
z = [md.NewBoolVar(f"z{i}") for i in range(g.n)]
md.Add(sum(x) == 103)
for h in range(g.n):
    md.Add(sum(x[p] for p in g.hyp_points[h]) <= 22 + z[h])
md.Minimize(sum(z))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
t = time.time(); st = s.Solve(md)
rec = dict(model="nearmiss_103_23", status=s.StatusName(st), seconds=round(time.time() - t, 2), workers=workers,
           best_objective=(s.ObjectiveValue() if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None),
           best_bound=s.BestObjectiveBound(),
           solution=([i for i in range(g.n) if s.Value(x[i])] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None))
open("logs/s5_nearmiss.jsonl", "a").write(json.dumps(rec) + "\n")
print(json.dumps(rec), flush=True)
