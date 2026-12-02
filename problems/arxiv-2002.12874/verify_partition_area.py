"""Compare the Gaussian-binomial marked-level expansion with ordinary partitions."""

from collections import Counter
from functools import lru_cache


def by_partitions(limit):
    laws = [Counter() for _ in range(limit+1)]

    def visit(parts, total, largest):
        conjugate = [sum(p >= j for p in parts) for j in range(1, max(parts, default=0)+1)]
        laws[total][sum(a == b for a, b in zip(parts, conjugate))] += 1
        for next_part in range(1, min(largest, limit-total)+1):
            visit(parts+(next_part,), total+next_part, next_part)

    visit((), 0, limit)
    return laws


def evaluate_formula(limit, s):
    # A list represents a polynomial in q modulo q^(limit+1).
    one = (1,) + (0,)*limit
    zero = (0,)*(limit+1)

    def add(p, q):
        return tuple(a+b for a, b in zip(p, q))

    def shift(p, degree):
        if degree > limit:
            return zero
        return (0,)*degree + p[:limit+1-degree]

    def mul(p, q):
        out = [0]*(limit+1)
        for i, a in enumerate(p):
            if a:
                for j, b in enumerate(q[:limit+1-i]):
                    out[i+j] += a*b
        return tuple(out)

    @lru_cache(None)
    def gaussian(length, h):
        if h == 0 or h == length:
            return one
        return add(gaussian(length-1, h), shift(gaussian(length-1, h-1), length-h))

    @lru_cache(None)
    def kernel(a, b):
        # b=limit+1 also evaluates K(a,infinity) to the required precision.
        value = zero
        for h in range(b-a+1):
            degree = 2*a*h+h*h
            if degree > limit:
                break
            factor = gaussian(b-a, h)
            value = add(value, shift(mul(factor, factor), degree))
        return value

    result = kernel(0, limit+1)
    prefixes = []
    for i in range((limit+1)//2):
        prefix = kernel(0, i)
        for j, earlier in enumerate(prefixes):
            prefix = add(prefix, mul(earlier, kernel(j+1, i)))
        marked_prefix = tuple((s-1)*a for a in prefix)
        tail = kernel(i+1, limit+1)
        final = list(add(tail, shift(tail, 2*i+1)))
        final[0] -= 1
        result = add(result, mul(marked_prefix, final))
        prefixes.append(add(marked_prefix, shift(marked_prefix, 2*i+1)))
    return result


if __name__ == "__main__":
    limit = 32
    laws = by_partitions(limit)
    # Degree in s is at most the area. Interpolation checks the full polynomials.
    for s in range(limit+1):
        values = evaluate_formula(limit, s)
        assert all(values[n] == sum(count*s**stat for stat, count in laws[n].items())
                   for n in range(limit+1))
    print(f"All symmetry polynomials match direct partition enumeration up to area {limit}.")
