from collections import Counter
from pathlib import Path
import json
import os
import random

os.environ["OMP_NUM_THREADS"] = "1"
import networkx as nx


def cyclic_lift(graph, voltages, degree):
    lift = nx.Graph()
    for u, v in sorted(tuple(sorted(e)) for e in graph.edges):
        shift = voltages.get((u, v), 0)
        for i in range(degree):
            lift.add_edge((u, i), (v, (i + shift) % degree))
    return lift


def triangles_of(graph):
    return [(u, v, w) for u in graph for v in graph[u] if u < v
            for w in graph[u].keys() & graph[v].keys() if v < w]


def surface_data(graph, polygons):
    # Each link component containing an edge gives one normalized vertex.
    links = {u: nx.Graph() for u in graph}
    for u in graph:
        links[u].add_nodes_from(graph[u])
    for t in polygons:
        for i, u in enumerate(t):
            left, right = t[i - 1], t[(i + 1) % len(t)]
            if links[u].has_edge(left, right):
                raise ValueError("two marked faces require the same corner")
            links[u].add_edge(left, right)
    corner = {}
    for u, link in links.items():
        if max(dict(link.degree()).values()) > 2:
            raise ValueError("link degree exceeds two")
        for i, part in enumerate(nx.connected_components(link)):
            if len(part) < len(link) and all(link.degree(v) == 2 for v in part):
                raise ValueError("a proper subcycle fills the link")
            for v in part:
                corner[u, v] = (u, i)
    skeleton = nx.Graph()
    incidence = Counter()
    faces = Counter()
    for t in polygons:
        nodes = [corner[u, t[(i + 1) % len(t)]] for i, u in enumerate(t)]
        faces[nodes[0]] += 1
        for i, node in enumerate(nodes):
            edge = tuple(sorted((node, nodes[i - 1])))
            skeleton.add_edge(*edge)
            incidence[edge] += 1
    boundary = nx.Graph()
    boundary.add_edges_from(e for e, count in incidence.items() if count == 1)
    assert all(d == 2 for _, d in boundary.degree())
    surfaces = []
    grouped_circles = []
    for part in nx.connected_components(skeleton):
        f = sum(faces[v] for v in part)
        chi = len(part) - skeleton.subgraph(part).number_of_edges() + f
        circles = nx.cycle_basis(boundary.subgraph(part))
        grouped_circles.append(circles)
        surfaces.append((f, tuple(sorted(map(len, circles))), 2 - len(circles) - chi))
    return sorted(surfaces), grouped_circles


def across_boundaries(groups, unused):
    for circles in groups:
        labels = [{v for v, sector in circle} for circle in circles]
        for i, left in enumerate(labels):
            for right in labels[i + 1:]:
                if left & right or any((u in left and v in right) or (v in left and u in right)
                                       for u, v in unused):
                    return True
    return False


def alternating_pairs(boundaries, unused_edges=()):
    for circle in sorted(boundaries, key=len, reverse=True):
        start = circle.index(min(circle))
        circle = circle[start:] + circle[:start]
        if circle[1] > circle[-1]:
            circle = circle[:1] + circle[:0:-1]
        visits = {}
        for index, (vertex, sector) in enumerate(circle):
            visits.setdefault(vertex, []).append(index)
        demands = [(u, u, i, j) for u, indices in visits.items()
                   for i in indices for j in indices if i < j]
        for u, v in unused_edges:
            for i in visits.get(u, []):
                for j in visits.get(v, []):
                    demands.append((u, v, min(i, j), max(i, j)))
        for u, v, i, j in demands:
            for x, y, k, l in demands:
                if {u, v}.isdisjoint({x, y}) and i < k < j < l:
                    return len(circle), (u, v, i, j), (x, y, k, l)
    return None


def describe(name, graph, squares=()):
    triangles = triangles_of(graph)
    needed = 8 - 4 * len(graph) + 2 * graph.number_of_edges()
    pieces, groups = surface_data(graph, triangles + list(squares))
    print(name, "V E triangles threshold", len(graph), graph.number_of_edges(),
          len(triangles), needed, "pieces (faces,boundary lengths,Euler genus):", pieces)
    assert len(triangles) >= needed and all(g == 0 for f, circles, g in pieces)
    return pieces, [circle for group in groups for circle in group]


def check_projection(base, graph, degree):
    assert nx.is_connected(graph)
    assert Counter(u for u, i in graph) == {u: degree for u in base}
    for vertex in graph:
        assert sorted(u for u, i in graph[vertex]) == sorted(base[vertex[0]])


def short_squares(graph, degree):
    groups = []
    for cycle in [(1, 3, 2, 4), (1, 5, 2, 6), (3, 5, 4, 6)]:
        group = []
        for i in range(degree):
            path = [(cycle[0], i)]
            for label in cycle[1:] + cycle[:1]:
                path.append(next(v for v in graph[path[-1]] if v[0] == label))
            if path[-1] == path[0]:
                group.append(tuple(path[:-1]))
        groups.append(group)
    return groups


def check_kuratowski(graph):
    planar, witness = nx.check_planarity(graph, counterexample=True)
    assert not planar and all(graph.has_edge(u, v) for u, v in witness.edges)
    while any(d == 2 for _, d in witness.degree()):
        x = next(u for u, d in witness.degree() if d == 2)
        u, v = witness[x]
        assert u != v and not witness.has_edge(u, v)
        witness.remove_node(x)
        witness.add_edge(u, v)
    assert nx.is_isomorphic(witness, nx.complete_bipartite_graph(3, 3))
    print("K3,3 subdivision checked")


def classify(graph, degree):
    ts = triangles_of(graph)
    if len(ts) < 8 * degree + 8:
        return "triangle budget"
    polygons = ts + [q for group in short_squares(graph, degree) for q in group]
    try:
        pieces, groups = surface_data(graph, polygons)
    except ValueError:
        return "link"
    if any(g for f, circles, g in pieces):
        return "genus"
    unused = unused_edges(graph, polygons)
    if across_boundaries(groups, unused):
        return "different circles"
    if alternating_pairs([c for group in groups for c in group], unused):
        return "alternation"
    return "survives"


def unused_edges(graph, polygons):
    marked = {frozenset((t[i-1], x)) for t in polygons for i, x in enumerate(t)}
    return [e for e in graph.edges if frozenset(e) not in marked]


def switch_matching(graph, edge, shift, degree, i, j):
    u, v = edge
    graph.remove_edges_from([((u, k), (v, (shift + k) % degree)) for k in (i, j)])
    graph.add_edges_from([((u, i), (v, (shift + j) % degree)),
                          ((u, j), (v, (shift + i) % degree))])


def day_test(base):
    rim = sorted(e for e in base.edges if 0 not in e)
    shifts = (-1, -1, 0, 0, 0, 1, -1, 1, 0, 1, 1, 0)
    voltages = dict(zip(rim, shifts))
    degree = 14
    seed = cyclic_lift(base, voltages, degree)
    check_projection(base, seed, degree)
    assert not any(short_squares(seed, degree))
    pieces, boundaries = describe("cyclic seed", seed)
    assert pieces == [(126, (42, 56), 0)]
    assert all(any(x == (4, 0) for x, sector in circle) for circle in boundaries)
    selected = sorted({tuple(v for v, i in t) for t in triangles_of(seed)})
    print("base marked triangles", selected, "base pieces", surface_data(base, selected)[0])
    counts = Counter()
    # Up to translation the circular distance of the swapped sheets is 1 through 7.
    for u, v in rim:
        for j in range(1, degree // 2 + 1):
            graph = seed.copy()
            switch_matching(graph, (u, v), voltages[u, v], degree, 0, j)
            counts[classify(graph, degree)] += 1
            if (u, v, j) == (1, 5, 1):
                check_projection(base, graph, degree)
                square_groups = short_squares(graph, degree)
                squares = [q for group in square_groups for q in group]
                unused = unused_edges(graph, triangles_of(graph) + squares)
                print("switched base edge", (u, v), "source sheets", (0, j))
                print("short square counts", [len(g) for g in square_groups])
                _, boundaries = describe("switched cover", graph, squares)
                print("alternating pinches alone", alternating_pairs(boundaries))
                print("including free edges", alternating_pairs(boundaries, unused))
                print("vertex connectivity", nx.node_connectivity(graph))
                check_kuratowski(graph)
    assert sum(counts.values()) == 84
    print("one-switch first obstruction", sorted(counts.items()))
    rng = random.Random(13)
    for degree in [14, 18, 24]:
        seed = cyclic_lift(base, voltages, degree)
        counts = Counter()
        for _ in range(400):
            graph = seed.copy()
            for edge in rng.sample(rim, 2):
                i, j = rng.sample(range(degree), 2)
                switch_matching(graph, edge, voltages[edge], degree, i, j)
            counts[classify(graph, degree)] += 1
        print("two-switch samples", degree, sorted(counts.items()))


def main():
    base = nx.complete_graph(7)
    base.remove_edges_from([(1, 2), (3, 4), (5, 6)])
    day_test(base)

    ico = nx.icosahedral_graph()
    antipode = {v: next(u for u, d in nx.single_source_shortest_path_length(ico, v).items()
                        if d == 3) for v in ico}
    color = {v: min(v, antipode[v]) for v in ico}
    colors = set(color.values())
    assert len(colors) == 6 and all(len(ico[v]) == 5 and
        {color[u] for u in ico[v]} == colors - {color[v]} for v in ico)
    pieces, _ = describe("K6 antipodal", ico)
    assert pieces == [(20, (), 0)]
    k7 = nx.complete_graph(7)
    lower_slope = 2 * k7.number_of_edges() - 4 * len(k7)
    upper_slope = 2 * k7.number_of_edges() // 3
    assert lower_slope == upper_slope == 14
    print("K7: triangle upper bound 14d, threshold 14d+8")

    data = Path(__file__).resolve().parents[2] / "01/p1exec/inputs/ry.json"
    labels, edges = json.loads(data.read_text(encoding="utf-8"))
    ry = nx.Graph(edges)
    local_fail = 0
    for v, label in enumerate(labels):
        expected = set(range(7)) - {label, (label + 3) % 6 if label < 6 else 6}
        assert {labels[u] for u in ry[v]} == expected
        local_fail += len(ry[v]) != len(expected)
    print("RY fibers (native labels)", sorted(Counter(labels).items()),
          "nonbijective stars", local_fail)


if __name__ == "__main__":
    main()
