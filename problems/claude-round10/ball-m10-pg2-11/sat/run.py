# -*- coding: utf-8 -*-
"""Branch runner.  usage:
   python run.py MODE LIMIT NPROC DEADLINE_EPOCH [redundant] [filter-expr]
MODE in gpt|weak|tiny.  Appends one JSON line per branch to runs.jsonl.
Branches already INFEASIBLE in runs.jsonl are skipped; branches that already have
an UNKNOWN record with limit >= LIMIT and the same 'redundant' flag are skipped.
Stops everything and writes FOUND_32.txt if a verified solution appears."""
import sys, json, time, os, multiprocessing as mp
import model

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "runs.jsonl")
FOUND = os.path.join(os.path.dirname(os.path.abspath(__file__)), "FOUND_32.txt")


def work(args):
    b, limit, red, deadline, lin, tight = args
    left = deadline - time.time()
    if left < 15:
        return b, "SKIPPED_DEADLINE", 0.0, None, limit, red
    lim = min(limit, left - 5)
    st, dt, pts = model.solve_cpsat(b, time_limit=lim, workers=1, redundant=red, lin=lin, tight=tight)
    return b, st, dt, pts, lim, (("red2" if red else "base") + ("" if lin is None else "+lin%d" % lin) + ("+tight" if tight else ""))


def main():
    mode, limit, nproc, deadline = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    opt = sys.argv[5] if len(sys.argv) > 5 else "base"
    red = "red" in opt
    lin = 2 if "lin2" in opt else None
    tight = "tight" in opt
    cfg = ("red2" if red else "base") + ("" if lin is None else "+lin%d" % lin) + ("+tight" if tight else "")
    filt = sys.argv[6] if len(sys.argv) > 6 else "True"
    import ortools
    done, tried = set(), {}
    if os.path.exists(OUT):
        for line in open(OUT, encoding="utf-8"):
            r = json.loads(line)
            if r["status"] == "INFEASIBLE":
                done.add(r["id"])
            elif r["status"] == "UNKNOWN":
                k = (r["id"], r.get("config", "base"))
                tried[k] = max(tried.get(k, 0), r["limit"])
    bs = [b for b in model.branches(mode) if eval(filt, {}, dict(b, f=32 - b["t"] - b["s"] + b["c"]))]
    todo = [b for b in bs if model.branch_id(b) not in done
            and tried.get((model.branch_id(b), cfg), 0) < limit - 1]
    # easiest first: fewest free points, then larger t
    todo.sort(key=lambda b: (32 - b["t"] - b["s"] + b["c"], -b["t"], b["c"]))
    print("mode", mode, "branches", len(bs), "todo", len(todo), "limit", limit, "cfg", cfg, flush=True)
    cnt = {}
    with mp.Pool(nproc) as pool, open(OUT, "a", encoding="utf-8") as fo:
        for b, st, dt, pts, lim, rd in pool.imap_unordered(work, [(b, limit, red, deadline, lin, tight) for b in todo]):
            if st == "SKIPPED_DEADLINE":
                cnt[st] = cnt.get(st, 0) + 1
                continue
            rec = dict(id=model.branch_id(b), mode=mode, t=b["t"], s=b["s"], c=b["c"], U=b["U"], V=b["V"],
                       n=32, status=st, time=round(dt, 2), limit=round(lim, 1), workers=1, config=rd,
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
