"""Step 3: classify m-point sets of PG(2,5) with every line containing at most cap = floor((m+7)/5) points,
up to PGL(3,5) (= PGammaL(3,5), order 372000).
Method: level-by-level extension; canonical form = minimum bitmask over the whole group (brute force, exact).
usage: python s3_classify.py <m> [count_check]
"""
import sys, time, json, itertools
import numpy as np
from pg import PG, Q

m_target = int(sys.argv[1])
cap = (m_target + 7) // 5
t0 = time.time()
g2 = PG(3)
P = g2.P  # (31,3)
# --- the group PGL(3,5) as permutations of the 31 points
digits = np.array(list(itertools.product(range(Q), repeat=9)), dtype=np.int64)
first_nz = np.zeros(len(digits), dtype=np.int64)
for col in range(8, -1, -1):
    first_nz = np.where(digits[:, col] != 0, digits[:, col], first_nz)
digits = digits[first_nz == 1]
Mats = digits.reshape(-1, 3, 3)
det = (Mats[:, 0, 0] * (Mats[:, 1, 1] * Mats[:, 2, 2] - Mats[:, 1, 2] * Mats[:, 2, 1])
       - Mats[:, 0, 1] * (Mats[:, 1, 0] * Mats[:, 2, 2] - Mats[:, 1, 2] * Mats[:, 2, 0])
       + Mats[:, 0, 2] * (Mats[:, 1, 0] * Mats[:, 2, 1] - Mats[:, 1, 1] * Mats[:, 2, 0])) % Q
Mats = Mats[det != 0]
assert len(Mats) == 372000, len(Mats)
lookup = np.full(125, -1, dtype=np.int64)  # any nonzero vector -> index of its projective point
for i, p in enumerate(g2.points):
    for s in range(1, Q):
        v = [(s * c) % Q for c in p]
        lookup[v[0] * 25 + v[1] * 5 + v[2]] = i
img = np.einsum("gij,pj->gpi", Mats, P) % Q  # (G,31,3)
perm = lookup[img[:, :, 0] * 25 + img[:, :, 1] * 5 + img[:, :, 2]]  # (G,31)
assert (np.sort(perm, axis=1) == np.arange(31)).all()
Gbits = (np.uint32(1) << perm.astype(np.uint32)).astype(np.uint32)  # (G,31)
Gcols = [np.ascontiguousarray(Gbits[:, p]) for p in range(31)]
line_masks = [sum(1 << p for p in g2.hyp_points[h]) for h in range(31)]
print(f"group built: {len(Mats)} elements, {time.time()-t0:.1f}s", flush=True)


def images(mask):
    pts = [p for p in range(31) if mask >> p & 1]
    acc = Gcols[pts[0]].copy()
    for p in pts[1:]:
        acc |= Gcols[p]
    return acc


def canon(mask):
    return int(images(mask).min())


def ok(mask):
    return all(bin(mask & lm).count("1") <= cap for lm in line_masks)


reps = {canon(1)}
level_stats = []
for k in range(2, m_target + 1):
    tl = time.time()
    new = set()
    cache = {}
    ncand = 0
    for r in reps:
        for p in range(31):
            if r >> p & 1:
                continue
            c = r | (1 << p)
            if c in cache or not ok(c):
                continue
            ncand += 1
            cn = canon(c)
            cache[c] = cn
            new.add(cn)
    reps = new
    level_stats.append(dict(k=k, classes=len(reps), canon_calls=ncand, seconds=round(time.time() - tl, 1)))
    print(level_stats[-1], flush=True)

classes = []
total = 0
for r in sorted(reps):
    im = images(r)
    stab = int((im == np.uint32(r)).sum())
    total += 372000 // stab
    pts = [p for p in range(31) if r >> p & 1]
    hist = {}
    for lm in line_masks:
        c = bin(r & lm).count("1")
        hist[c] = hist.get(c, 0) + 1
    classes.append(dict(mask=r, points=[list(g2.points[p]) for p in pts], stab=stab,
                        line_hist={str(k): v for k, v in sorted(hist.items())}))
out = dict(m=m_target, cap=cap, n_classes=len(classes), total_labeled_sets=total, level_stats=level_stats,
           seconds=round(time.time() - t0, 1), classes=classes)
json.dump(out, open(f"classes_m{m_target}.json", "w"))
print(json.dumps({k: v for k, v in out.items() if k not in ("classes", "level_stats")}), flush=True)

if len(sys.argv) > 2:  # independent count of labeled sets by plain DFS (no group), to compare with orbit-stabilizer sum
    tl = time.time()
    lines_through = [[lm for lm in line_masks if lm >> p & 1] for p in range(31)]

    def dfs(start, mask, size):
        if size == m_target:
            return 1
        tot = 0
        for p in range(start, 31 - (m_target - size) + 1):
            c = mask | (1 << p)
            if all(bin(c & lm).count("1") <= cap for lm in lines_through[p]):
                tot += dfs(p + 1, c, size + 1)
        return tot

    n = dfs(0, 0, 0)
    print(json.dumps(dict(dfs_count=n, orbit_sum=total, match=(n == total), seconds=round(time.time() - tl, 1))), flush=True)
