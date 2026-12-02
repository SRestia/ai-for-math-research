"""Finite checks for the proof in proof.md. Requires Python 3.10 or newer."""

from itertools import combinations, product
from math import comb
from random import Random


def convex(points, strict=False):
    gaps = [b - a for a, b in zip(points, points[1:])]
    if strict:
        return all(a < b for a, b in zip(gaps, gaps[1:]))
    return all(a <= b for a, b in zip(gaps, gaps[1:]))


def brute_count(points, strict=False):
    return sum(
        convex(subset, strict)
        for length in range(1, len(points) + 1)
        for subset in combinations(points, length)
    )


def convex_count(points, strict=False):
    """Count nonempty convex subsets by their last two points."""
    n = len(points)
    ending = [[0] * n for _ in points]
    total = n
    for j in range(n):
        for i in range(j):
            last_gap = points[j] - points[i]
            count = 1
            for k in range(i):
                previous_gap = points[i] - points[k]
                if previous_gap < last_gap or (previous_gap == last_gap and not strict):
                    count += ending[k][i]
            ending[i][j] = count
            total += count
    return total


def check_upper(rank, height):
    digits = sorted(sum(3**i for i in t) for t in combinations(range(2 * rank), rank))
    assert len(digits) == comb(2 * rank, rank)
    counts = [
        sum(convex(s) for s in combinations(digits, length))
        for length in range(1, rank + 2)
    ]
    assert sum(counts) == convex_count(digits)
    radix = 4 * max(digits) + 1
    points = [0]
    predicted = 1
    for level in range(1, height + 1):
        predicted *= sum(c * len(points) ** i for i, c in enumerate(counts))
        scale = radix ** (level - 1)
        points = [b * scale + x for b in digits for x in points]
        assert predicted == convex_count(points)
        assert predicted == convex_count(points, strict=True)
    print(f"r={rank}, h={height}, n={len(points)}, nonempty convex subsets={predicted}")


def check_lower(points):
    """Use equal core sizes floor(n/3). Check every retained choice in each direction."""
    left_layers = []
    right_layers = []
    core = points
    while len(core) >= 5:
        size = len(core) // 3
        margin = (len(core) - 2 * size) // 2
        left = core[margin : margin + size]
        right = core[margin + size : margin + 2 * size]
        if left[-1] - left[0] <= right[-1] - right[0]:
            boundary = core[margin + 2 * size :]
            assert boundary[0] - left[-1] > left[-1] - left[0]
            right_layers.append(boundary)
            core = left
        else:
            boundary = core[:margin]
            assert right[0] - boundary[-1] > right[-1] - right[0]
            left_layers.append(boundary)
            core = right

    for layers, sign in ((right_layers, 1), (left_layers, -1)):
        for choices in product(*layers):
            sequence = sorted(sign * x for x in (*choices, core[0]))
            assert convex(sequence, strict=True)


if __name__ == "__main__":
    for subset in combinations(range(12), 8):
        for strict in (False, True):
            assert brute_count(subset, strict) == convex_count(subset, strict)
    for r, h in ((1, 6), (2, 3), (3, 1)):
        check_upper(r, h)
    rng = Random(414211)
    for _ in range(40):
        check_lower(sorted(rng.sample(range(10000), 90)))
    check_lower([2**i for i in range(90)])
    check_lower([-2**i for i in reversed(range(90))])
    print("All finite checks passed.")
