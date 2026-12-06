# -*- coding: utf-8 -*-
"""SCIP (pyscipopt, floating-point LP branch and cut, single thread) on a branch.
opts (comma list):
  base   round-1 base model only (same constraint list model.branch_constraints)
  two    + two-line indicators z_l (z_l=1 <=> |l∩B|=2) and, for every point Q,
           3 <= #2-lines through Q <= 7 if Q in B (H31), >= 4 if Q not in B (implied)
  tabP / tabL / tabM   + local tables as 'one row selected' (convex hull) constraints
SCIP 'infeasible' is a floating-point verdict, not a proof."""
import time
import model
import prune as PR
from pyscipopt import Model, quicksum


def scip_solve2(b, lim, opts="base", n=32, seed=0, fix_exc=None):
    opts = set(opts.split(","))
    t, s, c = b["t"], b["s"], b["c"]
    fixed, cards = model.branch_constraints(b, n=n)
    m = Model(); m.hideOutput()
    m.setParam("limits/time", lim)
    m.setParam("parallel/maxnthreads", 1); m.setParam("lp/threads", 1)
    if seed:
        m.setParam("randomization/randomseedshift", seed)
    from pyscipopt import SCIP_PARAMSETTING
    if "noheur" in opts:
        m.setHeuristics(SCIP_PARAMSETTING.OFF)
    if "aggsep" in opts:
        m.setSeparating(SCIP_PARAMSETTING.AGGRESSIVE)
    if "nosep" in opts:
        m.setSeparating(SCIP_PARAMSETTING.OFF)
    if "aggpre" in opts:
        m.setPresolve(SCIP_PARAMSETTING.AGGRESSIVE)
    x = {}
    cnt = {}                                   # line name -> (expr over free vars, const)
    for name, vs, lo, hi in cards:
        const = sum(fixed[v] for v in vs if v in fixed)
        free = [v for v in vs if v not in fixed]
        for v in free:
            if v not in x:
                x[v] = m.addVar(vtype="B", name="x%d" % v)
        e = quicksum(x[v] for v in free)
        if lo == hi:
            m.addCons(e == lo - const)
        else:
            m.addCons(e >= lo - const); m.addCons(e <= hi - const)
        cnt[tuple(name)] = (e, const)
    exc = {nm: cnt[nm][0] + cnt[nm][1] - 2 for nm in cnt if nm[0] != "total"}
    if fix_exc:                                # sub-branch: prescribed excess on some lines
        for nm, val in fix_exc.items():
            m.addCons(exc[tuple(nm)] == val)
    if "tight" in opts:                        # implied by base: lines through non-chosen axis points
        for nm in exc:
            if nm[0] == "uv":
                if nm[1] not in b["U"]:
                    m.addCons(exc[nm] <= 10 - t)
                if nm[2] not in b["V"]:
                    m.addCons(exc[nm] <= 10 - s)
    if "two" in opts:
        z = {}
        for nm, ex in exc.items():
            z[nm] = m.addVar(vtype="B", name="z" + "_".join(map(str, nm)))
            m.addCons(ex <= (s - 2) * (1 - z[nm]))
            m.addCons(ex >= 1 - z[nm])
            m.chgVarBranchPriority(z[nm], -1)
        for p in model.POINTS:
            lines = [nm for _, nm in PR.pencil(p) if nm in z]
            tw = quicksum(z[nm] for nm in lines)
            v = model.VAR[p]
            if v in fixed:
                if fixed[v] and len(lines) == 11:
                    m.addCons(tw >= 3); m.addCons(tw <= 7)
                elif fixed[v] and len(lines) == 10:      # P0 in B: L and M positive
                    m.addCons(tw >= 3); m.addCons(tw <= 7)
            else:
                m.addCons(tw >= 4 - x[v])
                m.addCons(tw <= 12 - 5 * x[v])
    if "mom" in opts:
        # implied by the base model: every pair of points of B is on exactly one line, so
        #   sum over the 133 lines of C(|l∩B|,2) = C(n,2).   One-hot count indicators per line.
        terms = []
        for nm, ex in exc.items():
            hi = s - 2
            if nm[0] == "uv":
                if nm[1] not in b["U"]:
                    hi = min(hi, 10 - t)
                if nm[2] not in b["V"]:
                    hi = min(hi, 10 - s)
            ind = [m.addVar(vtype="B", name="h%s_%d" % ("_".join(map(str, nm)), k)) for k in range(hi + 1)]
            for v_ in ind:
                m.chgVarBranchPriority(v_, -1)
            m.addCons(quicksum(ind) == 1)
            m.addCons(ex == quicksum(k * ind[k] for k in range(hi + 1)))
            terms.append(quicksum(((k + 2) * (k + 1) // 2) * ind[k] for k in range(hi + 1)))
        m.addCons(quicksum(terms) == n * (n - 1) // 2 - t * (t - 1) // 2 - s * (s - 1) // 2)
    want = {k[3] for k in opts if k.startswith("tab")}
    if want:
        for key, (names, T) in PR.branch_tables(b).items():
            if key[0] not in want:
                continue
            rows = T.tolist()
            y = [m.addVar(vtype="B", name="y%s_%d" % ("".join(map(str, key)), i)) for i in range(len(rows))]
            for yy in y:
                m.chgVarBranchPriority(yy, -2)
            m.addCons(quicksum(y) == 1)
            for j, nm in enumerate(names):
                m.addCons(exc[nm] == quicksum(rows[i][j] * y[i] for i in range(len(rows)) if rows[i][j]))
    t0 = time.time(); m.optimize(); dt = time.time() - t0
    st = m.getStatus()
    pts = None
    if m.getNSols() > 0:
        sol = m.getBestSol()
        on = {v for v in x if m.getSolVal(sol, x[v]) > 0.5} | {v for v, val in fixed.items() if val}
        pts = [p for p in model.POINTS if model.VAR[p] in on]
    return st, dt, pts, m.getNNodes()
