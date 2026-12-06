"""Row-by-row comparison of cert/gen_opb.py (independent, coordinates only) with p2_model.make_spec (read-only import)
and with GPT's indep/indep_min.py (base rows).    usage: python cert/compare_spec.py M [first last]
For every class and every family (base, L, F, A, B) the set of rows must be identical:
  base: card rhs, origin, 155 plane upper bounds (affine set, 22 - r)          vs make_spec + indep_min rows.json
  L   : 750 affine lines (affine set, 5 - [inf point in S])                    vs p2 LINES with line_ub, H points substituted
  F   : planes with x = 22 - cap on affine part                                vs spec plane_eq (minus S points)
  A   : planes with x >= lb - r                                                vs spec plane_lb
  B   : groups {affine line sets} per plane, each line with (ub 5, lb 2), sum<=1 vs spec hole_groups
"""
import json, os, sys, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
os.chdir(ROOT)
import p2_model as P
import gen_opb as G

m = int(sys.argv[1])
cl = P.load_classes(m)
lo, hi = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(cl) - 1)
g = P.g
var_of = {p: G.var(g.points[p][1:]) for p in range(g.n) if g.points[p][0] == 1}
tmp = tempfile.mkdtemp()
bad = 0
stats = {}
for ci in range(lo, hi + 1):
    pts = cl[ci]["points"]
    rows, nvars = G.build(m, pts, set("LFAB"))
    spec = P.make_spec(m, pts, {"holeline": 1, "lbcut": 1})
    S = set(spec["S"])

    def affset(ps):
        return frozenset(var_of[p] for p in ps if p not in P.HSET)

    def rS(ps):
        return sum(1 for p in ps if p in S)

    mine = {k: set() for k in ("card", "origin", "plane_ub", "line_ub", "full_eq", "cutA", "cutB")}
    zrows = {}
    for kind, c, rel, rhs in rows:
        xs = frozenset(k for k in c if k <= 125)
        zs = [k for k in c if k > 125]
        if kind.startswith("cutB"):
            zrows.setdefault(kind, []).append((xs, tuple(zs), tuple(sorted(c.values())), rhs))
            continue
        assert all(v == 1 for v in c.values())
        mine[kind].add((xs, rel, rhs))
    # cut B: rebuild groups: group = set of line-sets sharing one sum row
    sums = zrows.get("cutB_sum", [])
    zline = {}
    for xs, zs, coefs, rhs in zrows.get("cutB_ub", []):
        assert coefs == (1, 1, 1, 1, 1, 5) and rhs == 5 and len(zs) == 1
        zline[zs[0]] = xs
    for xs, zs, coefs, rhs in zrows.get("cutB_lb", []):
        assert coefs == (1, 1, 1, 1, 1, 2) and rhs == 2 and zline[zs[0]] == xs
    for xs, zs, coefs, rhs in sums:
        assert rhs == 1 and not xs
        mine["cutB"].add(frozenset(zline[z] for z in zs))
    assert len(zline) == sum(len(s[1]) for s in sums) == nvars - 125

    theirs = {k: set() for k in mine}
    theirs["card"].add((frozenset(range(1, 126)), "=", 103 - sum(spec["fixed"][p] for p in P.HSET)))
    theirs["origin"] = {(frozenset(var_of[p] for p, v in spec["fixed"].items() if p not in P.HSET and v == 0), "=", 0)}
    assert all(v == 0 for p, v in spec["fixed"].items() if p not in P.HSET)
    for h in range(g.n):
        if h == P.HIDX:
            continue
        hp = g.hyp_points[h]
        theirs["plane_ub"].add((affset(hp), "<=", spec["ub"] - rS(hp)))
        if h in spec["plane_eq"]:
            theirs["full_eq"].add((affset(hp), "=", spec["plane_eq"][h] - rS(hp)))
        if h in spec["plane_lb"]:
            theirs["cutA"].add((affset(hp), ">=", spec["plane_lb"][h] - rS(hp)))
    for l in P.LINES:
        if all(p in P.HSET for p in l):
            assert rS(l) <= spec["line_ub"]
            continue
        theirs["line_ub"].add((affset(l), "<=", spec["line_ub"] - rS(l)))
    for grp in spec["hole_groups"]:
        theirs["cutB"].add(frozenset(affset(L) for L in grp))
    # base rows also against GPT's indep_min.py
    pre = os.path.join(tmp, f"c{ci}")
    subprocess.run([sys.executable, "-I", os.path.join(ROOT, "indep", "indep_min.py"), f"classes_m{m}.json", str(m), str(ci), pre],
                   check=True)
    ind = json.load(open(pre + ".rows.json"))
    ind_planes = {(frozenset(G.var(tuple(q)) for q in pl["points"]), "<=", pl["rhs"]) for pl in ind["planes"]}
    ok_ind = (ind_planes == mine["plane_ub"] and ind["card"] == 103 - m
              and [tuple(q) for q in ind["fixed_zero"]] == [(0, 0, 0)])
    diffs = [k for k in mine if mine[k] != theirs[k]]
    for k in mine:
        stats.setdefault(k, []).append(len(mine[k]))
    if diffs or not ok_ind:
        bad += 1
        print("MISMATCH class", ci, diffs, "indep_ok" if ok_ind else "INDEP MISMATCH")
summ = {k: (min(v), max(v)) for k, v in stats.items()}
print(f"m={m} classes {lo}..{hi}: {hi - lo + 1 - bad} identical in all families, {bad} mismatching; rows per family (min,max): {summ}")
