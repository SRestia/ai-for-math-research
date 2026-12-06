"""Step 1: positive / negative controls for the CP-SAT model.
usage: python s1_controls.py <name> [time_limit] [workers]
"""
import sys, time, json
from ortools.sat.python import cp_model
from pg import PG


def arc_model(geom, n, s, exact=True):
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{i}") for i in range(geom.n)]
    if exact:
        m.Add(sum(x) == n)
    else:
        m.Add(sum(x) >= n)
    for h in range(geom.n):
        m.Add(sum(x[p] for p in geom.hyp_points[h]) <= s)
    return m, x


def solve(m, x, tl, workers, seed=1):
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = workers
    s.parameters.random_seed = seed
    t = time.time()
    st = s.Solve(m)
    dt = time.time() - t
    sol = [i for i in range(len(x)) if s.Value(x[i])] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    return s.StatusName(st), dt, sol, dict(conflicts=s.NumConflicts(), branches=s.NumBranches())


CONTROLS = {
    # name: (dim, n, s, expected)
    "pg2_6_2": (3, 6, 2, "FEASIBLE"),      # oval
    "pg2_7_2": (3, 7, 2, "INFEASIBLE"),    # task's negative control
    "pg2_11_3": (3, 11, 3, "FEASIBLE"),    # m_3(2,5)=11
    "pg2_12_3": (3, 12, 3, "INFEASIBLE"),
    "pg2_16_4": (3, 16, 4, "FEASIBLE"),    # m_4(2,5)=16
    "pg2_17_4": (3, 17, 4, "INFEASIBLE"),
    "pg2_22_5": (3, 22, 5, "FEASIBLE"),    # task's positive control
    "pg2_23_5": (3, 23, 5, "?task says INFEASIBLE; AG(2,5) minus 2 points says FEASIBLE"),
    "pg2_25_5": (3, 25, 5, "FEASIBLE"),    # AG(2,5)
    "pg2_26_5": (3, 26, 5, "INFEASIBLE"),
    "pg3_6_3": (4, 6, 3, "FEASIBLE"),      # twisted cubic: arc in PG(3,5)
    "pg3_7_3": (4, 7, 3, "INFEASIBLE"),    # max arc in PG(3,q), q odd >3, is q+1
    "pg3_104_23": (4, 104, 23, "FEASIBLE"),  # [104,4,81]_5 exists
    "pg3_103_22": (4, 103, 22, "OPEN"),    # the problem itself, raw model, for reference only
}

if __name__ == "__main__":
    name = sys.argv[1]
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 60
    workers = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    dim, n, s, exp = CONTROLS[name]
    g = PG(dim)
    m, x = arc_model(g, n, s)
    st, dt, sol, stats = solve(m, x, tl, workers)
    ok = None
    if sol is not None:
        cnt = [sum(1 for p in g.hyp_points[h] if p in set(sol)) for h in range(g.n)]
        ok = (len(sol) == n and max(cnt) <= s)
    print(json.dumps(dict(control=name, expected=exp, status=st, seconds=round(dt, 2), workers=workers,
                          time_limit=tl, verified=ok, stats=stats, solution=sol)), flush=True)
