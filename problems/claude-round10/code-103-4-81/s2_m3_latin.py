"""Step 2 (exhaustive route): the case "some plane H has exactly 3 points of K".

Reduction (see phase1_report.md): with H = {x0=0}, K∩H = {e1,e2,e3}, C = AG(3,5) \\ K has 25 points and is
the graph {(x,y,L(x,y))} of a Latin square L of order 5 on F_5; K is a (103,22)-arc iff for every plane
x + b*y + c*z = d with b,c != 0 (80 planes) at least 3 of the 25 triples lie on it.
This script enumerates ALL 161280 Latin squares of order 5 and tests the condition.
Pure python + numpy, no solver.
"""
import itertools, time, json
import numpy as np

t0 = time.time()
perms = list(itertools.permutations(range(5)))
squares = []


def rec(rows):
    if len(rows) == 5:
        squares.append([list(r) for r in rows])
        return
    for p in perms:
        if all(all(p[j] != r[j] for j in range(5)) for r in rows):
            rows.append(p)
            rec(rows)
            rows.pop()


rec([])
S = np.array(squares, dtype=np.int64)  # S[k, x, y] = L(x,y)
assert S.shape == (161280, 5, 5), S.shape
X = np.arange(5).reshape(1, 5, 1)
Y = np.arange(5).reshape(1, 1, 5)

mins = np.full(len(S), 99, dtype=np.int64)       # min over the 80 generic planes of |C ∩ plane|
cls_ok = np.zeros(len(S), dtype=np.int64)        # number of the 16 parallel classes with all 5 counts >= 3
for b in range(1, 5):
    for c in range(1, 5):
        V = (X + b * Y + c * S) % 5
        cnt = np.stack([(V == d).sum(axis=(1, 2)) for d in range(5)], axis=1)  # (N,5)
        assert (cnt.sum(axis=1) == 25).all()
        mins = np.minimum(mins, cnt.min(axis=1))
        cls_ok += (cnt.min(axis=1) >= 3)

res = dict(
    n_latin_squares=int(len(S)),
    hist_min_generic_plane_count={int(k): int((mins == k).sum()) for k in np.unique(mins)},
    hist_num_good_classes_of_16={int(k): int((cls_ok == k).sum()) for k in np.unique(cls_ok)},
    n_solutions_threshold_3=int((mins >= 3).sum()),
    n_with_threshold={t: int((mins >= t).sum()) for t in range(0, 6)},
    seconds=round(time.time() - t0, 2),
)
print(json.dumps(res, indent=1))
if (mins >= 3).any():
    k = int(np.flatnonzero(mins >= 3)[0])
    print("EXAMPLE", S[k].tolist())
# examples for relaxed thresholds (used as positive controls for the cross-check)
for t in (2, 1):
    idx = np.flatnonzero(mins >= t)
    if len(idx):
        print(f"example_threshold_{t}", S[int(idx[0])].tolist())
