"""Independent verifier (does NOT import pg.py or any solver).
usage: python verify_code.py <json file with a list of columns, each a length-4 vector over F_5> [n] [d]
Checks: n columns, all nonzero, pairwise non-proportional (projective, no repeated points), rank 4,
and computes the full weight distribution over all 624 nonzero codewords.
"""
import sys, json, itertools

q = 5
cols = json.load(open(sys.argv[1]))
if isinstance(cols, dict):
    cols = cols["columns"]
n_exp = int(sys.argv[2]) if len(sys.argv) > 2 else None
d_exp = int(sys.argv[3]) if len(sys.argv) > 3 else None
n = len(cols)
assert all(len(c) == 4 and all(0 <= v < q for v in c) and any(c) for c in cols)


def norm(c):
    f = next(v for v in c if v)
    inv = pow(f, q - 2, q)
    return tuple(inv * v % q for v in c)


distinct = len({norm(c) for c in cols})
# rank by Gaussian elimination on the 4 x n generator matrix
G = [[c[i] for c in cols] for i in range(4)]
M = [row[:] for row in G]
rank = 0
for col in range(n):
    piv = next((r for r in range(rank, 4) if M[r][col]), None)
    if piv is None:
        continue
    M[rank], M[piv] = M[piv], M[rank]
    inv = pow(M[rank][col], q - 2, q)
    M[rank] = [v * inv % q for v in M[rank]]
    for r in range(4):
        if r != rank and M[r][col]:
            f = M[r][col]
            M[r] = [(a - f * b) % q for a, b in zip(M[r], M[rank])]
    rank += 1
    if rank == 4:
        break
wd = {}
for u in itertools.product(range(q), repeat=4):
    if not any(u):
        continue
    w = sum(1 for c in cols if sum(a * b for a, b in zip(u, c)) % q)
    wd[w] = wd.get(w, 0) + 1
dmin = min(wd)
res = dict(n=n, distinct_projective_points=distinct, rank=rank, min_weight=dmin,
           weight_distribution={str(k): v for k, v in sorted(wd.items())}, n_codewords_checked=sum(wd.values()))
if n_exp is not None:
    res["PASS"] = (n == n_exp and rank == 4 and dmin >= d_exp)
print(json.dumps(res))
