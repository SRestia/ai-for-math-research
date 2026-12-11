"""Construct or check sheet-star patch certificates. Run with Python -B."""
import argparse
import json
import os
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
import networkx as nx


HERE = Path(__file__).resolve().parent
CERT = HERE / "certificates.json"
RY = HERE.parent.parent / "01" / "p1exec" / "inputs" / "ry.json"
OCT = tuple((u, v) for u, v in combinations(range(1, 7), 2)
            if (u - 1) // 2 != (v - 1) // 2)
INNER = {(1, 3), (1, 5), (2, 3), (2, 5)}
GROUP_A = {1, 4, 5}


def check(truth, label):
    if not truth:
        raise ValueError(label)


def patch(blocks, inner, destination):
    graph = nx.Graph()
    for block in range(blocks):
        offset = 7 * block
        graph.add_edges_from((offset, offset + i) for i in range(1, 7))
    for u, v in OCT:
        if (u, v) in inner:
            graph.add_edge(u, v)
        else:
            for x, y in ((u, v), (v, u)):
                graph.add_edge(x, 7 * destination(x, y) + y)
    return graph


def from_mask(mask):
    return {e for i, e in enumerate(OCT) if mask & (1 << i)}


def representatives():
    maps = []
    for perm in permutations(range(1, 7)):
        images = [tuple(sorted((perm[u - 1], perm[v - 1]))) for u, v in OCT]
        if set(images) == set(OCT):
            maps.append([OCT.index(e) for e in images])
    seen = set()
    reps = []
    for mask in range(1 << len(OCT)):
        if mask in seen:
            continue
        reps.append(mask)
        seen.update(sum(1 << new for old, new in enumerate(mapping)
                        if mask & (1 << old)) for mapping in maps)
    check(len(maps) == 48 and len(seen) == 4096 and len(reps) == 144, "orbits")
    return reps


def build(reps):
    forbidden = {}
    for mask in reps:
        graph = patch(2, from_mask(mask), lambda x, y: 1)
        planar, subgraph = nx.check_planarity(graph, counterexample=True)
        check(not planar, f"unexpected planar mask {mask}")
        forbidden[str(mask)] = sorted(sorted(e) for e in subgraph.edges())
    good = patch(3, INNER, lambda x, y: 1 if x in GROUP_A else 2)
    planar, embedding = nx.check_planarity(good)
    check(planar, "two-neighbour witness")
    return {"one_or_zero": forbidden,
            "two_rotation": [list(embedding.neighbors_cw_order(v)) for v in range(21)]}


def check_subdivision(graph, edges):
    sub = nx.Graph()
    for u, v in edges:
        check(graph.has_edge(u, v) and not sub.has_edge(u, v), "subgraph edge")
        sub.add_edge(u, v)
    check(nx.is_connected(sub), "subdivision connected")
    for v in [x for x, degree in sub.degree() if degree == 2]:
        a, b = sub[v]
        check(not sub.has_edge(a, b), "collapsed parallel edge")
        sub.remove_node(v)
        sub.add_edge(a, b)
    n = len(sub)
    is_k5 = n == 5 and all(d == 4 for _, d in sub.degree())
    is_k33 = n == 6 and all(d == 3 for _, d in sub.degree()) and nx.is_bipartite(sub)
    check(is_k5 or is_k33, "forbidden subdivision")
    return "K5" if is_k5 else "K3,3"


def check_rotation(graph, rotation):
    check(nx.is_connected(graph) and len(graph) == len(rotation), "rotation vertices")
    successor = {}
    for v, ring in enumerate(rotation):
        check(len(ring) == len(graph[v]) and set(ring) == set(graph[v]), "rotation")
        for i, u in enumerate(ring):
            successor[u, v] = (v, ring[(i + 1) % len(ring)])
    todo = set(successor)
    faces = 0
    while todo:
        start = dart = min(todo)
        while dart in todo:
            todo.remove(dart)
            dart = successor[dart]
        check(dart == start, "facial orbit")
        faces += 1
    check(len(graph) - graph.number_of_edges() + faces == 2, "sphere Euler")
    return faces


def check_patch_cover(graph):
    base = patch(1, set(OCT), None)
    for v in graph:
        colors = [u % 7 for u in graph[v]]
        check(len(colors) == len(set(colors)) and set(colors) <= set(base[v % 7]),
              "partial matching")
        if v < 7:
            check(set(colors) == set(base[v]), "unsaturated root")


def controls():
    labels, edges = json.loads(RY.read_text(encoding="utf-8"))
    graph = nx.Graph()
    graph.add_nodes_from(range(len(labels)))
    graph.add_edges_from(edges)
    for v, color in enumerate(labels):
        forbidden = {color, (color + 3) % 6 if color < 6 else 6}
        check({labels[u] for u in graph[v]} == set(range(7)) - forbidden, "RY onto")
    planar, _ = nx.check_planarity(graph)
    check(planar and nx.is_connected(graph), "RY planar connected")
    apex = [v for v, color in enumerate(labels) if color == 6]
    print("RY", len(graph), len(edges), "apex degree histogram",
          dict(sorted(Counter(graph.degree(v) for v in apex).items())))

    # The two pentagonal belts and poles of the icosahedron.
    cover = nx.Graph()
    for i in range(5):
        a, b = i + 1, (i + 1) % 5 + 1
        cover.add_edges_from([(0, a), (a, b), (a, a + 5), (b, a + 5),
                              (a + 5, b + 5), (11, a + 5)])
    colors = [0, 1, 2, 3, 4, 5, 4, 5, 1, 2, 3, 0]
    owner = {}
    for block, root in enumerate((0, 11)):
        for v in (root, *cover[root]):
            check(v not in owner, "overlapping K6 blocks")
            owner[v] = block
    check(set(owner) == set(cover), "K6 blocks cover")
    check(nx.check_planarity(cover)[0] and nx.is_connected(cover), "K6 plane")
    for v in cover:
        check(sorted(colors[u] for u in cover[v]) == sorted(set(range(6)) - {colors[v]}),
              "K6 local bijection")
    quotient_edges = {tuple(sorted((owner[u], owner[v]))) for u, v in cover.edges()
                      if owner[u] != owner[v]}
    check(quotient_edges == {(0, 1)}, "K6 quotient")
    print("K6", len(cover), cover.number_of_edges(), "quotient degrees 1,1")
    # Lower and upper edge counts in a closed star of blocks for K17.
    margins = [272 - 45 + 16 * t - (51 * (1 + t) - 6) for t in range(6)]
    check(min(margins) > 0, "K17 planar sparsity obstruction")
    print("K17 edge-count excess at t=0..5", margins)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--build", action="store_true", help="regenerate certificates.json")
    args = parser.parse_args()
    reps = representatives()
    if args.build:
        data = build(reps)
        CERT.write_text(json.dumps(data, separators=(",", ":")) + "\n", encoding="utf-8")
    data = json.loads(CERT.read_text(encoding="utf-8"))
    records = data["one_or_zero"]
    check(set(records) == {str(m) for m in reps}, "certificate index")
    counts = Counter(check_subdivision(patch(2, from_mask(m), lambda x, y: 1),
                                      records[str(m)]) for m in reps)
    print("one or zero: 4096 masks, 144 orbits", dict(counts))
    witness = patch(3, INNER, lambda x, y: 1 if x in GROUP_A else 2)
    check_patch_cover(witness)
    f = check_rotation(witness, data["two_rotation"])
    print("two neighbours: V E F", len(witness), witness.number_of_edges(), f)
    controls()


if __name__ == "__main__":
    main()
