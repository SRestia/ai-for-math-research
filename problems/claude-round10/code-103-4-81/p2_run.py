"""Worker: decide one class (one process, sub-cases run one after the other).  Resumable when --log is given.

usage: python p2_run.py <m> <cls> <solver> <time_limit> '<opts json>' [workers]
                        [--scheme whole|chain] [--log FILE] [--pass 1|2] [--bal-solver S] [--bal-workers N] [--bal-opts JSON]
  solver     : highs | cpsat | scip   (time_limit is per sub-case)
  --scheme   : whole = the class as one problem;  chain = the sub-cases of p2_model.chain_tasks
  --bal-*    : in the chain scheme, solver / workers / extra opts for the final "balanced" sub-case (default: same)
  --log      : records are appended there (with a lock); sub-cases that already have a conclusive record in this pass,
               or a TIMEOUT record of the same solver with time_limit >= this one, are skipped.
Every record is also printed on stdout.  A FEASIBLE result writes FOUND_class<cls>.json and runs verify_code.py.
"""
import argparse, json, subprocess, sys, time
import p2_log
from p2_model import load_classes, make_spec, solve, cap_lines, chain_tasks, BAD_BASE, BAD_MIN, g

ap = argparse.ArgumentParser()
ap.add_argument("m", type=int); ap.add_argument("cls", type=int); ap.add_argument("solver"); ap.add_argument("tl", type=float)
ap.add_argument("opts", nargs="?", default="{}"); ap.add_argument("workers", nargs="?", type=int, default=1)
ap.add_argument("--scheme", default="whole"); ap.add_argument("--log", default=None)
ap.add_argument("--pass", dest="pas", type=int, default=1)
ap.add_argument("--bal-solver", default=None); ap.add_argument("--bal-workers", type=int, default=None)
ap.add_argument("--bal-opts", default="{}")
a = ap.parse_args()
opts = json.loads(a.opts)
basekey = json.dumps(opts, sort_keys=True)
cls = load_classes(a.m)[a.cls]
bad = BAD_BASE + (BAD_MIN if opts.get("minimal") else ())
if a.scheme == "chain":
    tasks = chain_tasks(a.m, cls["points"], bad)
else:
    tasks = [("whole", {})]
done = set(); timed = set()
if a.log:
    for r in p2_log.read(a.log, a.m):
        if r.get("cls") != a.cls or r.get("pass", 1) != a.pas:
            continue
        if r.get("scheme", "whole") != a.scheme or r.get("base_opts", "{}") != basekey:
            continue
        if r.get("status") in ("INFEASIBLE", "FEASIBLE"):
            done.add(r.get("sub", "whole"))
        elif r.get("status") == "TIMEOUT" and r.get("time_limit", 0) >= a.tl:
            timed.add((r.get("sub", "whole"), p2_log.fam(r.get("solver")), r.get("workers", 1)))
for lab, upd in tasks:
    solver, workers, o = a.solver, a.workers, dict(opts)
    o.update(upd)
    if lab == "balanced":
        solver = a.bal_solver or solver
        workers = a.bal_workers or workers
        o.update(json.loads(a.bal_opts))
    if lab in done or (lab, solver, workers) in timed:
        continue
    spec = make_spec(a.m, cls["points"], o)
    r = solve(spec, solver, a.tl, workers)
    dep = []
    if o.get("minimal"):
        dep.append("nonexistence for m=3, 8, 13 (minimality assumption: no 3-, 8-, 13-point planes)")
    rec = dict(m=a.m, cls=a.cls, cap_lines=cap_lines(a.m, cls), **{"pass": a.pas}, scheme=a.scheme, sub=lab,
               nsub=len(tasks), base_opts=basekey, opts=o, time_limit=a.tl, **r, depends_on=dep, certificate="none",
               ts=time.strftime("%Y-%m-%d %H:%M:%S"))
    if rec["status"] == "FEASIBLE":
        ctl = bool(o.get("control"))  # control runs (planes <= 23) only test the pipeline; they never write FOUND files
        stem = f"{'CONTROL' if ctl else 'FOUND'}_class{a.cls}"
        fn = stem + ".json"
        json.dump(dict(m=a.m, cls=a.cls, point_indices=r["solution"], columns=[list(g.points[p]) for p in r["solution"]],
                       record={k: v for k, v in rec.items() if k != "solution"}), open(fn, "w"))
        out = subprocess.run([sys.executable, "verify_code.py", fn, "103", "80" if ctl else "81"], capture_output=True,
                             text=True, creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        open(stem + ".verify.txt", "w").write(out.stdout + out.stderr)
        rec["verify"] = out.stdout.strip()
    if a.log:
        p2_log.append(a.log, rec)
    print(json.dumps(rec), flush=True)
    if rec["status"] == "FEASIBLE":
        break
