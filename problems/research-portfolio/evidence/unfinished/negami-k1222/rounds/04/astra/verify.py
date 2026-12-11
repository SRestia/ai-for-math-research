"""Exact checks for answer.md. Run with python -B verify.py."""
import argparse
import itertools
import json
import math
import os
from collections import Counter
from functools import lru_cache
from pathlib import Path

os.environ["OMP_NUM_THREADS"] = "1"
V = tuple(range(1, 7))
PAIRS = ((1, 2), (3, 4), (5, 6))
E = tuple(e for e in itertools.combinations(V, 2) if e not in PAIRS)
T = tuple(itertools.product(*PAIRS))
SPLITS = tuple(
    (((a,b),(c,d)), ((a,c),(b,d)), ((a,d),(b,c)))
    for a,b,c,d in itertools.combinations(V, 4)
)


def three_partition(passes):
    return any(all(passes(x,y) or passes(y,x) for x,y in splits)
               for splits in SPLITS)


def restriction(n, voltage, colors):
    """Vertex potentials in a spanning tree and index of the closed-walk subgroup."""
    edges = [(a,b,voltage[a,b]) for a,b in E if a in colors and b in colors]
    h = {min(colors): 0}
    for _ in colors:
        for a,b,z in edges:
            if a in h:
                h.setdefault(b, h[a]+z)
            if b in h:
                h.setdefault(a, h[b]-z)
    assert len(h) == len(colors)
    return h, math.gcd(n, *(h[b]-h[a]-z for a,b,z in edges))


def parity_enumeration():
    count = Counter()
    for bits in itertools.product(range(2), repeat=12):
        voltage = dict(zip(E,bits))
        good = {ab for ab in E
                if restriction(2,voltage,set(V)-set(ab))[1] == 1}
        covered = three_partition(lambda ab,cd: ab in good)
        flat = restriction(2,voltage,V)[1] == 2
        count[flat, covered] += 1
    assert count == {(True,False):32, (False,True):4064}
    return count


def partition_test(n, voltage):
    @lru_cache(None)
    def components(ab):
        colors = set(V)-set(ab)
        h, index = restriction(n,voltage,colors)
        # Ordinary components are labelled by (layer-h[color]) mod index.
        parent = list(range(index))
        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        step = math.gcd(n,voltage[ab])
        for s in range(n):
            if s % step:
                islands = [(s-h[v]) % index for v in colors]
                for i in islands[1:]:
                    parent[root(i)] = root(islands[0])
        return {v:root(-h[v] % index) for v in colors}
    def passes(ab,cd):
        if ab not in E:
            return False
        labels = components(ab)
        return labels[cd[0]] == labels[cd[1]]
    return three_partition(passes)


def flat_examples(n):
    # Fix h[1]=0, use all remaining offsets.
    count = Counter()
    for rest in itertools.product(range(n), repeat=5):
        h = dict(zip(V, (0,)+rest))
        if math.gcd(n,*rest) != 1:
            continue
        voltage = {(a,b):(h[b]-h[a]) % n for a,b in E}
        # With Q of index 0, an apex must meet each triple component of Q.
        mods = [(h[a],math.gcd(n,h[b]-h[a],h[c]-h[a])) for a,b,c in T]
        face = any(all((s-r) % g == 0 for r,g in mods) for s in range(n))
        split = all(h[a]%2 != h[b]%2 for a,b in PAIRS)
        assert face != split
        if split:
            assert partition_test(n,voltage)
        count["partition" if split else "winding"] += 1
    return count


def exact_system(n, voltage, use_b, window=None, certify=False):
    """GF(2) elimination on the rows in the question, RHS at bit zero."""
    base_edges = tuple((0,a) for a in V)+E
    index = {}
    pivots = {}
    history = {}
    originals = {}
    def variable(edge, vertex):
        pair = edge,vertex
        if pair not in index:
            index[pair] = len(index)+1
        return index[pair]
    for ei, (a,b) in enumerate(base_edges):
        for fi, (c,d) in enumerate(base_edges[:ei]):
            disjoint = len({a,b,c,d}) == 4
            if not disjoint and not (use_b and a == c == 0):
                continue
            layers = range(n if window is None else window)
            for s,t in itertools.product(layers,repeat=2):
                if not disjoint and s == t:
                    continue
                if window is not None and (s+voltage.get((a,b),0) not in layers or
                                           t+voltage.get((c,d),0) not in layers):
                    continue
                i,j = a*n+s, b*n+(s+voltage.get((a,b),0))%n
                k,l = c*n+t, d*n+(t+voltage.get((c,d),0))%n
                row = int((i<k<j) != (i<l<j))
                for e,v in ((ei*n+s,k),(ei*n+s,l),(fi*n+t,i),(fi*n+t,j)):
                    row ^= 1 << variable(e,v)
                if certify:
                    key = (ei,s,fi,t)
                    originals[key] = row
                    parents = []
                while row > 1:
                    lead = row.bit_length()-1
                    if lead not in pivots:
                        pivots[lead] = row
                        if certify:
                            history[lead] = (key,parents)
                        break
                    if certify:
                        parents.append(lead)
                    row ^= pivots[lead]
                if row == 1:
                    if certify:
                        support = [key]
                        active = set(parents)
                        for pivot,(key,parents) in reversed(history.items()):
                            if pivot in active:
                                active.remove(pivot)
                                support.append(key)
                                active.symmetric_difference_update(parents)
                        check = 0
                        for key in support:
                            check ^= originals[key]
                        assert not active and check == 1
                        return support
                    return False
    if certify:
        solution = 0
        for lead,row in sorted(pivots.items()):
            if ((solution & row).bit_count() % 2) != (row & 1):
                solution |= 1 << lead
        masks = [[0]*n for _ in base_edges]
        for (edge,vertex),pos in index.items():
            if (solution >> pos) & 1:
                masks[edge//n][edge%n] |= 1 << vertex
        return [[hex(mask) for mask in record] for record in masks]
    return True


BASE = tuple((0,a) for a in V)+E
GAINS = (5,7,2,3,7,1,4,1,1,2,3,8)
VOLTAGE = dict(zip(E,GAINS))
DATA = Path(__file__).with_name("witness.json")


def make_witness():
    return dict(base_edges=BASE, ordinary_gains=GAINS,
                a_solution_mod8_hex=exact_system(8,VOLTAGE,False,certify=True),
                window5_rows=exact_system(5,VOLTAGE,True,window=5,certify=True))


def endpoints(edge, layer, n):
    a,b = BASE[edge]
    return ((a,layer),(b,(layer+VOLTAGE.get((a,b),0)) % n))


def independent_check(data):
    assert tuple(map(tuple,data["base_edges"])) == BASE
    assert tuple(data["ordinary_gains"]) == GAINS
    masks = [[int(x,16) for x in record] for record in data["a_solution_mod8_hex"]]
    def crosses(pair1,pair2):
        labeled = sorted([(v,0) for v in pair1]+[(v,1) for v in pair2])
        return [bit for _,bit in labeled] in ([0,1,0,1],[1,0,1,0])
    checked = 0
    for e,f in itertools.combinations(range(18),2):
        if set(BASE[e]) & set(BASE[f]):
            continue
        for s,t in itertools.product(range(8),repeat=2):
            pe,pf = endpoints(e,s,8),endpoints(f,t,8)
            value = sum((masks[e][s] >> (8*c+j)) & 1 for c,j in pf)
            value += sum((masks[f][t] >> (8*c+j)) & 1 for c,j in pe)
            assert value % 2 == crosses(pe,pf)
            checked += 1
    degrees = Counter()
    rhs = b_count = 0
    rows = data["window5_rows"]
    assert len(set(map(tuple,rows))) == len(rows)
    for e,s,f,t in rows:
        assert 0 <= f < e < 18 and 0 <= s < 5 and 0 <= t < 5
        assert s+VOLTAGE.get(BASE[e],0) < 5 and t+VOLTAGE.get(BASE[f],0) < 5
        pe,pf = endpoints(e,s,8),endpoints(f,t,8)
        assert set(pe).isdisjoint(pf)
        common = set(BASE[e]) & set(BASE[f])
        if common:
            assert common == {0} and s != t
            b_count += 1
        for v in pf:
            degrees[e,s,v] += 1
        for v in pe:
            degrees[f,t,v] += 1
        rhs ^= crosses(pe,pf)
    assert all(d % 2 == 0 for d in degrees.values()) and rhs == 1
    assert (checked,len(rows),b_count) == (4992,144,42)
    return checked,len(rows)-b_count,b_count


def partition_bfs():
    """Directly delete vertices in the 56-vertex graph; use no voltage subgroup test."""
    adj = {(v,s):set() for v in range(7) for s in range(8)}
    for e in range(18):
        for t in range(8):
            x,y = endpoints(e,t,8)
            adj[x].add(y)
            adj[y].add(x)
    @lru_cache(None)
    def passes(ab,cd):
        if ab not in VOLTAGE:
            return False
        orbit = {(i*VOLTAGE[ab]) % 8 for i in range(8)}
        c,d = cd
        reachable = {(c,0)}
        todo = list(reachable)
        while todo:
            v = todo.pop()
            for w in adj[v]-reachable:
                if w[0] in ab or (w[0] == 0 and w[1] in orbit):
                    continue
                reachable.add(w)
                todo.append(w)
        return (d,0) in reachable
    counts = Counter(sum(passes(a,b) or passes(b,a) for a,b in splits)
                     for splits in SPLITS)
    assert counts[3] == 0 and sum(counts.values()) == 15
    return counts


def check_two_paths():
    # Each token cs denotes the vertex (ordinary/apex colour c, layer s).
    paths = [
        ("10 63 03 13 66 06 16 61 20","30 51 01 31 52 02 32 53 40"),
        ("10 63 03 13 30","20 54 04 44 57 07 27 40"),
        ("10 52 02 42 13 03 53 40","20 61 01 21 30"),
    ]
    edges = {frozenset(endpoints(e,s,8)) for e in range(18) for s in range(8)}
    ends = [((1,2),(3,4)),((1,3),(2,4)),((1,4),(2,3))]
    for words,pairs in zip(paths,ends):
        used = []
        for word,(a,b) in zip(words,pairs):
            path = [tuple(map(int,w)) for w in word.split()]
            assert (path[0],path[-1]) == ((a,0),(b,0))
            assert len(path) == len(set(path)) and (0,0) not in path
            assert all(frozenset(edge) in edges for edge in zip(path,path[1:]))
            used.append({(c,-1 if c else s) for c,s in path})
        assert used[0].isdisjoint(used[1])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--regenerate",action="store_true",help="Rebuild witness.json")
    if parser.parse_args().regenerate:
        DATA.write_text(json.dumps(make_witness(),separators=(",",":"))+"\n",
                        encoding="utf8")
    print("Verified equations at fold 8; A and B rows of dependency:",
          independent_check(json.loads(DATA.read_text(encoding="utf8"))))
    print("Number of passing partitions per four colours at fold 8:", partition_bfs())
    check_two_paths()
    print("Parity enumeration (flat, connected-remainder test):",parity_enumeration())
    for n in (4,8):
        print("Flat potentials:", n, flat_examples(n))
    for n in (8,16,32,64):
        assert not partition_test(n,VOLTAGE) and restriction(n,VOLTAGE,V)[1] == 4

