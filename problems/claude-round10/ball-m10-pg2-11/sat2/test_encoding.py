# -*- coding: utf-8 -*-
"""
Differential test of the CP-SAT wiring of each pruning family, one constraint at a time.

For a branch b and a planted point set B (axis part = the branch masks, off-axis part
arbitrary), build the model with base=False (no blocking constraints), all 133 point
variables fixed to B, and ONE pruning constraint; the solver must answer FEASIBLE exactly
when an independent evaluation of that constraint on B (line weights from
model.IND_LINES, polynomial from prune.local_coeffs) says it holds.

  tables P / (L,u) / (M,v): planted sets built from a random table row (must be accepted),
                            from a random non-row profile and from random sets (compare).
  two (single off-axis Q) : random sets, both answers occur.
  lin                     : random sets of the right size (accepted), wrong size (rejected);
                            c = 0: pencil lines must all be 2-lines.
Finally a planted-solution style end-to-end check of the full pruned builder on n=33
controls with pruning OFF (the pruning is not valid for 33 points) to make sure the
pass-2 builder reproduces the round-1 base model.
"""
import sys, os, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import prune as PR
import model
from model import Q, F, NZ, P0, pt_L, pt_M, pt_off, POINTS, IND_LINES, normalise
from ortools.sat.python import cp_model
from test_lemma import line_coeff

rng = random.Random(7)
OFF = [p for p in POINTS if p[0] == 1 and p[1] != 0]


def axis_part(b):
    B = set()
    if b["c"]:
        B.add(P0)
    B |= {pt_L(u) for u in b["U"]} | {pt_M(v) for v in b["V"]}
    return B


def weight(B, nm):
    return len(IND_LINES[line_coeff(nm)] & B)


def feasible(b, B, **kw):
    m, x = PR.build_pruned(b, plant=B, base=False, **kw)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 1
    st = s.Solve(m)
    assert st in (cp_model.OPTIMAL, cp_model.FEASIBLE, cp_model.INFEASIBLE)
    return st != cp_model.INFEASIBLE


def table_pred(b, B, key):
    """independent evaluation of the table constraint 'key' on B."""
    t, s, c = b["t"], b["s"], b["c"]
    if key[0] == "P":
        D, S = P0, 21 - t
    elif key[0] == "L":
        D, S = pt_L(key[1]), 21 - t
    else:
        D, S = pt_M(key[1]), 21 - s
    e = {pos: weight(B, nm) - 2 for pos, nm in PR.pencil(D)}
    fin = [e[tau] for tau in F]
    if min(fin) < 0 or max(fin) > s - 2 or sum(fin) != S:
        return False
    if key[0] == "P" and fin[0] != s - 2:
        return False
    if not PR.local_ok(fin):
        return False
    v = sum(1 for pos in e if e[pos] > 0)                    # number of positive lines through D
    return 5 <= v <= 9


def plant_from_profile(b, key, row):
    """off-axis points realising excess 'row' on the lines of table 'key' (random positions)."""
    names, _ = PR.branch_tables(b)[key]
    B = axis_part(b)
    for nm, e in zip(names, row):
        onl = PR.LINE_PTS[nm]
        have = len(onl & B)
        cand = sorted(p for p in onl if p in set(OFF))
        k = e + 2 - have
        if k < 0 or k > len(cand):
            return None
        B |= set(rng.sample(cand, k))
    return B


def test_tables(b, per_key=6):
    tabs = PR.branch_tables(b)
    cnt = collections.Counter()
    f = 32 - b["t"] - b["s"] + b["c"]
    for key, (names, T) in tabs.items():
        fam = key[0]
        rows = T.tolist()
        rowset = {tuple(r) for r in rows}
        for _ in range(per_key):
            # positive: a table row
            row = rng.choice(rows)
            B = plant_from_profile(b, key, row)
            assert B is not None and len(B) == 32, (key, row, B and len(B))
            assert table_pred(b, B, key), (key, row)
            assert feasible(b, B, prune=(fam,), tab_keys=[key])
            cnt[fam + ":row accepted"] += 1
            # negative-ish: move one unit of excess between two lines
            r2 = list(row)
            i, j = rng.sample(range(len(r2)), 2)
            if r2[i] > 0:
                r2[i] -= 1; r2[j] += 1
                B2 = plant_from_profile(b, key, r2)
                if B2 is not None:
                    want = table_pred(b, B2, key)
                    assert want == (tuple(r2) in rowset)
                    assert feasible(b, B2, prune=(fam,), tab_keys=[key]) == want
                    cnt[fam + (":perturbed accepted" if want else ":perturbed rejected")] += 1
            # random off-axis set
            B3 = axis_part(b) | set(rng.sample(OFF, f))
            want = table_pred(b, B3, key)
            assert feasible(b, B3, prune=(fam,), tab_keys=[key]) == want
            cnt[fam + (":random accepted" if want else ":random rejected")] += 1
    return cnt


def two_pred(B, Qp):
    tw = sum(1 for _, nm in PR.pencil(Qp) if weight(B, nm) == 2)
    return (3 <= tw <= 7) if Qp in B else (tw >= 4)


def test_two(b, ntrial=60):
    cnt = collections.Counter()
    f = 32 - b["t"] - b["s"] + b["c"]
    for _ in range(ntrial):
        B = axis_part(b) | set(rng.sample(OFF, f))
        Qp = rng.choice(OFF) if rng.random() < 0.5 else rng.choice(sorted(B & set(OFF)))
        want = two_pred(B, Qp)
        assert feasible(b, B, prune=("two",), two_points=[Qp]) == want
        cnt["two:%s:%s" % ("inB" if Qp in B else "notInB", "accepted" if want else "rejected")] += 1
    return cnt


def lin_pred(b, B):
    t, s, c = b["t"], b["s"], b["c"]
    for u in F:
        if sum(weight(B, ("uv", u, v)) - 2 for v in F) != (21 - t if u in b["U"] else 10 - t):
            return False
    for v in F:
        if sum(weight(B, ("uv", u, v)) - 2 for u in F) != (21 - s if v in b["V"] else 10 - s):
            return False
    if c == 1:
        return sum(weight(B, ("pencil", lam)) - 2 for lam in NZ) == 23 - t - s
    return all(weight(B, ("pencil", lam)) == 2 for lam in NZ)


def test_lin(b, ntrial=10):
    cnt = collections.Counter()
    f = 32 - b["t"] - b["s"] + b["c"]
    for _ in range(ntrial):
        for size in (f, f + 1, f - 1):
            if b["c"] == 0 and size == f and rng.random() < 0.7:
                # two points on each pencil line: the only way to satisfy lin when c = 0
                B = axis_part(b)
                for lam in NZ:
                    B |= {pt_off(lam, z) for z in rng.sample(list(F), 2)}
            else:
                B = axis_part(b) | set(rng.sample(OFF, size))
            want = lin_pred(b, B)
            assert feasible(b, B, prune=("lin",)) == want
            cnt["lin:size%+d:%s" % (size - f, "accepted" if want else "rejected")] += 1
    return cnt


def test_n33_base():
    """pruning OFF: the pass-2 builder must reproduce round-1 positive controls (n = 33)."""
    out = []
    for bid in ("t10_s9_c1_U012345678_V01234567", "t8_s8_c1_U0123456_V0123456"):
        b = [x for x in model.branches("gpt") if model.branch_id(x) == bid][0]
        st, dt, pts = PR.solve_pruned(b, time_limit=120, workers=1, n=33, prune=())
        ok = pts is not None and model.check_blocking_set(pts, n_expected=33)[0]
        out.append((bid, st, round(dt, 1), ok))
        assert ok, out
    # the triangle X=0, Y=0, Z=0 planted, n = 33, pruning off: accepted; n = 32: rejected
    tri = {p for p in POINTS if p[0] == 0 or p[1] == 0 or p[2] == 0}
    b = dict(t=12, s=12, c=1, U=list(F), V=list(F))
    m, x = PR.build_pruned(b, n=33, prune=(), plant=tri)
    s = cp_model.CpSolver(); a = s.Solve(m)
    m, x = PR.build_pruned(b, n=32, prune=(), plant=tri)
    s2 = cp_model.CpSolver(); a2 = s2.Solve(m)
    assert a in (cp_model.OPTIMAL, cp_model.FEASIBLE) and a2 == cp_model.INFEASIBLE
    return out


if __name__ == "__main__":
    ids = ["t8_s7_c1_U0123457_V012346", "t7_s6_c1_U012345_V01234", "t6_s6_c0_U012345_V012345",
           "t6_s6_c1_U01234_V01235", "t9_s6_c1_U01234568_V01235"]
    allb = {model.branch_id(x): x for x in model.branches("gpt")}
    tot = collections.Counter()
    for bid in ids:
        b = allb[bid]
        c1 = test_tables(b, per_key=3)
        c2 = test_two(b)
        c3 = test_lin(b)
        print(bid, dict(c1), dict(c2), dict(c3), flush=True)
        tot.update(c1); tot.update(c2); tot.update(c3)
    print("TOTAL", dict(sorted(tot.items())))
    print("n=33 controls with pruning off:", test_n33_base())
    print("ALL ENCODING TESTS PASSED")
