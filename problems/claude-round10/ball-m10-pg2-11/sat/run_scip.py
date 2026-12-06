# -*- coding: utf-8 -*-
"""SCIP branch runner (second solver).  usage:
   python run_scip.py MODE LIMIT NPROC DEADLINE_EPOCH [filter-expr]
Works on branches not yet INFEASIBLE in runs.jsonl, easiest first; appends to the
same runs.jsonl with solver = SCIP.  Base model only (model.branch_constraints)."""
import sys, json, time, os, multiprocessing as mp
import model

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs.jsonl")
FOUND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "FOUND_32.txt")


def work(args):
    b, limit, deadline = args
    left = deadline - time.time()
    if left < 20:
        return b, "SKIPPED_DEADLINE", 0.0, None, limit, 0
    from scip_check import scip_solve
    lim = min(limit, left - 8)
    st, dt, pts, nodes = scip_solve(b, lim)
    return b, st, dt, pts, lim, nodes


def main():
    mode, limit, nproc, deadline = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    filt = sys.argv[5] if len(sys.argv) > 5 else "True"
    done, tried = set(), {}
    for line in open(OUT, encoding="utf-8"):
        r = json.loads(line)
        if r["status"] == "INFEASIBLE":
            done.add(r["id"])
        elif r["status"] == "UNKNOWN" and r["solver"].startswith("SCIP"):
            tried[r["id"]] = max(tried.get(r["id"], 0), r["limit"])
    bs = [b for b in model.branches(mode) if eval(filt, {}, dict(b, f=32 - b["t"] - b["s"] + b["c"]))]
    todo = [b for b in bs if model.branch_id(b) not in done and tried.get(model.branch_id(b), 0) < limit - 1]
    todo.sort(key=lambda b: (32 - b["t"] - b["s"] + b["c"], -b["t"], b["c"]))
    print("SCIP mode", mode, "branches", len(bs), "todo", len(todo), "limit", limit, flush=True)
    cnt = {}
    with mp.Pool(nproc) as pool, open(OUT, "a", encoding="utf-8") as fo:
        for b, st, dt, pts, lim, nodes in pool.imap_unordered(work, [(b, limit, deadline) for b in todo]):
            if st == "SKIPPED_DEADLINE":
                cnt[st] = cnt.get(st, 0) + 1
                continue
            status = {"infeasible": "INFEASIBLE", "optimal": "OPTIMAL"}.get(st, "UNKNOWN")
            rec = dict(id=model.branch_id(b), mode=mode, t=b["t"], s=b["s"], c=b["c"], U=b["U"], V=b["V"],
                       n=32, status=status, raw_status=st, time=round(dt, 2), limit=round(lim, 1), workers=1,
                       config="base", nodes=nodes, solver="SCIP-10.0-pyscipopt-6.3.0", ts=time.strftime("%H:%M:%S"))
            if pts is not None:
                ok, sizes = model.check_blocking_set(pts, n_expected=32)
                rec["points"] = pts
                rec["independent_check"] = ok
                if ok:
                    with open(FOUND, "w", encoding="utf-8") as ff:
                        ff.write("32-point double blocking set in PG(2,11) (independently checked on 133 lines)\n")
                        ff.write("branch %s\n" % rec["id"])
                        ff.write("points: %s\n" % json.dumps(sorted(pts)))
                        ff.write("line intersection sizes: %s\n" % json.dumps(
                            sorted((list(k), v) for k, v in sizes.items())))
            fo.write(json.dumps(rec) + "\n"); fo.flush()
            cnt[status] = cnt.get(status, 0) + 1
            print(rec["ts"], rec["id"], status, rec["time"], flush=True)
            if pts is not None and rec.get("independent_check"):
                print("FOUND VERIFIED SOLUTION", flush=True)
                pool.terminate()
                break
    print("summary", cnt, flush=True)


if __name__ == "__main__":
    main()
