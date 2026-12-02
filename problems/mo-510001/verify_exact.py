"""Compare group convolution, the coset overlap graph and the rooted C4 count."""

from itertools import permutations


def multiply(a, b):
    return tuple(a[i] for i in b)


def subgroup(*generators):
    identity = tuple(range(len(generators[0])))
    seen, frontier = {identity}, [identity]
    while frontier:
        x = frontier.pop()
        for g in generators:
            y = multiply(x, g)
            if y not in seen:
                seen.add(y)
                frontier.append(y)
    return seen


def left_cosets(group, subgroup):
    return {g: frozenset(multiply(g, h) for h in subgroup) for g in group}


def layers(neighbors, root, depth):
    counts = {root: 1}
    for _ in range(depth):
        following = {}
        for x, count in counts.items():
            for y in neighbors[x]:
                following[y] = following.get(y, 0) + count
        counts = following
        yield counts.get(root, 0)


def check(generators, change):
    size = len(change)
    group = list(permutations(range(size)))
    first = subgroup(*generators)
    inverse = tuple(change.index(i) for i in range(size))
    second = {multiply(multiply(change, x), inverse) for x in first}
    overlap = {multiply(x, y) for x in first for y in second} & {
        multiply(y, x) for x in first for y in second
    }
    left, right = (left_cosets(group, family) for family in (first, second))
    edges = {(left[g], right[g]) for g in group}
    h = len(first & second)
    assert len(group) == len(edges) * h
    group_neighbors = {g: [multiply(g, a) for a in overlap] for g in group}
    edge_neighbors = {}
    for x, y in edges:
        edge_neighbors[x, y] = [(z, w) for z, w in edges if (z, y) in edges and (x, w) in edges]
    root = group[0]
    e = left[root], right[root]
    degree = len(edge_neighbors[e])
    assert degree * h == len(overlap)
    for r, (gm, em) in enumerate(zip(layers(group_neighbors, root, 11), layers(edge_neighbors, e, 11)), 1):
        assert len(group) * gm == h**r * len(edges) * em
        if r == 3:
            local = set(edge_neighbors[e])
            c4 = sum((x, w) in local and (z, y) in local for x, y in local for z, w in local)
            assert em == c4 and degree**3 <= len(edges) * em
    return len(group), len(first), h, len(edges), degree


if __name__ == "__main__":
    tests = [
        ([(1, 0, 2)], (2, 0, 1)),
        ([(1, 2, 3, 0)], (1, 0, 2, 3)),
        ([(1, 0, 2, 3), (0, 2, 1, 3)], (0, 1, 3, 2)),
        ([(1, 0, 2, 3, 4), (0, 2, 1, 3, 4), (0, 1, 2, 4, 3)], (0, 3, 2, 1, 4)),
    ]
    for generators, change in tests:
        print("group, subgroup, intersection, edges, degree:", check(generators, change))
