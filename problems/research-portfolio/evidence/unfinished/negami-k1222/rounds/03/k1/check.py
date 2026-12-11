"""Short-cycle fillings. Run with OMP_NUM_THREADS=1 and python -B."""
import argparse
from collections import Counter
from itertools import combinations
import json
from pathlib import Path

import networkx as nx


def target():
    graph = nx.complete_graph(7)
    graph.remove_edges_from([(1, 2), (3, 4), (5, 6)])
    return graph


def switched_cover(base, sheets, first, second):
    graph = nx.Graph()
    for u, v in base.edges:
        perm = list(range(sheets))
        for i in range(sheets - 1):
            if (u, v) in (first if i % 2 == 0 else second):
                perm[i], perm[i+1] = perm[i+1], perm[i]
        for i, j in enumerate(perm):
            graph.add_edge(7*i + u, 7*j + v)
    return graph


def short_cycles(graph, length):
    def extend(path):
        if len(path) == length:
            if path[-1] in graph[path[0]] and path[1] < path[-1]:
                yield tuple(path)
            return
        for w in graph[path[-1]]:
            if w > path[0] and w not in path:
                yield from extend(path + [w])
    for v in sorted(graph):
        yield from extend([v])


def profile(graph, cap):
    # Oriented edge chains over F_3. Store a pivot row with leading entry 1.
    ids = {tuple(sorted(e)): i for i, e in enumerate(graph.edges)}
    basis = {}
    increments = {}
    rank = graph.number_of_edges() - len(graph) + 1
    assert nx.is_connected(graph)
    for length in range(3, cap + 1):
        before = len(basis)
        for cycle in short_cycles(graph, length):
            row = {}
            for u, v in zip(cycle, cycle[1:] + cycle[:1]):
                row[ids[min(u, v), max(u, v)]] = 1 if u < v else 2
            while row:
                p = min(row)
                coeff = row[p]
                if p not in basis:
                    basis[p] = {j: a * coeff % 3 for j, a in row.items()}
                    break
                for j, a in basis[p].items():
                    entry = (row.get(j, 0) - coeff * a) % 3
                    if entry:
                        row[j] = entry
                    else:
                        row.pop(j, None)
            if len(basis) == rank:
                break
        increments[length] = len(basis) - before
        if len(basis) == rank:
            break
    attained = len(basis) == rank
    weight = sum(k*n for k, n in increments.items())
    # Each missing vector costs at least cap+1. An omitted longest face
    # costs at least the largest basis length.
    if attained:
        bound = weight + max(k for k, n in increments.items() if n)
    else:
        bound = weight + (rank - len(basis) + 1) * (cap + 1)
    return increments, attained, bound


def block_chain(n):
    swaps = {(2, 4), (1, 4), (1, 6), (2, 5), (1, 3), (3, 5)}
    block = switched_cover(target(), 2, swaps, ())
    graph = nx.Graph((14*j + u, 14*j + v) for j in range(n) for u, v in block.edges)
    for j in range(n - 1):
        for u, v in [(0, 3), (2, 6)]:
            x, y = 14*j + 7 + u, 14*j + 7 + v
            z, w = 14*j + 14 + u, 14*j + 14 + v
            graph.remove_edge(x, y)
            graph.remove_edge(z, w)
            graph.add_edges_from([(x, w), (z, y)])
    return graph


def swap_matching(graph, edge, layers):
    u, v = edge
    i, j = layers
    x, z = 7*i + u, 7*j + u
    y, = [t for t in graph[x] if t % 7 == v]
    w, = [t for t in graph[z] if t % 7 == v]
    new = graph.copy()
    new.remove_edge(x,y)
    new.remove_edge(z,w)
    new.add_edges_from([(x,w),(z,y)])
    return new


def verify_map(graph, labels, base, cover=True):
    assert set(labels.values()) == set(base)
    for v in graph:
        colors = [labels[w] for w in graph[v]]
        assert set(colors) == set(base[labels[v]])
        if cover:
            assert len(colors) == len(set(colors))


def deck_order(graph):
    # In a connected cover a map over the base is forced by the image of 0.
    by_color = {u: {v % 7: v for v in graph[u]} for u in graph}
    total = 0
    for root in range(0, len(graph), 7):
        mapping = {0: root}
        queue = [0]
        consistent = True
        for u in queue:
            for color, v in by_color[u].items():
                w = by_color[mapping[u]][color]
                if v not in mapping:
                    mapping[v] = w
                    queue.append(v)
                elif mapping[v] != w:
                    consistent = False
        total += consistent and len(set(mapping.values())) == len(graph)
    return total


def planar_blocks():
    base = target()
    base.remove_edge(1, 3)
    swaps = {(1, 4), (1, 6), (2, 3), (2, 5), (2, 6), (4, 5)}
    piece = switched_cover(base, 2, swaps, ())
    verify_map(piece, {v: v % 7 for v in piece}, base)
    assert nx.check_planarity(piece)[0] and nx.node_connectivity(piece) == 4
    assert profile(piece, 4) == ({3: 20, 4: 1}, True, 68)
    ports = [1, 8, 3, 10]
    assert min(nx.shortest_path_length(piece, u, v) for u, v in combinations(ports, 2)) == 2
    graph = nx.Graph((14*i + u, 14*i + v) for i in range(7) for u, v in piece.edges)
    for i in range(7):
        graph.add_edge(14*i + 1, 14*((i + 1) % 7) + 3)
        graph.add_edge(14*i + 8, 14*((i + 2) % 7) + 10)
    verify_map(graph, {v: v % 7 for v in graph}, target())
    tri = list(short_cycles(graph, 3))
    edge_load = max(len(graph[u].keys() & graph[v].keys()) for u, v in graph.edges)
    assert len(tri) == 140 and edge_load == 2
    connectivity = nx.node_connectivity(graph)
    automorphisms = deck_order(graph)
    ranks = profile(graph, 4)[0]
    assert (connectivity, automorphisms, ranks) == (4, 7, {3: 140, 4: 7})
    print('7 planar blocks', 'connectivity', connectivity,
          'deck order', automorphisms, 'triangles', len(tri),
          'rank growth through 4', ranks, 'proved lower bound', 73*7+18)


def controls():
    ry_file = Path(__file__).resolve().parents[2] / '01/p1exec/inputs/ry.json'
    labels, edges = json.loads(ry_file.read_text(encoding='utf-8'))
    # Input apex 6, opposite pairs (0,3), (1,4), (2,5).
    renumber = [1, 3, 5, 2, 4, 6, 0]
    ry = nx.Graph(edges)
    verify_map(ry, {v: renumber[c] for v, c in enumerate(labels)}, target(), cover=False)
    assert nx.check_planarity(ry)[0]
    print('RY raw fibers', sorted(Counter(labels).items()), 'raw neighbors at 252',
          sorted(Counter(labels[w] for w in ry[252]).items()))
    ico = nx.icosahedral_graph()
    pairs = sorted({tuple(sorted((v, w))) for v in ico
                    for w, dist in nx.single_source_shortest_path_length(ico, v).items()
                    if dist == 3})
    assert len(pairs) == 6 and nx.check_planarity(ico)[0]
    verify_map(ico, {v: c for c, pair in enumerate(pairs) for v in pair},
               nx.complete_graph(6))
    bip = nx.complete_bipartite_graph(4, 4)
    ears = bip.copy()
    for v in range(8, 16):
        ears.add_edges_from([(0, v), (v, 4)])
    assert not nx.check_planarity(ears)[0]
    for name, graph, cap, expected in [('RY', ry, 3, 1584), ('K6 double', ico, 3, 60),
                                       ('K44', bip, 4, 40), ('K44 + ears', ears, 4, 64)]:
        increments, full, cost = profile(graph, cap)
        assert full and cost == expected
        print(name, len(graph), graph.number_of_edges(), increments, cost)


def examples():
    graph = block_chain(3)
    for j, expected in enumerate([{3: 19, 4: 2}, {3: 16, 4: 3}, {3: 19, 4: 2}]):
        piece = graph.subgraph(range(14*j, 14*j + 14)).copy()
        assert nx.node_connectivity(piece) == 4 and profile(piece, 4)[0] == expected
        print('piece', j, 'triangles', len(list(short_cycles(piece, 3))), expected)
    print('seam squares', [c for c in short_cycles(graph, 4) if min(c) < 14 <= max(c)])
    for n in [2, 3, 7, 8, 10]:
        graph = block_chain(n)
        verify_map(graph, {v: v % 7 for v in graph}, target())
        inc, full, cost = profile(graph, 4)
        assert full and inc == {3: 16*n + 6, 4: 6*n - 5} and cost == 72*n + 2
        assert nx.node_connectivity(graph) == 4
        print('chain degree', 2*n, inc, 'cost', cost)
    graph = switched_cover(target(), 14, {(0, 3), (0, 5), (1, 3), (1, 5)},
                           {(0, 4), (0, 6), (1, 4), (1, 6)})
    verify_map(graph, {v: v % 7 for v in graph}, target())
    inc, full, cost = profile(graph, 6)
    assert nx.node_connectivity(graph) == 4 and full and cost == 510
    print('rectangle switches', inc, cost)


def screening_bound(graph, budget):
    # A strict lower bound above budget suffices even with generators missing.
    for length in range(4, 9):
        _, full, bound = profile(graph, length)
        if full or bound > budget:
            return 'excluded' if bound > budget else 'passed', bound
    return 'unresolved', bound


def one_swap_test():
    graph = block_chain(7)
    counts = Counter()
    low = None
    local = Counter()
    for edge in target().edges:
        for layers in combinations(range(14), 2):
            candidate = swap_matching(graph, edge, layers)
            verify_map(candidate, {v: v % 7 for v in candidate}, target())
            if not nx.is_connected(candidate):
                counts['disconnected'] += 1
                continue
            triangles = sum(nx.triangles(candidate).values()) // 3
            edge_cap = all(len(candidate[u].keys() & candidate[v].keys()) <= 2
                           for u, v in candidate.edges)
            local['enough triangles'] += triangles >= 120
            local['edge cap'] += edge_cap
            local['both'] += triangles >= 120 and edge_cap
            status, bound = screening_bound(candidate, 504)
            counts[status] += 1
            low = bound if low is None else min(low, bound)
            if status != 'excluded':
                print(status, edge, layers, bound, nx.node_connectivity(candidate))
    print('one swap at degree 14', sorted(counts.items()), 'minimum certified bound', low)
    print('one swap local preconditions', sorted(local.items()))


def double_test():
    base = target()
    chords = [e for e in base.edges if e[0] != 0]
    counts = Counter()
    low = None
    for mask in range(1, 1 << len(chords)):
        swapped = {e for j, e in enumerate(chords) if mask & (1 << j)}
        graph = switched_cover(base, 2, swapped, ())
        status, bound = screening_bound(graph, 72)
        counts[status] += 1
        low = bound if low is None else min(low, bound)
    print('connected doubles', sorted(counts.items()), 'minimum certified bound', low)


def main():
    cli = argparse.ArgumentParser()
    cli.add_argument('--search', action='store_true')
    args = cli.parse_args()
    controls()
    examples()
    planar_blocks()
    if args.search:
        double_test()
        one_swap_test()


if __name__ == '__main__':
    main()
