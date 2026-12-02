"""Check the triangular determinant and all unimodal coefficients in unimodal.md."""

from functools import cache
from itertools import combinations_with_replacement, product
from math import prod


MAX_HEIGHT = 5
MAX_WIDTH = 7
Q = 1 << 20
S = Q ** (MAX_HEIGHT * MAX_WIDTH + 1)


@cache
def increasing(lower, upper, length):
    """Gaussian-binomial area weight of one weakly increasing list."""
    if length == 0:
        return 1
    numerator = prod(Q ** (upper - lower + i) - 1 for i in range(1, length + 1))
    denominator = prod(Q**i - 1 for i in range(1, length + 1))
    return Q ** (lower * length) * numerator // denominator


def gaps(total, count):
    """Ways to distribute total unmarked pairs between the selected marks."""
    if count == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in gaps(total - first, count - 1):
            yield (first,) + rest


@cache
def marked_prefix(height, bound, length):
    """Evaluate F_h(v) by the explicit subset of marked positions."""
    if bound == 0:
        return 0
    total = 0
    for count in range(length + 1):
        for marks in combinations_with_replacement(range(1, bound + 1), count):
            levels = (1,) + marks
            selected = (S - 1) ** count * Q ** (2 * sum(marks))
            for sizes in gaps(length - count, count + 1):
                between = prod(
                    increasing(levels[i], levels[i + 1], sizes[i]) ** 2
                    for i in range(count)
                )
                final = increasing(levels[-1], height, sizes[-1])
                final *= increasing(levels[-1], bound, sizes[-1])
                total += selected * between * final
    return total


@cache
def triangular_prefix(height, bound, length):
    """Solve (I-K)f=g coefficientwise in x² with exact integer arithmetic."""
    if bound == 0:
        return 0
    coefficients = [[0] * (length + 1) for _ in range(bound + 1)]
    for degree in range(length + 1):
        for lower in range(1, bound + 1):
            value = increasing(lower, height, degree) * increasing(lower, bound, degree)
            for endpoint in range(lower, bound + 1):
                factor = (S - 1) * Q ** (2 * endpoint)
                for size in range(degree):
                    gap = increasing(lower, endpoint, size) ** 2
                    value += factor * gap * coefficients[endpoint][degree - size - 1]
            coefficients[lower][degree] = value
    return coefficients[1][length]


@cache
def monotone_symmetry(lower, height, length):
    half, parity = divmod(length, 2)
    total = increasing(lower, height, length)
    for matches in range(1, half + 1):
        centers = sum(
            Q ** ((2 * matches + parity) * middle)
            * increasing(lower, middle, half - matches)
            * increasing(middle, height, half - matches)
            for middle in range(lower, height + 1)
        )
        total += (S**matches - S ** (matches - 1)) * centers
    return total


@cache
def residual(lower, height, excess, plateau):
    if excess <= plateau:
        return increasing(lower, height, excess) * S ** ((plateau - excess) // 2)
    return sum(
        Q**middle
        * increasing(lower, middle, plateau - 1)
        * monotone_symmetry(middle, height, excess - plateau)
        for middle in range(lower, height + 1)
    )


def formula(peak, width, centered=False):
    if peak == 1:
        return Q**width * S ** (width // 2)
    height = peak - 1
    total = 0
    for pairs in range((width - 1) // 2 + 1):
        for plateau in range(1, width - 2 * pairs + 1):
            excess = width - 2 * pairs - plateau
            if centered and excess > plateau:
                continue
            arms = sum(
                (triangular_prefix(height, v, pairs) - triangular_prefix(height, v - 1, pairs))
                * residual(v, height, excess, plateau)
                for v in range(1, height + 1)
            )
            total += (1 + (excess > 0)) * Q ** (peak * plateau) * arms
    return total


def enumerate_words(peak, width):
    total = centered = 0
    for word in product(range(1, peak + 1), repeat=width):
        if max(word) != peak:
            continue
        first = word.index(peak)
        last = width - 1 - word[::-1].index(peak)
        if any(word[i] > word[i + 1] for i in range(first)):
            continue
        if any(word[i] < word[i + 1] for i in range(first, width - 1)):
            continue
        matches = sum(word[i] == word[-i - 1] for i in range(width // 2))
        weight = Q ** sum(word) * S**matches
        total += weight
        if first <= width // 2 and last >= (width - 1) // 2:
            centered += weight
    return total, centered


def main():
    assert MAX_HEIGHT**MAX_WIDTH < Q
    for height in range(1, MAX_HEIGHT):
        for bound in range(1, height + 1):
            for pairs in range((MAX_WIDTH - 1) // 2 + 1):
                assert triangular_prefix(height, bound, pairs) == marked_prefix(height, bound, pairs)
    for peak in range(1, MAX_HEIGHT + 1):
        for width in range(1, MAX_WIDTH + 1):
            assert (formula(peak, width), formula(peak, width, True)) == enumerate_words(peak, width)
    print("Triangular inverse, marked-position sum and word enumeration agree.")
    print(f"Verified all area/symmetry coefficients through height {MAX_HEIGHT}, width {MAX_WIDTH}.")


if __name__ == "__main__":
    main()
