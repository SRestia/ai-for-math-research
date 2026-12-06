"""Step 2 (solver route, independent of the Latin-square reduction): raw CP-SAT model for the m=3 case.
H = {x0 = 0}; K∩H = {e1,e2,e3} exactly; 100 affine points; every plane <= 22.
usage: python s2_m3_cpsat.py <generic_bound> <time_limit> <workers> [extra]
  generic_bound = 22 is the real problem; 23 relaxes ONLY the planes whose line at infinity misses the triangle
  (positive control: the Latin-square enumeration says the relaxed problem is feasible).
  extra: add the necessary conditions (lines <= 5; planes through a triangle edge == 22; forbidden plane sizes).
No symmetry breaking is used here.
"""
import sys, time, json
from ortools.sat.python import cp_model
from pg import PG

gb = int(sys.argv[1]); tl = float(sys.argv[2]); workers = int(sys.argv[3])
extra = len(sys.argv) > 4 and sys.argv[4] == "extra"
g = PG(4)
tri = [g.index[(0, 1, 0, 0)], g.index[(0, 0, 1, 0)], g.index[(0, 0, 0, 1)]]
Hidx = g.index[(1, 0, 0, 0)]  # plane x0 = 0
Hpts = set(g.hyp_points[Hidx])
m = cp_model.CpModel()
x = [m.NewBoolVar(f"x{i}") for i in range(g.n)]
for p in Hpts:
    m.Add(x[p] == (1 if p in tri else 0))
m.Add(sum(x) == 103)
ngen = 0
for h in range(g.n):
    if h == Hidx:
        continue
    r = sum(1 for p in tri if g.inc[h, p])
    bound = 22 if r > 0 else gb
    ngen += (r == 0)
    e = sum(x[p] for p in g.hyp_points[h])
    m.Add(e <= bound)
    if extra:
        if r == 2:
            m.Add(e == 22)
        if gb == 22:
            for bad in (2, 7, 12, 17):
                m.Add(e != bad)
if extra:
    for l in g.lines():
        m.Add(sum(x[p] for p in l) <= 5)
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = tl
s.parameters.num_workers = workers
t = time.time()
st = s.Solve(m)
dt = time.time() - t
sol = None
ok = None
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    sol = [i for i in range(g.n) if s.Value(x[i])]
    S = set(sol)
    cnt = [len(S & set(g.hyp_points[h])) for h in range(g.n)]
    ok = dict(size=len(sol), max_plane=max(cnt), n_planes_over_22=sum(c > 22 for c in cnt), H_count=cnt[Hidx])
print(json.dumps(dict(model="m3_raw", generic_bound=gb, extra=extra, n_generic_planes=ngen, status=s.StatusName(st),
                      seconds=round(dt, 2), workers=workers, time_limit=tl, conflicts=s.NumConflicts(),
                      branches=s.NumBranches(), check=ok, solution=sol)), flush=True)
