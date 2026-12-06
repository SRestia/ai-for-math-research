"""3D negative control with symmetry breaking: no (7,3)-arc in PG(3,5) (7 points, every plane <= 3).
In such a set no 4 points are coplanar, so any 5 of its points form a frame; PGL(4,5) is transitive on frames,
so WLOG e1,e2,e3,e4,(1,1,1,1) are in the set. usage: python s1b_frame_control.py <n> <time_limit> <workers>"""
import sys, time, json
from ortools.sat.python import cp_model
from pg import PG
n = int(sys.argv[1]); tl = float(sys.argv[2]); workers = int(sys.argv[3])
g = PG(4)
md = cp_model.CpModel()
x = [md.NewBoolVar(f"x{i}") for i in range(g.n)]
for p in [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 1, 1)]:
    md.Add(x[g.index[p]] == 1)
md.Add(sum(x) == n)
for h in range(g.n):
    md.Add(sum(x[p] for p in g.hyp_points[h]) <= 3)
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
t = time.time(); st = s.Solve(md)
print(json.dumps(dict(control=f"pg3_{n}_3_frame_fixed", status=s.StatusName(st), seconds=round(time.time() - t, 2),
                      workers=workers, conflicts=s.NumConflicts())), flush=True)
