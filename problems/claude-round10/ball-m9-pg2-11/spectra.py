"""Line-intersection spectra of a 43-point triple blocking set in PG(2,11): x_i (i=3..10) nonnegative integers with
sum x = 133, sum i x = 516, sum i(i-1) x = 1806.  In excess form e = i-3: sum x_e = 133, sum e x_e = 117, sum e(e-1) x_e = 306.
Counts solutions by longest secant t."""
from collections import Counter
sols = []
def rec(e, rem_n, rem_s1, rem_s2, cur):
    # e runs from 7 down to 1; x_0 is determined at the end
    if e == 0:
        if rem_s1 == 0 and rem_s2 == 0 and rem_n >= 0:
            d = dict(cur); d[0] = rem_n; sols.append(d)
        return
    for x in range(0, min(rem_s1 // e, (rem_s2 // (e * (e - 1))) if e > 1 else 10**9, rem_n) + 1):
        if x:
            cur[e] = x
        elif e in cur:
            del cur[e]
        rec(e - 1, rem_n - x, rem_s1 - e * x, rem_s2 - e * (e - 1) * x, cur)
    cur.pop(e, None)
rec(7, 133, 117, 306, {})
by_t = Counter(3 + max(k for k, v in s.items() if v and k > 0) for s in sols)
print("solutions:", len(sols), "by longest secant t:", dict(sorted(by_t.items())))
for t in sorted(by_t):
    ex = [s for s in sols if 3 + max(k for k, v in s.items() if v and k > 0) == t]
    ex.sort(key=lambda s: s.get(t - 3, 0))
    print(t, "min/max number of t-secants:", ex[0].get(t - 3), ex[-1].get(t - 3))
