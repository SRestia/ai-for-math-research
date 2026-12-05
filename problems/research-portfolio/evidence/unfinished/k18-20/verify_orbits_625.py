"""Exact orbit, convolution and hyperplane checks for irreducible subgroups of GL(4,5)."""

import argparse
import ast
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import product
from math import factorial
from pathlib import Path
import re
from urllib.request import urlopen
import warnings


SOURCE = "https://raw.githubusercontent.com/gap-packages/primgrp/v4.0.3/data/gps5.g"
DIGEST = "f409bb36e4eeadb6f764efdf9536638cc474049546c3da90ff0b09a98f8064a8"
POINTS = list(product(range(5), repeat=4))
INDEX = {v: i for i, v in enumerate(POINTS)}
PARAMETERS = [(2, 1), (4, 3)]


def load_records(path):
    if path is None:
        with urlopen(SOURCE, timeout=35) as response:
            data = response.read()
    else:
        data = path.read_bytes()
    if sha256(data).hexdigest() != DIGEST:
        raise ValueError("Wrong PrimGrp data file or version")
    expr = data.decode("ascii").split("PRIMGRP[625]:=")[1].split("PRIMGRP[")[0].strip().removesuffix(";")
    expr = expr.replace("Factorial(625)/2", str(factorial(625)//2)).replace("Factorial(625)", str(factorial(625)))
    expr = expr.replace("0*Z(5)", "0")
    expr = re.sub(r"Z\(5\)\^(\d+)", lambda m: str(pow(2, int(m[1]), 5)), expr).replace("Z(5)", "2")
    # One descriptive group name contains a GAP backslash escape.
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", SyntaxWarning)
        rows = ast.parse(expr, mode="eval").body.elts
    assert len(rows) == 698
    for number, row in enumerate(rows, 1):
        ident, _, solv, kind, suborbits, _, _, socle = [ast.literal_eval(f) for f in row.elts[:8]]
        assert ident == number and (kind == "1") == (socle == ["Z", 5, 4])
        if kind == "1":
            yield ident, bool(solv & 2), dict(suborbits), ast.literal_eval(row.elts[8])


@lru_cache(maxsize=2400)
def matrix_permutation(matrix):
    assert len(matrix) == 4 and all(len(row) == 4 for row in matrix)
    columns = tuple(zip(*matrix))
    perm = tuple(INDEX[tuple(sum(a*b for a,b in zip(v,col)) % 5 for col in columns)] for v in POINTS)
    assert len(set(perm)) == len(POINTS)
    return perm


def orbits(matrices):
    perms = [matrix_permutation(tuple(map(tuple, m))) for m in matrices]
    remaining = set(range(1, len(POINTS)))
    result = []
    while remaining:
        seed = min(remaining)
        orbit, stack = {seed}, [seed]
        while stack:
            i = stack.pop()
            for perm in perms:
                if perm[i] not in orbit:
                    orbit.add(perm[i])
                    stack.append(perm[i])
        remaining.difference_update(orbit)
        result.append(orbit)
    return result


def convolution(a, b, u, v, minus):
    union = a | b
    for row in minus:
        # Coefficient of (v² 1_A - u² 1_B) * 1_(A ∪ B) at this point.
        if v*v*sum(row[x] in union for x in a) != u*u*sum(row[x] in union for x in b):
            return False
    return True


def fourier(a, b, u, v, projections):
    for row in projections:
        ca, cb = [0]*5, [0]*5
        for x in a:
            ca[row[x]] += 1
        for x in b:
            cb[row[x]] += 1
        if all(v*v*x == u*u*y for x,y in zip(ca,cb)):
            continue
        if len({x+y for x,y in zip(ca,cb)}) > 1:
            return False
    return True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data", nargs="?", type=Path, help="local copy of gps5.g from PrimGrp v4.0.3")
    parser.add_argument("--show-survivors", action="store_true", help="show the last-coordinate histograms for k divisible by 5 at ratio 2:1")
    args = parser.parse_args()
    minus = [tuple(INDEX[tuple((x-y) % 5 for x,y in zip(z,w))] for w in POINTS) for z in POINTS]
    # The sign conditions are invariant under multiplying a dual vector by
    # a nonzero scalar. The identity direction always has the prescribed ratio.
    normals = [v for v in POINTS if any(v) and next(t for t in v if t) == 1]
    assert len(normals) == 156
    projections = [bytes(sum(x*y for x,y in zip(v,w)) % 5 for w in POINTS) for v in normals]
    for u,v in PARAMETERS:
        plane = sorted(INDEX[w] for w in POINTS if w[2:] == (1,0) and (u == 4 or w[1] == 0))
        assert len(plane) == u*u + v*v
        a,b = set(plane[:u*u]),set(plane[u*u:])
        changed = (a - {min(a)}) | {INDEX[(0,0,0,1)]}
        for test, table in [(fourier,projections), (convolution,minus)]:
            assert test(a,b,u,v,table) and not test(changed,b,u,v,table)
    print("Both controls passed for each ratio and each exact predicate.", flush=True)
    affine = soluble = 0
    counts = {pair:Counter() for pair in PARAMETERS}
    soluble_counts = Counter()
    hits = Counter()
    for ident,is_soluble,sizes,matrices in load_records(args.data):
        affine += 1
        soluble += is_soluble
        classes = orbits(matrices)
        assert dict(Counter(map(len, classes))) == sizes, ident
        for u,v in PARAMETERS:
            for b in classes:
                k, rem = divmod(len(b),v*v)
                if rem or k < 2:
                    continue
                for a in classes:
                    if len(a) != k*u*u:
                        continue
                    counts[u,v][k] += 1
                    soluble_counts[u,v] += is_soluble
                    good = convolution(a,b,u,v,minus)
                    assert good == fourier(a,b,u,v,projections), (ident,u,v,k,min(a),min(b))
                    if args.show_survivors and (u,v) == (2,1) and k % 5 == 0:
                        ca, cb = (Counter(POINTS[i][3] for i in orbit) for orbit in (a,b))
                        aa, bb = [ca[j] for j in range(5)], [cb[j] for j in range(5)]
                        assert aa != [4*x for x in bb] and len({x+y for x,y in zip(aa,bb)}) > 1
                        print("Last-coordinate witness", ident, min(a), min(b), aa, bb)
                    if good:
                        hits[u,v] += 1
                        print("Match", ident, u, v, k, sorted(a), sorted(b), flush=True)
    print("Total records: 698. Affine:", affine, "soluble affine:", soluble)
    for pair in PARAMETERS:
        c = counts[pair]
        print(pair, "pairs:", sum(c.values()), "soluble pairs:", soluble_counts[pair],
              "matches:", hits[pair], "by k:", sorted(c.items()))


if __name__ == "__main__":
    main()
