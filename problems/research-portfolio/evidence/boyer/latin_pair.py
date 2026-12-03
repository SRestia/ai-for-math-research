"""Check the cyclic form of every orthogonal pair of Latin squares of order 5."""

from itertools import permutations
from collections import Counter


def reduced_latin(perms):
    def fill(rows):
        n = len(rows)
        if n == 5:
            yield rows
        else:
            for row in perms:
                if row[0] == n and all(a != b for r in rows for a, b in zip(r, row)):
                    yield from fill(rows + (row,))
    yield from fill((tuple(range(5)),))


def check():
    perms = tuple(permutations(range(5)))
    counts = Counter()
    factor_counts = Counter()
    slopes = Counter()
    for square in reduced_latin(perms):
        trans = [p for p in perms if len({square[r][p[r]] for r in range(5)}) == 5]

        def mates(columns):
            r = len(columns)
            if r == 5:
                yield columns
            else:
                for p in trans:
                    if p[0] == r and all(x != y for q in columns for x, y in zip(p, q)):
                        yield from mates(columns + (p,))

        divisions = list(mates(()))
        counts[len(divisions)] += 1
        for symbols in divisions:
            # After choosing the labels in the first row, they coincide there.
            # For each row, write the permutation from the first to second label.
            maps = []
            for r in range(5):
                perm = [0] * 5
                for label, transversal in enumerate(symbols):
                    perm[square[r][transversal[r]]] = label
                maps.append(tuple(perm))
            powers = [tuple(range(5))]
            for _ in range(4):
                powers.append(tuple(maps[1][i] for i in powers[-1]))
            assert len(set(powers)) == 5 and set(maps) == set(powers)
            factor_counts[len(powers)] += 1
            mate = [[next(b for b,t in enumerate(symbols) if t[r] == c)
                     for c in range(5)] for r in range(5)]
            ratios = {k for f in perms if f[0]==0 for k in (2,3,4)
                      if all(f[square[r][c]] == (f[r]+f[c])%5 and
                             f[mate[r][c]] == (k*f[r]+f[c])%5
                             for r in range(5) for c in range(5))}
            assert len(ratios) == 1
            slopes[next(iter(ratios))] += 1
    assert counts == {0: 50, 3: 6} and factor_counts == {5: 18}
    assert slopes == {2:6,3:6,4:6}
    print(dict(counts), 'orthogonal pairs with cyclic row maps:', factor_counts[5])
    print('simultaneous affine ratios', dict(slopes))


if __name__ == '__main__':
    check()
