# greedy densest-subhypergraph peeling: repeatedly delete a minimum-degree vertex; record ratio vs size
import sys, heapq, numpy as np
tag = sys.argv[1]; sizes = [int(x) for x in sys.argv[2].split(',')]
E = np.load('cnf/%s.squares.npy' % tag); P = np.load('cnf/%s.points.npy' % tag); n = int(E.max()) + 1
inc = [[] for _ in range(n)]
for e, row in enumerate(E.tolist()):
    for v in row: inc[v].append(e)
deg = [len(x) for x in inc]; ealive = [True] * len(E); valive = [True] * n
h = [(deg[v], v) for v in range(n)]; heapq.heapify(h)
nv = n; ne = len(E); order = []; hist = []
while h:
    d, v = heapq.heappop(h)
    if not valive[v] or d != deg[v]: continue
    valive[v] = False; nv -= 1; order.append(v)
    for e in inc[v]:
        if ealive[e]:
            ealive[e] = False; ne -= 1
            for w in E[e]:
                w = int(w)
                if valive[w]:
                    deg[w] -= 1; heapq.heappush(h, (deg[w], w))
    hist.append((nv, ne))
hist = np.array(hist)
r = hist[:, 1] / np.maximum(1, hist[:, 0])
for s in [12000, 10000, 8000, 6000, 5000, 4000, 3000, 2000, 1500, 1000, 700, 500, 300, 200, 100]:
    i = np.searchsorted(-hist[:, 0], -s)
    if i < len(hist): print('  keep %d pts: squares %d ratio %.2f' % (hist[i, 0], hist[i, 1], r[i]))
order = np.array(order)
for s in sizes:
    keep = np.zeros(n, bool); keep[order[n - s:]] = True
    m = keep[E].all(1); used = np.unique(E[m]); remap = -np.ones(n, int); remap[used] = np.arange(len(used))
    t = '%s_peel%d' % (tag, s)
    np.save('cnf/%s.squares.npy' % t, remap[E[m]]); np.save('cnf/%s.points.npy' % t, P[used])
    print('saved', t, len(used), int(m.sum()))
