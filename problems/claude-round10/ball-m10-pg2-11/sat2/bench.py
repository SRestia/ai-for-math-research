# -*- coding: utf-8 -*-
"""config benchmark on round-1 UNSAT branches.  usage: python bench.py LIMIT OUT id cfg [id cfg ...]
cfg: cpsat:<prune list or none>[:w<workers>][:lin<k>]  |  scip:<opts>   (opts for scip2.scip_solve2)"""
import sys, json, time, os, multiprocessing as mp
import prune as PR
import model


def work(a):
    bid, cfg, limit = a
    b = [x for x in model.branches("gpt") if model.branch_id(x) == bid][0]
    parts = cfg.split(":")
    if parts[0] == "cpsat":
        prune = tuple(x for x in parts[1].split(",") if x and x != "none")
        workers, params = 1, {}
        for p in parts[2:]:
            if p.startswith("w"):
                workers = int(p[1:])
            elif p.startswith("lin"):
                params["linearization_level"] = int(p[3:])
            elif p.startswith("sym"):
                params["symmetry_level"] = int(p[3:])
        st, dt, pts = PR.solve_pruned(b, time_limit=limit, workers=workers, prune=prune, params=params)
    else:
        import scip2
        st, dt, pts, nodes = scip2.scip_solve2(b, limit, opts=parts[1])
    return dict(id=bid, cfg=cfg, status=st, time=round(dt, 1), limit=limit, sol=pts is not None,
                ts=time.strftime("%H:%M:%S"))


if __name__ == "__main__":
    limit, out = float(sys.argv[1]), sys.argv[2]
    jobs = [(sys.argv[i], sys.argv[i + 1], limit) for i in range(3, len(sys.argv), 2)]
    assert len(jobs) <= 8
    with mp.Pool(len(jobs)) as pool, open(out, "a") as fo:
        for r in pool.imap_unordered(work, jobs):
            fo.write(json.dumps(r) + "\n"); fo.flush()
            print(r, flush=True)
