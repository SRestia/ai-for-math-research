"""Row-by-row comparison of the independently written minimal model (indep_min.py, written by GPT, no project imports)
with the plane rows that p2_model.py feeds to the solvers.   usage: python indep/compare.py M [first last]
For every class: run indep_min.py, load its rows.json, and check that
  { (affine point set of plane, 22 - |S ∩ plane|) : plane != H }   is the same set of 155 rows in both generators,
  the cardinality right-hand side is 103 - m, and the origin is the only fixed affine point."""
import json, os, subprocess, sys, hashlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import p2_model as P

m = int(sys.argv[1])
cl = P.load_classes(m)
lo, hi = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, len(cl) - 1)
here = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(here, "out"); os.makedirs(out, exist_ok=True)
g = P.g
bad = 0
digest = []
for ci in range(lo, hi + 1):
    pre = os.path.join(out, f"m{m}_c{ci}")
    subprocess.run([sys.executable, "-I", os.path.join(here, "indep_min.py"), f"classes_m{m}.json", str(m), str(ci), pre],
                   check=True, cwd=os.path.dirname(here))
    rows = json.load(open(pre + ".rows.json"))
    spec = P.make_spec(m, cl[ci]["points"], {})
    S = set(spec["S"])
    mine = set()
    for h in range(g.n):
        if h == P.HIDX:
            continue
        aff = frozenset(tuple(g.points[p][1:]) for p in g.hyp_points[h] if p not in P.HSET)
        assert all(g.points[p][0] == 1 for p in g.hyp_points[h] if p not in P.HSET)
        r = sum(1 for p in g.hyp_points[h] if p in S)
        mine.add((aff, 22 - r))
    theirs = set((frozenset(tuple(q) for q in pl["points"]), pl["rhs"]) for pl in rows["planes"])
    fixed_aff = sorted(tuple(g.points[p][1:]) for p, v in spec["fixed"].items() if p not in P.HSET)
    ok = (len(mine) == 155 and len(rows["planes"]) == 155 and mine == theirs and rows["card"] == 103 - m
          and [tuple(q) for q in rows["fixed_zero"]] == [(0, 0, 0)] == fixed_aff
          and all(len(a) == 25 for a, _ in theirs))
    if not ok:
        bad += 1
        print("MISMATCH class", ci, len(mine), len(theirs), len(mine & theirs))
    digest.append(hashlib.sha256(open(pre + ".lp", "rb").read()).hexdigest())
print(f"m={m} classes {lo}..{hi}: {hi - lo + 1 - bad} identical, {bad} mismatching")
json.dump(dict(m=m, lp_sha256=digest, first=lo), open(os.path.join(out, f"m{m}_lp_sha256.json"), "w"))
