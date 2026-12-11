"""Reproduce the monodromy and rotation-system tests in answer.md."""
import os
os.environ["OMP_NUM_THREADS"] = "1"

import json
from collections import Counter, defaultdict
from pathlib import Path

import networkx as nx


TORUS = {
    0: [5, 3, 1, 6, 2, 4], 1: [3, 6, 4, 5, 0],
    2: [3, 5, 4, 0, 6], 3: [1, 0, 5, 2, 6],
    4: [2, 5, 1, 6, 0], 5: [4, 2, 3, 0, 1],
    6: [4, 1, 3, 2, 0],
}
# Lowercase is inverse. Apply letters from left to right.
WORDS = {(1, 6): "A", (3, 6): "A", (3, 2): "A", (5, 2): "A",
         (5, 4): "A", (1, 4): "B", (5, 1): "Ab", (6, 4): "aB"}
WORDS.update({(v, u): w[::-1].swapcase() for (u, v), w in list(WORDS.items())})


def act(word, i, z, q):
    for letter in word:
        if letter == "A":
            i, z = i + 1, 2 * z
        elif letter == "a":
            i, z = i - 1, 4 * z
        elif letter == "B":
            i, z = i + 3, z + 1
        elif letter == "b":
            i, z = i - 3, z - 1
    return i % q, z % 7


def witness(q):
    rotations = {}
    for u, neighbors in TORUS.items():
        for i in range(q):
            for z in range(7):
                rotations[u, i, z] = [
                    (v, *act(WORDS.get((u, v), ""), i, z, q)) for v in neighbors
                ]
    return rotations, {x: x[0] for x in rotations}


def faces(rot):
    unused = {(u, v) for u, nbrs in rot.items() for v in nbrs}
    lengths = Counter()
    while unused:
        first = u, v = next(iter(unused))
        length = 0
        while True:
            unused.remove((u, v))
            length += 1
            nbrs = rot[v]
            u, v = v, nbrs[(nbrs.index(u) - 1) % len(nbrs)]
            if (u, v) == first:
                break
        lengths[length] += 1
    return dict(sorted(lengths.items()))


def bouquet(graph, rot):
    """Contract a spanning tree as oriented vertex discs. Return chord indices
    and the binary intersection form on fundamental cycles."""
    tree = list(nx.bfs_edges(graph, next(iter(graph))))
    discs = {u: [(u, v) for v in nbrs] for u, nbrs in rot.items()}
    for u, v in reversed(tree):
        left, right = discs[u], discs.pop(v)
        i, j = left.index((u, v)), right.index((v, u))
        discs[u] = left[i + 1:] + left[:i] + right[j + 1:] + right[:j]
    rim, = discs.values()
    positions = {dart: i for i, dart in enumerate(rim)}
    chords = [(i, positions[v, u]) for i, (u, v) in enumerate(rim)
              if i < positions[v, u]]
    dart_bits = {}
    rows = []
    for k, (i, j) in enumerate(chords):
        dart_bits[rim[i]] = dart_bits[rim[j]] = 1 << k
        rows.append(sum(1 << h for h, (a, b) in enumerate(chords)
                        if (i < a < j) != (i < b < j)))
    return dart_bits, rows


def insert(basis, x):
    while x:
        k = x.bit_length() - 1
        if k not in basis:
            basis[k] = x
            return
        x ^= basis[k]


def binary_rank(rows):
    basis = {}
    for row in rows:
        insert(basis, row)
    return len(basis)


def product(x, rows):
    result = 0
    while x:
        low = x & -x
        result ^= rows[low.bit_length() - 1]
        x ^= low
    return result


def report(name, rot, projection, detailed=False):
    graph = nx.Graph(rot)
    assert nx.is_connected(graph)
    base = nx.Graph()
    base.add_edges_from((projection[u], projection[v]) for u, v in graph.edges)
    fibers = defaultdict(list)
    transitions = {}
    for u in graph:
        v = projection[u]
        fibers[v].append(u)
        transitions[u] = {projection[w]: w for w in rot[u]}
        assert len(rot[u]) == len(transitions[u]) and set(transitions[u]) == set(base[v])
        assert all(u in rot[w] for w in rot[u])
    degrees = {len(f) for f in fibers.values()}
    d, = degrees
    bits, rows = bouquet(graph, rot)
    cycles = list(nx.simple_cycles(base))
    span = {}
    components = 0
    for cycle in cycles:
        pending = set(fibers[cycle[0]])
        while pending:
            start = u = next(iter(pending))
            mask = 0
            while True:
                pending.remove(u)
                for label in cycle[1:] + cycle[:1]:
                    w = transitions[u][label]
                    mask ^= bits.get((u, w), 0)
                    u = w
                if u == start:
                    break
            insert(span, mask)
            components += 1
    vectors = list(span.values())
    gram = []
    duals = []
    for x in vectors:
        dual = product(x, rows)
        duals.append(dual)
        gram.append(sum(((dual & y).bit_count() % 2) << i for i, y in enumerate(vectors)))
    face_counts = faces(rot)
    genus = (2 - len(graph) + graph.number_of_edges() - sum(face_counts.values())) // 2
    rank = binary_rank(gram)
    assert binary_rank(rows) == 2 * genus
    bound = 2 * graph.number_of_edges() - 4 * len(graph) + 8
    print(name, dict(d=d, V=len(graph), E=graph.number_of_edges(), faces=face_counts,
                     F3_min=bound, base_cycles=len(cycles), lifts=components,
                     W_dim=len(span), W_form_rank=rank,
                     W_image_in_surface=binary_rank(duals), genus=genus,
                     planar=nx.check_planarity(graph)[0]))
    if detailed:
        print("vertex_connectivity", nx.node_connectivity(graph))
    return rank, face_counts, bound


def positive():
    graph = nx.icosahedral_graph()
    planar, embedding = nx.check_planarity(graph)
    assert planar
    projection = {}
    for u in graph:
        if u not in projection:
            v, = [v for v, d in nx.single_source_shortest_path_length(graph, u).items() if d == 3]
            projection[u] = projection[v] = len(projection) // 2
    return embedding.get_data(), projection


def emulator():
    path = Path(__file__).resolve().parents[2] / "01/p1exec/inputs/ry.json"
    colors, edges = json.loads(path.read_text(encoding="utf8"))
    graph = nx.Graph(edges)
    base = nx.Graph((colors[u], colors[v]) for u, v in edges)
    nonbijective = []
    for u in graph:
        counts = Counter(colors[v] for v in graph[u])
        assert set(counts) == set(base[colors[u]])
        if max(counts.values()) > 1:
            nonbijective.append((u, colors[u], dict(counts)))
    print("RY", len(colors), len(edges), "planar", nx.check_planarity(graph)[0],
          "fiber_sizes", sorted(Counter(colors).items()), "nonbijective", len(nonbijective),
          "example", min(nonbijective, key=lambda row: row[0]))


if __name__ == "__main__":
    print("base_torus_faces", faces(TORUS))
    homology = set()
    for c in nx.simple_cycles(nx.Graph(TORUS)):
        word = "".join(WORDS.get((u, v), "") for u, v in zip(c, c[1:] + c[:1]))
        x, y = word.count("A") - word.count("a"), word.count("B") - word.count("b")
        homology.add(max((x, y), (-x, -y)))
    print("homology_up_to_sign", sorted(homology))
    assert all((x + 3*y) % 4 for x, y in homology if (x, y) != (0, 0))
    emulator()
    r, f, b = report("K6", *positive())
    assert r == 0 and f == {3: 20} and b == 20
    # K7 in its cyclic torus triangulation.
    k7 = {u: [(u+i) % 7 for i in (1, 3, 2, -1, -3, -2)] for u in range(7)}
    r, f, b = report("K7", k7, {u: u for u in k7})
    assert r == 2 and f == {3: 14} and b == 22
    r, f, b = report("K", *witness(4), detailed=True)
    assert r == 0 and f[3] == 280 and b == 232
