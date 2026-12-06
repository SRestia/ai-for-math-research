#!/usr/bin/env python3
"""Independent OPB generator for "K is a (103,22)-arc of PG(3,5) with K ∩ H = S" (H = {x0 = 0}).

Written for the certificate pilot (cert/), standard library only; it does NOT import pg.py / p2_model.py.
Points of PG(3,5) are vectors of F_5^4 with first nonzero coordinate 1.  Affine points (1,a,b,c) carry the
0/1 variables x{25a+5b+c+1} (same numbering as indep/indep_min.py); points of H are fixed by S and not variables.

Constraint families (letters for --fam):
  base (always): sum of all 125 x = 103 - m;  x(origin) = 0;  every plane P != H: x(P ∖ H) <= 22 - |S ∩ P|
  L : every line not inside H:  x(5 affine points) <= 5 - [its point at infinity is in S]
  F : every plane P != H through a line of H with cap = (m+7)//5 points of S:  x(P ∖ H) = 22 - cap
  A : (cut A) every plane P != H not in F with r = |S ∩ P|, lb = 16 - m + 5r > 0 (bumped past {2,7,12,17}):
      x(P ∖ H) >= lb - r
  B : (cut B) for every plane P of family F: each affine line L of P through a hole h of P ∩ H gets a fresh
      variable z (z = 1 means L has no K-point):  x(L) + 5 z <= 5,  x(L) + 2 z >= 2;  per plane  sum z <= 1.
Also writes <out>.rows.json with all rows in a solver-neutral form (used by compare_spec.py).
"""
import argparse, hashlib, json
from itertools import product

Q = 5
BAD = (2, 7, 12, 17)


def reps(dim):
    return [v for v in product(range(Q), repeat=dim) if next((t for t in v if t), 0) == 1]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) % Q


def norm(v):
    v = [t % Q for t in v]
    lead = next(t for t in v if t)
    inv = pow(lead, Q - 2, Q)
    return tuple(inv * t % Q for t in v)


def var(p):  # p = affine triple
    a, b, c = p
    return 25 * a + 5 * b + c + 1


def build(m, S_pts, fams, ub=22):
    PTS = reps(4)
    assert len(PTS) == 156
    H = (1, 0, 0, 0)
    S = {(0,) + tuple(p) for p in S_pts}
    assert len(S) == m and all(s in PTS for s in S)
    cap = (m + 7) // 5
    planes = [P for P in PTS if P != H]
    on = {P: [p for p in PTS if dot(P, p) == 0] for P in PTS}
    # lines: span of two points
    lines = set()
    for i, a in enumerate(PTS):
        for b in PTS[i + 1:]:
            lines.add(frozenset(norm([x + t * y for x, y in zip(a, b)]) for t in range(Q)) | {b})
    lines = sorted(lines, key=sorted)
    assert len(lines) == 806 and all(len(l) == 6 for l in lines)
    aff = lambda pts: sorted(p[1:] for p in pts if p[0] == 1)
    rows = []  # (kind, {var: coef}, rel, rhs)

    def lin(kind, coefs, rel, rhs):
        rows.append((kind, coefs, rel, rhs))

    lin("card", {var(p[1:]): 1 for p in PTS if p[0] == 1}, "=", 103 - m)
    lin("origin", {var((0, 0, 0)): 1}, "=", 0)
    r_of = {}
    for P in planes:
        r = len(S & set(on[P]))
        assert r <= cap
        r_of[P] = r
        lin("plane_ub", {var(p): 1 for p in aff(on[P])}, "<=", ub - r)
    full = [P for P in planes if r_of[P] == cap]
    if "L" in fams:
        for l in lines:
            if all(p[0] == 0 for p in l):
                assert len(S & l) <= 5
                continue
            (inf,) = [p for p in l if p[0] == 0]
            lin("line_ub", {var(p): 1 for p in aff(l)}, "<=", 5 - (inf in S))
    if "F" in fams:
        for P in full:
            lin("full_eq", {var(p): 1 for p in aff(on[P])}, "=", 22 - cap)
    if "A" in fams:
        for P in planes:
            if P in full:
                continue
            r = r_of[P]
            lb = 16 - m + 5 * r
            while lb in BAD:
                lb += 1
            if lb > 0:
                lin("cutA", {var(p): 1 for p in aff(on[P])}, ">=", lb - r)
    nz = 0
    if "B" in fams:
        for P in full:
            Pset = set(on[P])
            holes = [p for p in Pset if p[0] == 0 and p not in S]
            zs = []
            for h in holes:
                for l in lines:
                    if h in l and l <= Pset and any(p[0] == 1 for p in l):
                        nz += 1
                        z = 125 + nz
                        A = {var(p): 1 for p in aff(l)}
                        assert len(A) == 5
                        lin("cutB_ub", {**A, z: 5}, "<=", 5)
                        lin("cutB_lb", {**A, z: 2}, ">=", 2)
                        zs.append(z)
            assert len(zs) == 5 * len(holes)
            if zs:
                lin("cutB_sum", {z: 1 for z in zs}, "<=", 1)
    return rows, 125 + nz


def write_opb(path, rows, nvars):
    with open(path, "w", encoding="ascii", newline="\n") as f:
        # full standard header: RoundingSat's proof logger needs #equal= (each equality = 2 constraint IDs)
        neq = sum(1 for r in rows if r[2] == "=")
        f.write(f"* #variable= {nvars} #constraint= {len(rows)} #equal= {neq} intsize= 8\n")
        for kind, c, rel, rhs in rows:
            if rel == "<=":  # write as >= with negated coefficients
                terms = " ".join(f"{-v:+d} x{k}" for k, v in sorted(c.items()))
                f.write(f"{terms} >= {-rhs} ;\n")
            else:
                terms = " ".join(f"{v:+d} x{k}" for k, v in sorted(c.items()))
                f.write(f"{terms} {rel} {rhs} ;\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("classes_json")
    ap.add_argument("m", type=int)
    ap.add_argument("cls", type=int)
    ap.add_argument("out")
    ap.add_argument("--fam", default="", help="subset of LFAB")
    ap.add_argument("--control", action="store_true", help="POSITIVE CONTROL only: planes <= 23, no other family")
    a = ap.parse_args()
    assert not (a.control and a.fam)
    cl = json.load(open(a.classes_json, encoding="utf-8"))["classes"][a.cls]
    assert len(cl["points"]) == a.m
    rows, nvars = build(a.m, cl["points"], set(a.fam), ub=23 if a.control else 22)
    write_opb(a.out + ".opb", rows, nvars)
    json.dump(dict(m=a.m, cls=a.cls, fam=a.fam, nvars=nvars,
                   rows=[[k, sorted(c.items()), rel, rhs] for k, c, rel, rhs in rows]),
              open(a.out + ".rows.json", "w"))
    h = hashlib.sha256(open(a.out + ".opb", "rb").read()).hexdigest()
    print(f"{a.out}.opb vars={nvars} rows={len(rows)} sha256={h}")


if __name__ == "__main__":
    main()
