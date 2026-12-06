# -*- coding: utf-8 -*-
"""Positive and negative controls (CP-SAT side).  Writes controls.jsonl."""
import json, time, model
out = open("controls.jsonl", "a", encoding="utf-8")
def rec(**k):
    k["ts"] = time.strftime("%H:%M:%S"); out.write(json.dumps(k) + "\n"); out.flush(); print(k, flush=True)

F = range(11)
# ---- P1: triangle, n = 33, t = s = 12 (three sides X=0, Y=0, third found by solver)
b = dict(t=12, s=12, c=1, U=list(F), V=list(F))
st, dt, pts = model.solve_cpsat(b, time_limit=60, workers=1, n=33)
ok, sizes = model.check_blocking_set(pts, n_expected=33) if pts else (None, None)
rec(control="P1_triangle_n33_search", status=st, time=round(dt, 2), independent_check=ok,
    max_line=max(sizes.values()) if sizes else None)

# ---- P2: planted triangle X=0, Y=0, Z=0 as a fixed assignment (n=33): model must accept
tri = [p for p in model.POINTS if p[0] == 0 or p[1] == 0 or p[2] == 0]
assert len(tri) == 33 and model.check_blocking_set(tri, 33)[0]
st, dt, pts = model.solve_cpsat(b, time_limit=60, workers=1, n=33, plant=tri)
rec(control="P2_planted_triangle_n33", status=st, time=round(dt, 2))
# planted triangle with n=32 demanded must be rejected
st, dt, pts = model.solve_cpsat(b, time_limit=60, workers=1, n=32, plant=tri)
rec(control="P2b_planted_triangle_but_n32", status=st, time=round(dt, 2))
# planted triangle minus one vertex-free point: 32 points, some line has 1 point -> reject
tri32 = [p for p in tri if p != (1, 1, 0)]
st, dt, pts = model.solve_cpsat(dict(t=12, s=12, c=1, U=list(F), V=list(F)), time_limit=60, workers=1, n=32, plant=tri32)
rec(control="P2c_planted_triangle_minus_point_n32", status=st, time=round(dt, 2),
    checker_says=model.check_blocking_set(tri32, 32)[0])

# ---- P3: realistic branches (t=10,s=9 and t=8,s=8 masks of the 210 list) with n raised
# until the solver finds a set; every find is verified by the independent checker,
# including "L has exactly t, all other lines <= s".
for bid in ("t10_s9_c1_U012345678_V01234567", "t8_s8_c1_U0123456_V0123456", "t6_s6_c1_U01234_V01234"):
    b = [x for x in model.branches("gpt") if model.branch_id(x) == bid][0]
    for n in range(33, 45):
        st, dt, pts = model.solve_cpsat(b, time_limit=30, workers=1, n=n)
        ok = None; mx = None
        if pts:
            ok, sizes = model.check_blocking_set(pts, n_expected=n)
            srt = sorted(sizes.values())
            mx = srt[-2:]
            ok = ok and sizes[(1, 0, 0)] == b["t"] and sizes[(0, 1, 0)] == b["s"] and srt[-2] <= b["s"]
        rec(control="P3_raise_n", branch=bid, n=n, status=st, time=round(dt, 2), independent_check=ok, two_longest=mx,
            points=pts if pts else None)
        if pts:
            break

# ---- N1: negative control on a branch proved INFEASIBLE: drop one line constraint
bid = "t10_s10_c1_U012345678_V012345678"
b = [x for x in model.branches("weak") if model.branch_id(x) == bid][0]
st0, dt0, _ = model.solve_cpsat(b, time_limit=120, workers=1)
rec(control="N1_baseline", branch=bid, status=st0, time=round(dt0, 2))
for dl in [("uv", 9, 9), ("uv", 0, 0), ("uv", 9, 0), ("pencil", 1), ("uv", 10, 10), ("uv", 3, 5)]:
    st, dt, pts = model.solve_cpsat(b, time_limit=120, workers=1, drop_line=dl)
    viol = None
    if pts:
        ok, sizes = model.check_blocking_set(pts, n_expected=32)
        # which lines violate the full constraint set (>=2, and <= s except L)
        viol = [list(co) for co, v in sizes.items() if v < 2 or (co != (1, 0, 0) and v > b["s"])]
    rec(control="N1_drop_line", branch=bid, dropped=list(dl), status=st, time=round(dt, 2), violated_lines=viol)
