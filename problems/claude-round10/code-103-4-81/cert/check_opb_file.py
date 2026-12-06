"""Parse an OPB file as text (does NOT import gen_opb.py) and check that its constraints are exactly the intended
families built from p2_model.make_spec (read-only import).
usage: python cert/check_opb_file.py FILE.opb M CLASS FAMILIES     (FAMILIES = subset of LFAB, or "min")
Exit code 0 and "OK" iff: header counts right; every constraint parses; the multiset of constraints equals
  base (card, origin, 155 plane upper bounds) + requested families, with nothing missing and nothing extra."""
import os, re, sys
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); os.chdir(ROOT)
import p2_model as P

path, m, ci, fam = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
fam = "" if fam == "min" else fam
g = P.g
cl = P.load_classes(m)
spec = P.make_spec(m, cl[ci]["points"], {"holeline": 1, "lbcut": 1})
S = set(spec["S"])
vname = {p: "x%d" % (25 * g.points[p][1] + 5 * g.points[p][2] + g.points[p][3] + 1)
         for p in range(g.n) if g.points[p][0] == 1}
aff = lambda ps: frozenset(vname[p] for p in ps if p not in P.HSET)
rS = lambda ps: sum(1 for p in ps if p in S)

# ---- parse
lines = open(path, encoding="ascii").read().splitlines()
hdr = re.fullmatch(r"\* #variable= (\d+) #constraint= (\d+) #equal= (\d+) intsize= \d+", lines[0])
assert hdr, "bad header"
cons = []
for ln in lines[1:]:
    if not ln.strip() or ln.startswith("*"):
        continue
    mm = re.fullmatch(r"((?:[+-]\d+ x\d+ ?)+)(>=|=) (-?\d+) ;", ln.strip())
    assert mm, "unparsable: " + ln[:80]
    terms = [(int(c), v) for c, v in re.findall(r"([+-]\d+) (x\d+)", mm.group(1))]
    assert len({v for _, v in terms}) == len(terms), "repeated variable"
    cons.append((terms, mm.group(2), int(mm.group(3))))
nvar = len({v for t, _, _ in cons for _, v in t})
assert int(hdr.group(2)) == len(cons) and int(hdr.group(3)) == sum(1 for c in cons if c[1] == "=")
assert int(hdr.group(1)) >= nvar


def norm(terms, rel, rhs):
    """x-only, unit coefficients: return (frozenset, '<=' | '=' | '>=', rhs) with + coefficients"""
    cs = {c for c, _ in terms}
    assert len(cs) == 1 and abs(next(iter(cs))) == 1
    s = frozenset(v for _, v in terms)
    if rel == "=":
        assert cs == {1}
        return (s, "=", rhs)
    return (s, ">=", rhs) if cs == {1} else (s, "<=", -rhs)


xvars = set(vname.values())
got = Counter(); zub = {}; zlb = {}; zsum = []
for terms, rel, rhs in cons:
    zs = [(c, v) for c, v in terms if v not in xvars]
    if not zs:
        got[norm(terms, rel, rhs)] += 1
        continue
    xs = [(c, v) for c, v in terms if v in xvars]
    if not xs:  # -z1 - ... - zk >= -1
        assert rel == ">=" and rhs == -1 and all(c == -1 for c, _ in zs)
        zsum.append(frozenset(v for _, v in zs))
        continue
    assert len(zs) == 1 and rel == ">="
    (cz, z), = zs
    if cz == -5:
        assert rhs == -5 and all(c == -1 for c, _ in xs); zub[z] = frozenset(v for _, v in xs)
    elif cz == 2:
        assert rhs == 2 and all(c == 1 for c, _ in xs); zlb[z] = frozenset(v for _, v in xs)
    else:
        raise AssertionError("unexpected z row")
assert zub == zlb, "cut B upper/lower rows do not pair up"
allz = [z for grp in zsum for z in grp]
assert len(allz) == len(set(allz)) and set(allz) == set(zub), "z variables not partitioned by sum rows"
got_groups = Counter(frozenset(zub[z] for z in grp) for grp in zsum)

# ---- expected from make_spec
exp = Counter()
exp[(frozenset(vname.values()), "=", 103 - m)] += 1
exp[(frozenset(vname[p] for p, v in spec["fixed"].items() if p not in P.HSET), "=", 0)] += 1
for h in range(g.n):
    if h == P.HIDX:
        continue
    hp = g.hyp_points[h]
    exp[(aff(hp), "<=", 22 - rS(hp))] += 1
    if "F" in fam and h in spec["plane_eq"]:
        exp[(aff(hp), "=", spec["plane_eq"][h] - rS(hp))] += 1
    if "A" in fam and h in spec["plane_lb"]:
        exp[(aff(hp), ">=", spec["plane_lb"][h] - rS(hp))] += 1
if "L" in fam:
    for l in P.LINES:
        if not all(p in P.HSET for p in l):
            exp[(aff(l), "<=", 5 - rS(l))] += 1
exp_groups = Counter(frozenset(aff(L) for L in grp) for grp in spec["hole_groups"]) if "B" in fam else Counter()
ok = got == exp and got_groups == exp_groups
print(("OK" if ok else "MISMATCH"), path, f"m={m} class={ci} fam={fam or 'min'} constraints={len(cons)} "
      f"x-rows={sum(got.values())} cutB-groups={sum(got_groups.values())} z={len(zub)}")
if not ok:
    print(" missing:", len(exp - got), " extra:", len(got - exp), " groups missing/extra:",
          len(exp_groups - got_groups), len(got_groups - exp_groups))
sys.exit(0 if ok else 1)
