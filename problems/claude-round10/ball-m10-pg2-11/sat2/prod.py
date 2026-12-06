# -*- coding: utf-8 -*-
"""Pass-2 production runner.  usage:
   python prod.py SOLVER LIMIT NPROC DEADLINE_EPOCH ORDERFILE
SOLVER:
   scip            SCIP 10 (pyscipopt), base model of round 1, single thread   [floating point]
   cpsat:<prune>   CP-SAT single worker, pruned model (prune = comma list of P,L,M,two,lin)
   split:<prune>   CP-SAT single worker; the branch is split by the rows of the local table
                   at P0 (c=1 only) and every row is solved as its own sub-branch; the branch
                   is INFEASIBLE iff every row is.  LIMIT is the total budget of the branch.
Each process is single threaded, so threads in use = NPROC.
Branches are taken in the order of ORDERFILE; a branch is claimed by creating
claims/<id>.<solver kind> (O_EXCL), so several pools can share one order file.
One JSON line per branch is appended to runs.jsonl."""
import sys, json, time, os, multiprocessing as mp
import prune as PR
import model

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "runs.jsonl")
FOUND = os.path.join(HERE, "FOUND_32.txt")
CLAIMS = os.path.join(HERE, "claims")
ALLB = None


def claim(bid, kind):
    os.makedirs(CLAIMS, exist_ok=True)
    try:
        fd = os.open(os.path.join(CLAIMS, "%s.%s" % (bid, kind)), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, ("%d %s" % (os.getpid(), time.strftime("%H:%M:%S"))).encode()); os.close(fd)
        return True
    except FileExistsError:
        return False


def work(args):
    bid, solver, limit, deadline = args
    kind = solver.replace(":", "-").replace(",", "")
    if os.path.exists(FOUND):
        return None
    left = deadline - time.time()
    if left < 60:
        return None
    if not claim(bid, kind):
        return None
    b = [x for x in model.branches("gpt") if model.branch_id(x) == bid][0]
    lim = min(limit, left - 15)
    rec = dict(id=bid, t=b["t"], s=b["s"], c=b["c"], U=b["U"], V=b["V"], n=32, limit=round(lim, 1),
               workers=1, start=time.strftime("%H:%M:%S"))
    pts = None
    if solver == "scip":
        import scip2
        st, dt, pts, nodes = scip2.scip_solve2(b, lim, opts="base")
        rec.update(status={"infeasible": "INFEASIBLE", "optimal": "OPTIMAL"}.get(st, "UNKNOWN"), raw_status=st,
                   nodes=nodes, config="base", solver="SCIP-10.0-pyscipopt-6.3.0", time=round(dt, 2))
    elif solver.startswith("cpsat:"):
        import ortools
        prune = tuple(x for x in solver.split(":")[1].split(",") if x and x != "none")
        st, dt, pts = PR.solve_pruned(b, time_limit=lim, workers=1, prune=prune)
        rec.update(status=st, config="prune:" + ",".join(prune), solver="ortools-cpsat-%s" % ortools.__version__,
                   time=round(dt, 2))
    elif solver.startswith("split:"):
        import ortools
        prune = tuple(x for x in solver.split(":")[1].split(",") if x and x != "none")
        assert b["c"] == 1
        rows = PR.branch_tables(b)[("P",)][1].tolist()
        t0 = time.time(); nin = 0; st = "INFEASIBLE"; worst = 0.0
        for row in rows:
            rem = lim - (time.time() - t0)
            if rem < 5:
                st = "UNKNOWN"; break
            fix = {("pencil", lam): row[lam - 1] for lam in model.NZ}
            s1, d1, pts = PR.solve_pruned(b, time_limit=rem, workers=1, prune=prune, fix_exc=fix)
            worst = max(worst, d1)
            if pts is not None:
                st = s1; break
            if s1 != "INFEASIBLE":
                st = "UNKNOWN"; break
            nin += 1
        rec.update(status=st, config="splitP+prune:" + ",".join(prune), rows=len(rows), rows_infeasible=nin,
                   max_row_time=round(worst, 1), solver="ortools-cpsat-%s" % ortools.__version__,
                   time=round(time.time() - t0, 2))
    rec["ts"] = time.strftime("%H:%M:%S")
    if pts is not None:
        ok, sizes = model.check_blocking_set(pts, n_expected=32)
        rec["points"] = pts
        rec["independent_check"] = ok
        if ok:
            with open(FOUND, "w", encoding="utf-8") as ff:
                ff.write("32-point double blocking set in PG(2,11) (independently checked on 133 lines)\n")
                ff.write("branch %s\n" % bid)
                ff.write("points: %s\n" % json.dumps(sorted(pts)))
                ff.write("line intersection sizes: %s\n" % json.dumps(sorted((list(k), v) for k, v in sizes.items())))
    return rec


def main():
    solver, limit, nproc, deadline, order = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
    ids = [l.strip() for l in open(os.path.join(HERE, order)) if l.strip()]
    print("solver", solver, "limit", limit, "nproc", nproc, "ids", len(ids), "pid", os.getpid(), flush=True)
    cnt = {}
    with mp.Pool(nproc) as pool:
        for rec in pool.imap_unordered(work, [(i, solver, limit, deadline) for i in ids], chunksize=1):
            if rec is None:
                continue
            with open(OUT, "a", encoding="utf-8") as fo:
                fo.write(json.dumps(rec) + "\n")
            cnt[rec["status"]] = cnt.get(rec["status"], 0) + 1
            print(rec["ts"], rec["id"], rec["solver"][:6], rec["status"], rec["time"], flush=True)
            if rec.get("independent_check"):
                print("FOUND VERIFIED SOLUTION", flush=True)
                pool.terminate()
                break
    print("summary", cnt, flush=True)


if __name__ == "__main__":
    main()
