"""Rerun the UNKNOWN groups of logs/s4_groups.jsonl with a longer limit and the implied constraint "every line <= 5".
usage: python s4b_rerun.py <time_limit> <workers>"""
import sys, time, json
from ortools.sat.python import cp_model
from pg import PG, Q, normalize
tl = float(sys.argv[1]); workers = int(sys.argv[2])
g = PG(4); N = g.n
lines = g.lines()
for rec in [json.loads(l) for l in open("logs/s4_groups.jsonl")]:
    if rec["status"] != "UNKNOWN":
        continue
    A = rec["generator"]
    pp = [g.index[normalize([sum(A[i][j] * p[j] for j in range(4)) for i in range(4)])] for p in g.points]
    pd = list(range(N))
    for _ in range(rec["power"]):
        pd = [pp[i] for i in pd]
    orb = [-1] * N; sizes = []
    for i in range(N):
        if orb[i] < 0:
            j = i; k = 0
            while orb[j] < 0:
                orb[j] = len(sizes); j = pd[j]; k += 1
            sizes.append(k)
    assert len(sizes) == rec["n_point_orbits"]
    md = cp_model.CpModel()
    y = [md.NewBoolVar(f"y{i}") for i in range(len(sizes))]
    md.Add(sum(sizes[i] * y[i] for i in range(len(sizes))) == 103)
    seen = set()
    for pts, bound in [(g.hyp_points[h], 22) for h in range(N)] + [(l, 5) for l in lines]:
        coef = {}
        for p in pts:
            coef[orb[p]] = coef.get(orb[p], 0) + 1
        key = (tuple(sorted(coef.items())), bound)
        if key in seen:
            continue
        seen.add(key)
        md.Add(sum(v * y[i] for i, v in coef.items()) <= bound)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl; s.parameters.num_workers = workers
    t = time.time(); st = s.Solve(md)
    out = dict(order=rec["order"], n_point_orbits=len(sizes), point_orbit_sizes=rec["point_orbit_sizes"],
               generator=A, power=rec["power"], status=s.StatusName(st), seconds=round(time.time() - t, 2),
               time_limit=tl, workers=workers, conflicts=s.NumConflicts())
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        pts = [p for p in range(N) if s.Value(y[orb[p]])]
        json.dump(dict(columns=[list(g.points[p]) for p in pts], generator=A, power=rec["power"]),
                  open(f"found_rerun_{rec['order']}_{len(sizes)}.json", "w"))
        out["found"] = True
    open("logs/s4b_rerun.jsonl", "a").write(json.dumps(out) + "\n")
    print(json.dumps({k: v for k, v in out.items() if k != "generator"}), flush=True)
