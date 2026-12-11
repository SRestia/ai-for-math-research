"""Check the corner criterion and exhaust the two labelled double-cover controls."""
import os
os.environ["OMP_NUM_THREADS"] = "1"

import json
from collections import Counter
from itertools import combinations, permutations, product
from pathlib import Path

import networkx as nx


PARTS = ((1, 2), (3, 4), (5, 6))
TRIANGLES = list(product(*PARTS))
PAIRS = [(t, tuple(a + b - v for (a, b), v in zip(PARTS, t)))
         for t in TRIANGLES if t[0] == 1]


def base_k():
    graph = nx.complete_graph(7)
    graph.remove_edges_from(PARTS)
    return graph


def true_cover(base, graph, label):
    return set(label.values()) == set(base) and all(
        Counter(label[w] for w in graph[v]) == Counter(list(base[label[v]]))
        for v in graph)


def triangle_test(graph, emb, label, triangle):
    """Return one tile per middle vertex, or a blocked cycle with its witnesses."""
    lifted = graph.subgraph([v for v in graph if label[v] in triangle])
    assert all(d == 2 for _, d in lifted.degree())
    tiles = []
    for component in nx.connected_components(lifted):
        blocked = {}
        for v in sorted(component):
            u, w = lifted[v]
            rotation = list(emb.neighbors_cw_order(v))
            gap = (rotation.index(u) - rotation.index(w)) % len(rotation)
            if gap not in (1, len(rotation) - 1):
                blocked[label[v]] = v
        middle = next((color for color in triangle if color not in blocked), None)
        if middle is None:
            return None, (len(component), dict(sorted(blocked.items())))
        for v in sorted(component):
            if label[v] == middle:
                u, w = lifted[v]
                tiles.append((u, v, w))
    return tiles, None


def delta_y(graph, triangle, center):
    graph.remove_edges_from(combinations(triangle, 2))
    graph.add_edges_from((center, color) for color in triangle)


def verify_surgery(base, graph, label, selection):
    """Rebuild all matched stars and verify the resulting planar true cover."""
    target, result, new_labels = base.copy(), graph.copy(), dict(label)
    for i, (triangle, tiles) in enumerate(selection):
        assert tiles is not None
        center = ("Y", i)
        delta_y(target, triangle, center)
        chosen = [v for triple in tiles for v in triple]
        assert len(chosen) == len(set(chosen))
        assert set(chosen) == {v for v in graph if label[v] in triangle}
        result.remove_edges_from((u, v) for u, v in graph.edges
                                 if label[u] in triangle and label[v] in triangle)
        for j, triple in enumerate(tiles):
            point = ("Y", i, j)
            new_labels[point] = center
            result.add_edges_from((point, v) for v in triple)
    assert true_cover(target, result, new_labels) and nx.check_planarity(result)[0]


def emulator():
    data = Path(__file__).resolve().parents[2] / "01/p1exec/inputs/ry.json"
    raw_labels, edges = json.loads(data.read_text(encoding="utf-8"))
    convert = (1, 3, 5, 2, 4, 6, 0)
    label = {v: convert[c] for v, c in enumerate(raw_labels)}
    g, base = nx.Graph(), base_k()
    g.add_nodes_from(label)
    g.add_edges_from(edges)
    assert nx.check_planarity(g)[0]
    assert all({label[w] for w in g[v]} == set(base[label[v]]) for v in g)
    repeated = [v for v in g if len(g[v]) > len(base[label[v]])]
    matching = sum(all(sum(label[w] == b for w in g[v]) == 1
                       for v in g if label[v] == a)
                   and all(sum(label[w] == a for w in g[v]) == 1
                           for v in g if label[v] == b) for a, b in base.edges)
    bad_triangles = [t for t in TRIANGLES if any(
        d != 2 for _, d in g.subgraph([v for v in g if label[v] in t]).degree())]
    print("RY", len(g), g.number_of_edges(), "sizes",
          [sum(c == a for c in label.values()) for a in base],
          "repeat", len(repeated), "matching", matching, "non-2-regular", bad_triangles)


def positive():
    g = nx.icosahedral_graph()
    base = nx.complete_graph(6)
    antipodes = sorted({tuple(sorted((u, v))) for u in g
                        for v, d in nx.single_source_shortest_path_length(g, u).items() if d == 3})
    label = {v: c for c, pair in enumerate(antipodes) for v in pair}
    planar, emb = nx.check_planarity(g)
    assert planar and true_cover(base, g, label)
    good = {}
    for t in combinations(base, 3):
        tiles, _ = triangle_test(g, emb, label, t)
        if tiles:
            good[t] = tiles
            verify_surgery(base, g, label, [(t, tiles)])
    pairs = [(t, tuple(sorted(set(base) - set(t)))) for t in good if 0 in t]
    pairs = [(t, s) for t, s in pairs if s in good]
    for t, s in pairs:
        verify_surgery(base, g, label, [(t, good[t]), (s, good[s])])
    print("K6: true planar double cover", antipodes, "good triangles", len(good),
          "good complementary pairs", len(pairs))


def negative():
    c4 = base_k()
    for t, p in zip(PAIRS[0], (7, 8)):
        delta_y(c4, t, p)
    base = c4.copy()
    base.add_edges_from([(3, 5), (4, 6)])
    after = base.copy()
    for t, p in [((7, 3, 5), 9), ((8, 4, 6), 10)]:
        assert base.degree(t[0]) == 3 and all(base.has_edge(a,b) for a,b in combinations(t,2))
        delta_y(after, t, p)
    assert after.degree(7) == after.degree(8) == 2
    for a, b in [(7, 9), (8, 10)]:
        after = nx.contracted_nodes(after, a, b, self_loops=False)
    assert nx.utils.graphs_equal(nx.Graph(after.edges), nx.Graph(c4.edges))
    print("negative control (V,E)", (len(base), base.number_of_edges()),
          "after suppression", (len(after), after.number_of_edges()), "literal C4 edges verified")


def double_cover(base, chords, mask):
    g = nx.Graph()
    switched = {e for i, e in enumerate(chords) if mask & (1 << i)}
    for u, v in sorted(base.edges):
        for s in (0, 1):
            g.add_edge(2*u+s, 2*v+(s ^ ((u,v) in switched)))
    return g


def near_minor(deleted):
    base = base_k()
    base.remove_edges_from(deleted)
    tree = {tuple(sorted(e)) for e in nx.bfs_edges(base, 0, sort_neighbors=sorted)}
    chords = sorted(set(base.edges) - tree)
    pairs = [(t,s) for t,s in PAIRS if all(base.has_edge(a,b)
             for tri in (t,s) for a,b in combinations(tri,2))]
    hist = Counter()
    witness = None
    long_success = 0
    for mask in range(1, 1 << len(chords)):
        g = double_cover(base, chords, mask)
        planar, emb = nx.check_planarity(g)
        if not planar:
            continue
        label = {v:v//2 for v in g}
        assert nx.is_connected(g) and true_cover(base, g, label)
        tests = {t:triangle_test(g, emb, label, t) for pair in pairs for t in pair}
        passing = [(t,s) for t,s in pairs if tests[t][0] and tests[s][0]]
        for t,s in passing:
            verify_surgery(base, g, label, [(t, tests[t][0]), (s, tests[s][0])])
            if any(nx.is_connected(g.subgraph([v for v in g if label[v] in tri])) for tri in (t,s)):
                long_success += 1
        connectivity = nx.node_connectivity(g)
        hist[(connectivity, len(passing))] += 1
        if connectivity >= 4 and not passing and witness is None:
            witness = mask, {t:res[1] for t,res in tests.items() if res[1]}
    print("delete", deleted, "connected masks", (1 << len(chords))-1,
          "eligible pairs", len(pairs), "(connectivity,passing) histogram", sorted(hist.items()),
          "passing with long lift", long_success, "blocked example", witness)


def two_edge_representatives():
    # Degree >= 4 is necessary for a 4-connected cover. Keep one deletion set
    # per base automorphism (permutations of parts and flips within parts).
    base = base_k()
    representatives = set()
    maps = []
    for parts in permutations(PARTS):
        for flips in product((False, True), repeat=3):
            image = [0]
            for part, flip in zip(parts, flips):
                image.extend(reversed(part) if flip else part)
            maps.append(image)
    for edges in combinations(base.edges, 2):
        if any(base.degree(v) - sum(v in e for e in edges) < 4 for v in base):
            continue
        orbit = [tuple(sorted(tuple(sorted((p[u],p[v]))) for u,v in edges)) for p in maps]
        representatives.add(min(orbit))
    return sorted(representatives)


def fourteen_sheet_witness():
    base = base_k()
    base.remove_edges_from(((0, 1), (0, 2)))
    flips = [(1, 4), (1, 6), (2, 4), (2, 5)]
    seed = double_cover(base, flips, 15)
    octa = seed.subgraph(range(2, 14))
    assert nx.is_isomorphic(octa, nx.line_graph(nx.cubical_graph()))
    planar, emb = nx.check_planarity(seed)
    assert planar
    face_at = {}
    seen = set()
    for u in emb:
        for v in emb.neighbors_cw_order(u):
            if (u, v) in seen:
                continue
            face = tuple(emb.traverse_face(u, v, seen))
            for a, b in zip(face, face[1:] + face[:1]):
                face_at[a, b] = face
    dual = nx.Graph()
    for u, v in seed.edges:
        dual.add_edge(face_at[u,v], face_at[v,u])
    distances = dict(nx.all_pairs_shortest_path_length(dual))
    squares = [f for f in dual if len(f) == 4]
    f, h = max(((f,h) for f in squares for h in squares),
               key=lambda pair: distances[pair[0]][pair[1]])
    path = nx.shortest_path(dual, f, h)
    steps = set(zip(path, path[1:]))
    shift = {}
    large = nx.Graph()
    for u,v in seed.edges:
        sides = face_at[u,v], face_at[v,u]
        voltage = int(sides in steps) - int(sides[::-1] in steps)
        if voltage:
            shift[u,v] = voltage
        for j in range(7):
            large.add_edge(7*u+j, 7*v+(j+voltage)%7)
    label = {v:v//14 for v in large}
    planar, rot = nx.check_planarity(large)
    assert planar and true_cover(base, large, label)
    seen = set()
    lengths = Counter()
    for u in rot:
        for v in rot.neighbors_cw_order(u):
            if (u,v) not in seen:
                face = rot.traverse_face(u, v, seen)
                lengths[len(face)] += 1
    assert all(n == 3 or n % 3 for n in lengths)
    conn = nx.node_connectivity(large)
    assert conn == 4
    failures = {}
    for t in TRIANGLES:
        _, witness = triangle_test(large, rot, label, t)
        if witness:
            failures[t] = witness[0]
    assert all(t in failures or s in failures for t,s in PAIRS)
    print("14-sheet control:", len(large), large.number_of_edges(), "connectivity", conn,
          "face lengths", dict(lengths), "oriented shifts", shift,
          "blocked triangles and witness lengths", failures)


if __name__ == "__main__":
    emulator()
    positive()
    negative()
    for deleted in [((0,1),), ((1,3),)] + two_edge_representatives():
        near_minor(deleted)
    fourteen_sheet_witness()
