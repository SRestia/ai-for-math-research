"""Independently check the marked-step expansion for nonnegative Motzkin paths."""

from collections import Counter
from functools import lru_cache
from math import comb


@lru_cache(None)
def trinomial(n, d):
    d = abs(d)
    return sum(comb(n, d+2*j)*comb(d+2*j, j) for j in range((n-d)//2+1))


def killed(n, a, b):
    return trinomial(n, b-a) - trinomial(n, b+a+2)


@lru_cache(None)
def marked(n, r, a, parity):
    if r == 0:
        return killed(2*n+parity, a, a)
    total = 0
    for gap in range(n-r+1):
        for start in range(max(0, a-gap), a+gap+1):
            paths = killed(gap, a, start)
            tails = sum(marked(n-1-gap, r-1, end, parity)
                        for end in range(max(0, start-1), start+2))
            total += paths**2 * tails
    return total


def from_paths(length):
    counts = Counter()
    h = [0]

    def visit():
        remaining = length+1-len(h)
        if not remaining:
            score = sum(h[i] == h[-1-i] and h[i+1] == h[-2-i]
                        for i in range(length//2))
            counts[score] += 1
            return
        for end in range(max(0, h[-1]-1), min(remaining-1, h[-1]+1)+1):
            h.append(end)
            visit()
            h.pop()

    visit()
    return counts


if __name__ == "__main__":
    for length in range(14):
        n, parity = divmod(length, 2)
        law = from_paths(length)
        assert all(marked(n, r, 0, parity) ==
                   sum(comb(score, r)*count for score, count in law.items())
                   for r in range(n+1))
    print("All coefficients agree with independent Motzkin enumeration through length 13.")
