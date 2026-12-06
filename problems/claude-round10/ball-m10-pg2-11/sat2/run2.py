# -*- coding: utf-8 -*-
"""Pass-2 branch runner (CP-SAT, pruned model).  usage:
   python run2.py LIMIT NPROC DEADLINE_EPOCH PRUNE WORKERS OUTFILE [filter-expr] [ids-file]
PRUNE: comma list out of P,L,M,two,lin  or 'none' (= round-1 base model).
Each process uses WORKERS CP-SAT threads, so threads in use = NPROC*WORKERS.
Appends one JSON line per branch to OUTFILE (default runs.jsonl).
Skips branches that are INFEASIBLE in sat2/runs.jsonl, and branches that already have
an UNKNOWN record with the same config and limit >= LIMIT.
filter-expr is evaluated with t,s,c,f and 'pending' (True if not UNSAT in round 1)."""
import sys, json, time, os, multiprocessing as mp
import prune as PR
import model

HERE = os.path.dirname(os.path.abspath(__file__))
FOUND = os.path.join(HERE, "FOUND_32.txt")


def work(args):
    b, limit, deadline, prune, workers = args
    left = deadline - time.time()
    if left < 20:
        return b, "SKIPPED_DEADLINE", 0.0, None, limit
    lim = min(limit, left - 8)
    st, dt, pts = PR.solve_pruned(b, time_limit=lim, workers=workers, prune=prune)
    return b, st, dt, pts, lim


def main():
    limit, nproc, deadline = float(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    prune = tuple(x for x in sys.argv[4].split(",") if x and x != "none")
    workers = int(sys.argv[5])
    out = os.path.join(HERE, sys.argv[6] if len(sys.argv) > 6 else "runs.jsonl")
    filt = sys.argv[7] if len(sys.argv) > 7 else "pending"
    ids = None
    if len(sys.argv) > 8:
        ids = [l.strip() for l in open(sys.argv[8]) if l.strip()]
    cfg = "prune:" + (",".join(prune) if prune else "none")
    import ortools
    done, tried = set(), {}
    main_out = os.path.join(HERE, "runs.jsonl")
    for fn in {main_out, out}:
        if os.path.exists(fn):
            for line in open(fn, encoding="utf-8"):
                r = json.loads(line)
                if r["status"] == "INFEASIBLE" and fn == main_out:
                    done.add(r["id"])
                elif r["status"] == "UNKNOWN":
                    k = (r["id"], r["config"], r["workers"])
                    tried[k] = max(tried.get(k, 0), r["limit"])
    pend, r1done = PR.pending_branches()
    pend_ids = {model.branch_id(b) for b in pend}
    bs = []
    for b in model.branches("gpt"):
        bid = model.branch_id(b)
        env = dict(b, f=32 - b["t"] - b["s"] + b["c"], pending=bid in pend_ids)
        if ids is not None:
            if bid in ids:
                bs.append(b)
        elif eval(filt, {}, env):
            bs.append(b)
    todo = [b for b in bs if (ids is not None or model.branch_id(b) not in done)
            and tried.get((model.branch_id(b), cfg, workers), 0) < limit - 1]
    todo.sort(key=lambda b: (32 - b["t"] - b["s"] + b["c"], -b["t"], b["c"]))
    print("branches", len(bs), "todo", len(todo), "limit", limit, "cfg", cfg, "workers", workers, flush=True)
    cnt = {}
    with mp.Pool(nproc) as pool, open(out, "a", encoding="utf-8") as fo:
        for b, st, dt, pts, lim in pool.imap_unordered(work, [(b, limit, deadline, prune, workers) for b in todo]):
            if st == "SKIPPED_DEADLINE":
                cnt[st] = cnt.get(st, 0) + 1
                continue
            bid = model.branch_id(b)
            rec = dict(id=bid, t=b["t"], s=b["s"], c=b["c"], U=b["U"], V=b["V"], n=32, status=st,
                       time=round(dt, 2), limit=round(lim, 1), workers=workers, config=cfg,
                       pending_round1=bid in pend_ids,
                       solver="ortools-cpsat-%s" % ortools.__version__, ts=time.strftime("%H:%M:%S"))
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
            cnt[st] = cnt.get(st, 0) + 1
            print(rec["ts"], rec["id"], st, rec["time"], flush=True)
            if pts is not None and rec.get("independent_check"):
                print("FOUND VERIFIED SOLUTION", flush=True)
                pool.terminate()
                break
    print("summary", cnt, flush=True)


if __name__ == "__main__":
    main()
