"""Check the binomial convolution against direct enumeration of folded Dyck paths."""

from collections import Counter
from math import comb


def enumerate_separations(n):
    counts = Counter()
    heights = [0]

    def visit():
        height = heights[-1]
        remaining = 2 * n + 1 - len(heights)
        if not remaining:
            assert height == 0
            departures = sum(
                heights[i] == heights[-1-i] and heights[i+1] != heights[-2-i]
                for i in range(n)
            )
            counts[departures] += 1
            return
        for next_height in (height-1, height+1):
            if 0 <= next_height < remaining:
                heights.append(next_height)
                visit()
                heights.pop()

    visit()
    return counts


def half_line_rows(t, length):
    """Integer endpoint counts of the one-dimensional weighted reflected walk."""
    row = [1]
    totals, returns = [], []
    for _ in range(length + 1):
        totals.append(sum(row))
        returns.append(row[0])
        following = [0] * (len(row) + 1)
        following[1] = 2 * t * row[0]
        for h, weight in enumerate(row[1:], start=1):
            following[h-1] += weight
            following[h+1] += weight
        row = following
    return totals, returns


def check(n, distribution):
    for t in range(1, n+3):
        a, b = half_line_rows(t, n+1)
        paired = sum(
            comb(n-1, m) * (a[m+2]*b[n-1-m] - a[m]*b[n+1-m])
            for m in range(n)
        )
        assert paired == 2*t*sum(amount*t**e for e, amount in distribution.items())


if __name__ == "__main__":
    for n in range(1, 12):
        law = enumerate_separations(n)
        assert sum(law.values()) == comb(2*n, n) // (n+1)
        check(n, law)
    print("Exact convolution agrees with all 11 enumerated Dyck distributions.")
