# -*- coding: utf-8 -*-
"""experiment: split a branch by the rows of the local table at P0 (c=1) and solve every
sub-branch (base model + prescribed pencil counts).  usage: python split_test.py ID SOLVER LIMIT NPROC"""
import sys, json, time, multiprocessing as mp
import prune as PR, model


def work(a):
    bid, solver, lim, i, row = a
    b = [x for x in model.branches("gpt") if model.branch_id(x) == bid][0]
    fix = {("pencil", lam): row[lam - 1] for lam in model.NZ}
    if solver == "scip":
        import scip2
        st, dt, pts, nodes = scip2.scip_solve2(b, lim, opts="base", fix_exc=fix)
        st = {"infeasible": "INFEASIBLE"}.get(st, st)
    else:
        st, dt, pts = PR.solve_pruned(b, time_limit=lim, prune=tuple(solver.split("+")[1:]), fix_exc=fix)
    return i, row, st, dt, pts


if __name__ == "__main__":
    bid, solver, lim, nproc = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
    b = [x for x in model.branches("gpt") if model.branch_id(x) == bid][0]
    rows = PR.branch_tables(b)[("P",)][1].tolist()
    t0 = time.time(); tot = 0; cnt = {}
    with mp.Pool(nproc) as pool:
        for i, row, st, dt, pts in pool.imap_unordered(work, [(bid, solver, lim, i, r) for i, r in enumerate(rows)]):
            tot += dt; cnt[st] = cnt.get(st, 0) + 1
            print(i, row, st, round(dt, 1), flush=True)
            assert pts is None, pts
    print("SUMMARY", bid, solver, "rows", len(rows), cnt, "cpu %.1f wall %.1f" % (tot, time.time() - t0), flush=True)
