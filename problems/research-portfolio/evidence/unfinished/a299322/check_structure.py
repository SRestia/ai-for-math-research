# Independent sanity check of the structure used in the proof of OEIS A299322 (Barker's g.f. conjecture).
# Towers over {2,3}; val(x :: r) = x ** val(r), val([]) = 1.  Exact integers are impossible beyond height 4,
# so towers are compared through (height-normalised) iterated logarithms with mpmath at high precision.
import itertools, sys
from mpmath import mp, mpf, log
mp.dps = 60

def key(t):
    """Return a comparable key for val(t): apply log until the number is small; compare (number of logs, residue)."""
    # value as exact int if small enough, else as log-chain
    v = 1; logs = 0
    # evaluate from the top
    rev = list(reversed(t))
    val = mpf(1); exact = 1; big = False
    for x in rev:
        if not big:
            if exact <= 4000:      # x ** exact still fits comfortably as an integer
                exact = x ** exact
                continue
            big = True
            # switch to iterated-log representation: L = log(log(value)) so far
            L = log(mpf(exact)) ; depth = 1      # value = exp^depth(L) with depth = 1
            # now apply x ** value : log(x**value) = value*log x ; log log = log(value) + log log x
        # here value = exp^depth(L); new = x ** value; log(new) = value * log(x);
        # log(log(new)) = log(value) + log(log(x)) = exp^(depth-1)(L) + log log x
        if depth == 1:
            L = L + log(log(mpf(x))); depth = 2            # new = exp^2(L)
        else:
            # exp^(depth-1)(L) is astronomically larger than log log x: the correction is negligible only if depth>=3
            # keep it exact enough: for depth == 2, exp(L) + loglog x -> take log again
            if depth == 2:
                from mpmath import exp
                L = log(exp(L) + log(log(mpf(x)))); depth = 3
            else:
                depth += 1                                   # correction far below precision; L unchanged
    if not big:
        return (0, mpf(exact))
    return (depth, L)

towers = [list(p) for h in range(1, 7) for p in itertools.product([2, 3], repeat=h)]
towers.sort(key=key)
rank = {tuple(t): i + 1 for i, t in enumerate(towers)}
# NOTE: ranks are only trustworthy for towers smaller than the smallest tower of height 7, i.e. below (2,2,2,2,2,2,2).
limit = None
vals7 = key([2] * 7)
ok = [t for t in towers if key(t) < vals7]
print("towers up to height 6:", len(towers), "| below the smallest height-7 tower:", len(ok))
alt = lambda t: all(t[i] != t[i + 1] for i in range(len(t) - 1))
ranks_alt = [rank[tuple(t)] for t in ok if alt(t)]
print("ranks of alternating towers:", ranks_alt)
# the rank rule: rank(x :: r) = 2 * rank(r) + (x - 1), rank([]) = 0, except the six affected towers
bad = []
for t in ok:
    r = t[1:]; pr = rank[tuple(r)] if r else 0
    if rank[tuple(t)] != 2 * pr + (t[0] - 1): bad.append((t, rank[tuple(t)], 2 * pr + (t[0] - 1)))
print("towers violating the generic rank rule:", bad)
# ratio property: consecutive values v < w with w >= 81 satisfy w >= 2 v  (checked on exact values only)
ex = sorted(int(key(t)[1]) for t in towers if key(t)[0] == 0)
print("exact small values:", ex[:16])
print("ratio property violated at:", [(v, w) for v, w in zip(ex, ex[1:]) if w >= 81 and w < 2 * v])
