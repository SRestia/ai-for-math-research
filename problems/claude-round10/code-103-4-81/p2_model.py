"""Phase 2 model library for "K is a (103,22)-arc of PG(3,5) and K∩H = S" (H = {x0 = 0}, S an m-set of H).

A problem is described by a solver-independent "spec" (make_spec) and solved by one of three back ends:
  highs  : scipy.optimize.milp (HiGHS, single thread, floating-point LP based branch and bound)
  cpsat  : OR-tools CP-SAT (integer arithmetic)
  scip   : SCIP through pyscipopt (floating-point LP based)

Base model (same as phase 1 "extra"):  K∩H = S,  |K| = 103,  every plane <= 22,  every line <= 5,
  every plane != H through a cap-line of S (a line of H with cap = floor((m+7)/5) points of S) has exactly 22 points,
  affine origin (1,0,0,0) not in K   [translations fix H pointwise and are transitive on affine points].
  CP-SAT only: plane sizes not in {2,7,12,17} (Lemma 6.4(c) of KLR: an n-point plane has lines <= (7+n)/5).

Options (dict "opts"):
  minimal : 1 -> additionally plane sizes not in {3,8,13}.  ONLY valid for m = 18 and DEPENDS on the
            nonexistence results for m = 3, 8, 13.  CP-SAT: domain constraint.  MILP: big-M binaries (opts["milp_diseq"]=1)
            or nothing (then "minimal" only restricts the split vectors).
  pencil  : index (among the lines of H with exactly pencil_r points of S, default cap-1) of a line l* of H.
            The 5 affine planes through l* are P_i = {a.x = i}, i in F_5.  n_i = |K ∩ P_i| (including the r points on l*).
            Identity:  sum_i n_i = 103 + 5 r - m.
  sym     : 1 -> symmetry breaking by the group {x -> lam x + t} (order 500, fixes H pointwise), which acts on the
            indices i as AGL(1,5):  n_0 <= n_i (i=1..4),  n_1 <= n_i (i=2,3,4),  origin not in K.
            Soundness: translate so that the smallest n_i sits at i = 0; dilate about the origin (lies in P_0) so that the
            smallest of the rest sits at i = 1; then translate inside P_0 (t with a.t = 0, fixes every P_i) to move a hole
            of P_0 to the origin (P_0 has >= 3 affine holes because n_0 <= 22 and P_0 has 25 affine points + r <= 5 on l*).
  split   : list of 5 ints -> fixes (n_0..n_4) to that vector.  pencil_vectors() lists one lexicographically minimal
            representative per AGL(1,5)-orbit, so the subproblems together cover everything (and are consistent with sym).
"""
import itertools, json, time
import numpy as np
from pg import PG, normalize

g = PG(4)
HIDX = g.index[(1, 0, 0, 0)]
HPTS = sorted(g.hyp_points[HIDX])
ORIGIN = g.index[(1, 0, 0, 0)]
LINES = g.lines()
HSET = set(HPTS)
LINES_THROUGH = {p: [l for l in LINES if p in l] for p in range(g.n)}
BAD_BASE = (2, 7, 12, 17)
BAD_MIN = (3, 8, 13)


def load_classes(m):
    return json.load(open(f"classes_m{m}.json"))["classes"]


def cap_lines(m, cls):
    return cls["line_hist"].get(str((m + 7) // 5), 0)


_PG2 = None


def PG3():
    global _PG2
    if _PG2 is None:
        _PG2 = PG(3)
    return _PG2


def h_lines(S):
    out = []
    for a in PG3().points:
        r = sum(1 for p in S if sum(x * y for x, y in zip(a, g.points[p][1:])) % 5 == 0)
        out.append((a, r))
    return out


def pencil_planes(a):
    """plane indices P_0..P_4 through the line {x0 = 0, a.x = 0}; P_i = {a.x = i x0}"""
    return [g.index[normalize(((-i) % 5,) + tuple(a))] for i in range(5)]


def pencil_vectors(m, r, bad):
    """lex-min representatives of AGL(1,5)-orbits of (n_0..n_4): r <= n_i <= 22, n_i not in bad, sum = 103 + 5r - m"""
    tot = 103 + 5 * r - m
    vals = [v for v in range(r, 23) if v not in bad]
    seen = set(); out = []
    for v in itertools.product(vals, repeat=4):
        last = tot - sum(v)
        if last not in vals:
            continue
        w = v + (last,)
        orb = min(tuple(w[(lam * i + t) % 5] for i in range(5)) for lam in range(1, 5) for t in range(5))
        if orb not in seen:
            seen.add(orb); out.append(orb)
    return sorted(out)


def make_spec(m, pts, opts=None):
    opts = opts or {}
    cap = (m + 7) // 5
    S = {g.index[(0, *p)] for p in pts}
    assert len(S) == m
    fixed = {p: (1 if p in S else 0) for p in HPTS}
    fixed[ORIGIN] = 0
    bad = set(BAD_BASE)
    if opts.get("minimal"):
        assert m == 18, "minimality assumption is only valid for m = 18"
        bad |= set(BAD_MIN)
    plane_eq = {}
    plane_r = {}
    for h in range(g.n):
        if h == HIDX:
            continue
        r = sum(1 for p in S if g.inc[h, p])
        assert r <= cap
        plane_r[h] = r
        if r == cap:
            plane_eq[h] = 22
    # opts lbcut=1: plane lower bounds.  For a plane P != H meeting H in a line with r points of S, the 5 planes != H
    # through that line have point counts summing to 103 + 5r - m, each <= 22, so |K∩P| >= 15 - m + 5r (LP-implied).
    # 15 - m + 5r is = 2 mod 5 (m = 3 mod 5), i.e. one of the forbidden sizes 2, 7, 12, 17, so |K∩P| >= 16 - m + 5r;
    # under the minimality assumption 3, 8, 13 are forbidden too, which lifts the bound once more when it hits them.
    # These bounds are NOT implied by the LP relaxation (they use the forbidden sizes).
    plane_lb = {}
    if opts.get("lbcut"):
        for h, r in plane_r.items():
            lbv = 16 - m + 5 * r
            while lbv in bad:
                lbv += 1
            if lbv > 0 and h not in plane_eq:
                plane_lb[h] = lbv
    lin = []  # extra linear constraints: (dict point->coef, lo, hi)
    info = dict(m=m, cap=cap)
    if opts.get("eq21"):
        # chain split: the first eq21 lines of H with cap-1 points have all 5 affine planes through them equal to 21
        # (the "balanced" vector; for m = 13 and m = 18 the sum over such a pencil is 105).  This condition is invariant
        # under the group fixing H pointwise, so it can be combined with sym / split on a later pencil.
        assert 103 + 5 * (cap - 1) - m == 105
        cands = [a for a, r in h_lines(S) if r == cap - 1]
        assert opts["eq21"] <= len(cands)
        for a in cands[:opts["eq21"]]:
            for h in pencil_planes(a):
                assert plane_eq.get(h, 21) == 21
                plane_eq[h] = 21
        info["eq21_of"] = len(cands)
    if opts.get("pencil") is not None:
        pr = opts.get("pencil_r", cap - 1)
        cands = [a for a, r in h_lines(S) if r == pr]
        a = cands[opts["pencil"]]
        pl = pencil_planes(a)
        assert all(plane_r[h] == pr for h in pl)
        info.update(pencil_line=list(a), pencil_r=pr, pencil_planes=pl, pencil_candidates=len(cands))
        if opts.get("split") is not None:
            v = list(opts["split"])
            assert sum(v) == 103 + 5 * pr - m
            for h, n in zip(pl, v):
                assert plane_eq.get(h, n) == n
                plane_eq[h] = n
        elif opts.get("sym"):
            def diff(h1, h2):  # n_{h1} - n_{h2} <= 0
                c = {}
                for p in g.hyp_points[h1]:
                    c[p] = c.get(p, 0) + 1
                for p in g.hyp_points[h2]:
                    c[p] = c.get(p, 0) - 1
                return {p: v for p, v in c.items() if v}
            for i in range(1, 5):
                lin.append((diff(pl[0], pl[i]), -100, 0))
            for i in range(2, 5):
                lin.append((diff(pl[1], pl[i]), -100, 0))
    for h in list(plane_lb):
        if h in plane_eq:
            del plane_lb[h]
    # opts holeline=1: in a 22-point plane P every line has 0 or >= 2 points of K, and at most one line has 0
    # (proof: the 9 holes of P block every line because lines have <= 5 points; if a line M had exactly one K-point Q,
    #  the 5 other lines through Q would need 5 more holes: 5 + 5 > 9; two empty lines would need 11 holes).
    # Applied to every plane P fixed at 22 points (planes through a cap-line of H; also planes fixed at 22 by a split):
    # l = P ∩ H has 6 - r holes; each of the 5 affine lines L of P through a hole of l gets a binary z_L (1 = L empty):
    #   x(L) <= 5(1 - z_L),   x(L) >= 2(1 - z_L),   sum over all such L in P of z_L <= 1.
    # (x(L) counts the 5 affine points only; the 6th point of L is a hole.  Lines of P through a point of S are not
    #  given a z: they contain a K-point, so they just have >= 2 points, which the other constraints already imply
    #  when r = cap.)
    hole_groups = []
    if opts.get("holeline"):
        Sset = set(S)
        for h, v in plane_eq.items():
            if v != 22:
                continue
            on_H = [p for p in g.hyp_points[h] if p in HSET]
            holes = [p for p in on_H if p not in Sset]
            assert len(on_H) == 6
            grp = []
            for hp in holes:
                for l in LINES_THROUGH[hp]:
                    if all(g.inc[h, p] for p in l) and not all(p in HSET for p in l):
                        grp.append([p for p in l if p != hp])
            assert len(grp) == 5 * len(holes) and all(len(L) == 5 for L in grp)
            if grp:
                hole_groups.append(grp)
    ub, line_ub = 22, 5
    if opts.get("control"):
        # POSITIVE CONTROL of the pipeline only (not part of any proof): planes <= 23, nothing else -> feasible quickly
        ub, line_ub, plane_eq, plane_lb, bad, lin, hole_groups = 23, 6, {}, {}, set(), [], []
    return dict(S=sorted(S), fixed=fixed, plane_eq=plane_eq, plane_lb=plane_lb, bad=sorted(bad), lin=lin, info=info,
                opts=opts, ub=ub, line_ub=line_ub, hole_groups=hole_groups)


def check_solution(spec, sol):
    K = set(sol)
    cnt = [len(K & set(g.hyp_points[h])) for h in range(g.n)]
    lmax = max(len(K & set(l)) for l in LINES)
    ok = (len(K) == 103 and max(cnt) <= spec["ub"] and K & set(HPTS) == set(spec["S"]))
    return dict(size=len(K), max_plane=max(cnt), max_line=lmax, H_count=cnt[HIDX], is_arc=bool(ok),
                spectrum={str(k): cnt.count(k) for k in sorted(set(cnt))})


# ---------------------------------------------------------------- back ends
_PLANES_OF = None


def _planes_of_lines():
    global _PLANES_OF
    if _PLANES_OF is None:
        inc = g.inc.astype(np.int64)
        _PLANES_OF = [[int(h) for h in np.flatnonzero(inc[:, list(l)].sum(axis=1) == 6)] for l in LINES]
        assert all(len(v) == 6 for v in _PLANES_OF)
    return _PLANES_OF


def solve_cpsat(spec, tl, workers=1, seed=None):
    from ortools.sat.python import cp_model
    import ortools
    md = cp_model.CpModel()
    x = [md.NewBoolVar(f"x{i}") for i in range(g.n)]
    for p, v in spec["fixed"].items():
        md.Add(x[p] == v)
    md.Add(sum(x) == 103)
    allowed = [v for v in range(0, spec["ub"] + 1) if v not in spec["bad"]]
    dom = cp_model.Domain.FromValues(allowed)
    for h in range(g.n):
        if h == HIDX:
            continue
        e = sum(x[p] for p in g.hyp_points[h])
        if h in spec["plane_eq"]:
            md.Add(e == spec["plane_eq"][h])
        else:
            md.AddLinearExpressionInDomain(e, dom)
            if h in spec["plane_lb"]:
                md.Add(e >= spec["plane_lb"][h])
    for l in LINES:
        md.Add(sum(x[p] for p in l) <= spec["line_ub"])
    for c, lo, hi in spec["lin"]:
        e = sum(v * x[p] for p, v in c.items())
        md.Add(e <= hi)
    if spec["opts"].get("genline"):
        # General form of the 22-plane lemma (CP-SAT only): for a line M in a plane P with n points, if M has a K-point Q
        # then the 6 - x(M) holes on M plus one hole on each of the 5 other lines of P through Q are <= 31 - n holes,
        # so  x(M) = 0  or  x(M) >= n - 20.   With w_M = 1 only if M is empty:   x(P) - x(M) - 2 w_M <= 20.
        PLANES_OF = _planes_of_lines()
        for li, l in enumerate(LINES):
            if all(p in HSET for p in l):
                r = sum(spec["fixed"][p] for p in l)
                if r >= 1:
                    for h in PLANES_OF[li]:
                        if h != HIDX:
                            md.Add(sum(x[p] for p in g.hyp_points[h]) <= 20 + r)
                continue
            w = md.NewBoolVar(f"w{li}")
            md.Add(sum(x[p] for p in l) + 6 * w <= 6)
            for h in PLANES_OF[li]:
                md.Add(sum(x[p] for p in g.hyp_points[h] if p not in l) - 2 * w <= 20)
    for gi, grp in enumerate(spec["hole_groups"]):
        zs = []
        for li, L in enumerate(grp):
            z = md.NewBoolVar(f"z{gi}_{li}")
            zs.append(z)
            e = sum(x[p] for p in L)
            md.Add(e + 5 * z <= 5)
            md.Add(e + 2 * z >= 2)
        md.Add(sum(zs) <= 1)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_workers = workers
    if seed is not None:
        s.parameters.random_seed = seed
    t = time.time()
    st = s.Solve(md)
    dt = time.time() - t
    name = s.StatusName(st)
    sol = [i for i in range(g.n) if s.Value(x[i])] if st in (cp_model.OPTIMAL, cp_model.FEASIBLE) else None
    status = "FEASIBLE" if sol is not None else ("INFEASIBLE" if st == cp_model.INFEASIBLE else "TIMEOUT")
    return dict(status=status, raw_status=name, seconds=round(dt, 1), solution=sol,
                solver=f"cpsat-{ortools.__version__}", workers=workers, conflicts=s.NumConflicts())


def _matrices(spec):
    lb = np.zeros(g.n); ub = np.ones(g.n)
    for p, v in spec["fixed"].items():
        lb[p] = ub[p] = float(v)
    rows = [np.ones(g.n)]; lo = [103.0]; hi = [103.0]
    for h in range(g.n):
        if h == HIDX:
            continue
        rows.append(g.inc[h].astype(float))
        if h in spec["plane_eq"]:
            lo.append(float(spec["plane_eq"][h])); hi.append(float(spec["plane_eq"][h]))
        else:
            lo.append(float(spec["plane_lb"].get(h, -np.inf))); hi.append(float(spec["ub"]))
    for l in LINES:
        row = np.zeros(g.n); row[list(l)] = 1.0
        rows.append(row); lo.append(-np.inf); hi.append(float(spec["line_ub"]))
    for c, a, b in spec["lin"]:
        row = np.zeros(g.n)
        for p, v in c.items():
            row[p] = v
        rows.append(row); lo.append(-np.inf); hi.append(float(b))
    A = np.array(rows); lo = np.array(lo); hi = np.array(hi)
    nz = sum(len(grp) for grp in spec["hole_groups"])
    if nz:
        ex = []; elo = []; ehi = []
        k = g.n
        for grp in spec["hole_groups"]:
            k0 = k
            for L in grp:
                r1 = np.zeros(g.n + nz); r1[L] = 1.0; r1[k] = 5.0
                ex.append(r1); elo.append(-np.inf); ehi.append(5.0)
                r2 = np.zeros(g.n + nz); r2[L] = 1.0; r2[k] = 2.0
                ex.append(r2); elo.append(2.0); ehi.append(np.inf)
                k += 1
            r3 = np.zeros(g.n + nz); r3[k0:k] = 1.0
            ex.append(r3); elo.append(-np.inf); ehi.append(1.0)
        A = np.vstack([np.hstack([A, np.zeros((A.shape[0], nz))]), np.array(ex)])
        lo = np.concatenate([lo, elo]); hi = np.concatenate([hi, ehi])
        lb = np.concatenate([lb, np.zeros(nz)]); ub = np.concatenate([ub, np.ones(nz)])
    return A, lo, hi, lb, ub


def _add_nvars(spec, A, lo, hi, lb, ub):
    """opts nvars=1: one integer column n_h = |K ∩ plane h| for every plane without a fixed count, so that LP based
    solvers can branch on plane counts.  Returns the enlarged system and the list of plane indices."""
    hs = [h for h in range(g.n) if h != HIDX and h not in spec["plane_eq"]]
    k = len(hs)
    A2 = np.zeros((A.shape[0] + k, A.shape[1] + k))
    A2[:A.shape[0], :A.shape[1]] = A
    for j, h in enumerate(hs):
        A2[A.shape[0] + j, :g.n] = g.inc[h]
        A2[A.shape[0] + j, A.shape[1] + j] = -1.0
    return (A2, np.concatenate([lo, np.zeros(k)]), np.concatenate([hi, np.zeros(k)]),
            np.concatenate([lb, np.zeros(k)]), np.concatenate([ub, np.full(k, 22.0)]), hs)


def _diseq_planes(spec):
    """(plane, forbidden value) pairs for the big-M formulation of 'plane size != v' in MILP back ends"""
    out = []
    for h in range(g.n):
        if h == HIDX or h in spec["plane_eq"]:
            continue
        for v in spec["bad"]:
            out.append((h, v))
    return out


def solve_highs(spec, tl):
    from scipy.optimize import milp, LinearConstraint, Bounds
    import scipy
    A, lo, hi, lb, ub = _matrices(spec)
    nx = g.n
    integrality = np.ones(A.shape[1])
    if spec["opts"].get("nvars"):
        A, lo, hi, lb, ub, hs = _add_nvars(spec, A, lo, hi, lb, ub)
        integrality = np.ones(A.shape[1])
    if spec["opts"].get("milp_diseq"):
        dq = _diseq_planes(spec)
        nz = len(dq)
        nc = A.shape[1]
        A = np.hstack([A, np.zeros((A.shape[0], nz))])
        extra = []; elo = []; ehi = []
        for k, (h, v) in enumerate(dq):
            # z=1: n <= v-1 ; z=0: n >= v+1      n - (v+1) + 23 z >= 0 ;  n - (v-1) - 23 (1-z) <= 0
            r1 = np.zeros(nc + nz); r1[:nx] = g.inc[h]; r1[nc + k] = 23.0
            extra.append(r1); elo.append(v + 1.0); ehi.append(np.inf)
            r2 = np.zeros(nc + nz); r2[:nx] = g.inc[h]; r2[nc + k] = 23.0
            extra.append(r2); elo.append(-np.inf); ehi.append(v - 1.0 + 23.0)
        A = np.vstack([A, np.array(extra)]); lo = np.concatenate([lo, elo]); hi = np.concatenate([hi, ehi])
        lb = np.concatenate([lb, np.zeros(nz)]); ub = np.concatenate([ub, np.ones(nz)])
    n = A.shape[1]
    t = time.time()
    r = milp(np.zeros(n), constraints=[LinearConstraint(A, lo, hi)], integrality=np.ones(n), bounds=Bounds(lb, ub),
             options=dict(time_limit=tl))
    dt = time.time() - t
    sol = None
    if r.status == 0 and r.x is not None:
        sol = [i for i in range(nx) if r.x[i] > 0.5]
    status = "FEASIBLE" if sol is not None else ("INFEASIBLE" if r.status == 2 else "TIMEOUT")
    return dict(status=status, raw_status=f"{r.status}: {r.message}", seconds=round(dt, 1), solution=sol,
                solver=f"highs-scipy-{scipy.__version__}", workers=1)


def solve_scip(spec, tl, seed=None):
    import pyscipopt
    from pyscipopt import Model, quicksum
    A, lo, hi, lb, ub = _matrices(spec)
    nvars = spec["opts"].get("nvars")
    if nvars:
        A, lo, hi, lb, ub, hs = _add_nvars(spec, A, lo, hi, lb, ub)
    md = Model()
    md.hideOutput()
    nb = g.n + sum(len(grp) for grp in spec["hole_groups"])
    x = [md.addVar(vtype="B", lb=float(lb[i]), ub=float(ub[i]), name=f"x{i}") for i in range(nb)]
    for j in range(nb, A.shape[1]):
        v = md.addVar(vtype="I", lb=float(lb[j]), ub=float(ub[j]), name=f"n{j}")
        x.append(v)
        if nvars == 2:  # branch on plane counts first
            md.chgVarBranchPriority(v, 10)
    for k in range(A.shape[0]):
        nzs = np.flatnonzero(A[k])
        e = quicksum(float(A[k, j]) * x[j] for j in nzs)
        if lo[k] == hi[k]:
            md.addCons(e == float(hi[k]))
        else:
            if np.isfinite(hi[k]):
                md.addCons(e <= float(hi[k]))
            if np.isfinite(lo[k]):
                md.addCons(e >= float(lo[k]))
    md.setParam("limits/time", float(tl))
    md.setParam("lp/threads", 1)
    if seed is not None:
        md.setParam("randomization/randomseedshift", int(seed))
    t = time.time()
    md.optimize()
    dt = time.time() - t
    st = md.getStatus()
    sol = None
    if md.getNSols() > 0:
        s = md.getBestSol()
        sol = [i for i in range(g.n) if md.getSolVal(s, x[i]) > 0.5]
    status = "FEASIBLE" if sol is not None else ("INFEASIBLE" if st == "infeasible" else "TIMEOUT")
    return dict(status=status, raw_status=st, seconds=round(dt, 1), solution=sol,
                solver=f"scip-{md.version()}-pyscipopt-{pyscipopt.__version__}", workers=1, nodes=int(md.getNNodes()))


def solve(spec, solver, tl, workers=1, seed=None):
    if solver == "cpsat":
        r = solve_cpsat(spec, tl, workers, seed)
    elif solver == "highs":
        r = solve_highs(spec, tl)
    elif solver == "scip":
        r = solve_scip(spec, tl, seed)
    else:
        raise ValueError(solver)
    if r["solution"] is not None:
        r["check"] = check_solution(spec, r["solution"])
        if not r["check"]["is_arc"]:
            r["status"] = "BAD_SOLUTION"
    return r


if __name__ == "__main__":
    # self-test of the pencil machinery
    for m in (13, 18):
        cl = load_classes(m)
        cap = (m + 7) // 5
        for bad in (BAD_BASE, BAD_BASE + BAD_MIN):
            print(m, "bad", bad, "vectors r=cap-1:", pencil_vectors(m, cap - 1, bad))
        S = {g.index[(0, *p)] for p in cl[0]["points"]}
        hl = h_lines(S)
        import collections
        print(" class 0 line hist", collections.Counter(r for a, r in hl), cl[0]["line_hist"])
        a = [a for a, r in hl if r == cap - 1][0]
        pl = pencil_planes(a)
        # the 5 planes + H are exactly the 6 planes through the line; planes partition the affine points
        aff = [p for p in range(g.n) if p not in set(HPTS)]
        cover = collections.Counter(h for p in aff for h in pl if g.inc[h, p])
        assert sorted(cover.values()) == [25] * 5, cover
        for i, h in enumerate(pl):
            for p in g.hyp_points[h]:
                pt = g.points[p]
                if pt[0] == 1:
                    assert sum(x * y for x, y in zip(a, pt[1:])) % 5 == i
        print(" pencil ok", a, pl)


def n_pencil_lines(m, pts, r=None):
    """number of lines of H with exactly r (default cap-1) points of S"""
    S = {g.index[(0, *p)] for p in pts}
    r = (m + 7) // 5 - 1 if r is None else r
    return sum(1 for a, rr in h_lines(S) if rr == r)


def chain_tasks(m, pts, bad):
    """Chain split over all t lines of H with cap-1 points: for j = 0..t-1 and every non-balanced vector v:
    'pencils 0..j-1 balanced (all 21), pencil j has vector v';  finally 'all t pencils balanced'.
    Returns list of (label, opts-update).  Together the sub-cases cover everything (up to the symmetry used by split)."""
    cap = (m + 7) // 5
    t = n_pencil_lines(m, pts)
    vecs = [v for v in pencil_vectors(m, cap - 1, bad) if v != (21,) * 5]
    out = []
    for j in range(t):
        for v in vecs:
            o = dict(pencil=j, split=list(v))
            if j:
                o["eq21"] = j
            out.append((f"j{j}:" + "-".join(map(str, v)), o))
    out.append(("balanced", dict(eq21=t) if t else {}))
    return out
