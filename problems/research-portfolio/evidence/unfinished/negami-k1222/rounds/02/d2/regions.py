"""Double-cover deletion controls and two independent regional balance tests."""
from collections import Counter, defaultdict
import networkx as nx
from check_x1 import SPOKES, RIM, test_lift


def double_lift(deleted, word):
    edges = [e for e in SPOKES+RIM if e != deleted]
    tree = nx.utils.UnionFind(range(7))
    graph = nx.Graph()
    match = []
    j = 0
    for a,b in edges:
        if tree[a] != tree[b]:
            tree.union(a,b)
            z = 0
        else:
            z = (word >> j) & 1
            j += 1
        match.append((z,1^z))
        for s in (0,1):
            graph.add_edge(2*a+s,2*b+(s^z))
    assert j == 11
    return graph,edges,match


def regional_tests(graph, embedding, a, b):
    # Enumerate original faces, then merge across all erased edges.
    darts = {}
    for u,v in graph.edges:
        for edge in ((u,v),(v,u)):
            if edge in darts:
                continue
            face = embedding.traverse_face(*edge)
            label = len(darts)
            for x,y in zip(face,face[1:]+face[:1]):
                darts[x,y] = label
    regions = nx.utils.UnionFind(darts.values())
    for u,v in graph.edges:
        if u//2 in (a,b) or v//2 in (a,b):
            regions.union(darts[u,v],darts[v,u])
    counts = Counter()
    for v in graph.nodes:
        if v//2 in (a,b):
            d = darts[v,next(iter(graph[v]))]
            counts[regions[d]] += 1 if v//2 == a else -1
    direct = not any(counts.values())

    ordinary = graph.subgraph(v for v in graph if v//2 not in (0,a,b))
    components = {v:i for i,vs in enumerate(nx.connected_components(ordinary)) for v in vs}
    adj = defaultdict(list)
    for s in (0,1):
        rot = list(embedding.neighbors_cw_order(s))
        start = next(i for i,v in enumerate(rot) if v//2 == a)
        rot = rot[start+1:]+rot[:start]
        stop = next(i for i,v in enumerate(rot) if v//2 == b)
        for i,v in enumerate(rot):
            if i != stop:
                c = 2+components[v]
                z = int(i < stop)
                adj[s].append((c,z))
                adj[c].append((s,-z))
    h = {}
    exact = True
    for start in adj:
        if start in h:
            continue
        h[start] = 0
        queue = [start]
        for u in queue:
            for v,z in adj[u]:
                if v not in h:
                    h[v] = h[u]+z
                    queue.append(v)
                exact &= h[v] == h[u]+z
    assert exact == direct
    return direct,tuple(sorted(v for v in counts.values() if v)),len(set(components.values()))


def run():
    for deleted in [(1,3),(0,1)]:
        total=0
        first=None
        hist=Counter()
        for word in range(1,2048):
            graph,edges,match=double_lift(deleted,word)
            planar,embedding=nx.check_planarity(graph)
            if planar:
                total+=1
                if first is None:
                    first=word
                    if deleted==(1,3):
                        twisted=[e for e,p in zip(edges,match) if p[0]]
                        print('planar double example, nonidentity rim matches',twisted)
                        # A second sphere double lift, twisted on exactly one cycle edge.
                        cycle=nx.cycle_basis(graph)[0]
                        seam=frozenset(cycle[:2])
                        p4=[]
                        lifted=nx.Graph()
                        for (a,b),perm in zip(edges,match):
                            matching=[]
                            for s in range(4):
                                v=2*a+s//2
                                w=2*b+perm[s//2]
                                t=2*perm[s//2]+((s%2)^int(frozenset((v,w))==seam))
                                matching.append(t)
                                lifted.add_edge(4*a+s,4*b+t)
                            p4.append(matching)
                        assert nx.is_connected(lifted) and nx.check_planarity(lifted)[0]
                        assert test_lift(edges,p4,4)=='consistent'
                        print('planar connected fourfold, seam in double',sorted(seam))
                if deleted==(1,3):
                    assert test_lift(edges,match,2)=='consistent'
                    hist[regional_tests(graph,embedding,*deleted)]+=1
        print('deleted',deleted,'planar covers',total,'first mask',first,'regions',dict(hist),flush=True)
        assert total > 0
    # A connected double cover of the apex star plus the single rim edge 24.
    h=nx.Graph()
    for s in (0,1):
        for c in range(1,7):
            h.add_edge(s,2*c+s)
    h.add_edge(4,9)
    h.add_edge(5,8)
    planar,emb=nx.check_planarity(h)
    assert planar
    # The leaves 1 and 3 can be placed consecutively in both rotations.
    rot=emb.get_data()
    for s in (0,1):
        leaves=[2+s,6+s]
        rot[s]=leaves+[v for v in rot[s] if v not in leaves]
    emb=nx.PlanarEmbedding()
    emb.set_data(rot)
    emb.check_structure()
    print('positive balance control',regional_tests(h,emb,1,3))


if __name__=='__main__':
    run()
