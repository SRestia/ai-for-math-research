import sys, numpy as np
tag = sys.argv[1]
E = np.load('cnf/%s.squares.npy' % tag); n = int(E.max()) + 1
P = np.load('cnf/%s.points.npy' % tag)
deg = np.bincount(E.ravel(), minlength=n)
print(tag, 'n', n, 'm', len(E), 'deg: min %d median %d mean %.1f max %d' % (deg.min(), np.median(deg), deg.mean(), deg.max()))
for k in [int(x) for x in sys.argv[2].split(',')]:
    alive = np.ones(len(E), bool); 
    while True:
        d = np.bincount(E[alive].ravel(), minlength=n)
        bad = (d[E] < k).any(1) & alive
        if not bad.any(): break
        alive &= ~bad
    used = np.unique(E[alive]) if alive.any() else np.zeros(0, int)
    print('  %d-core: pts %d squares %d ratio %.2f' % (k, len(used), alive.sum(), alive.sum() / max(1, len(used))))
    if len(used) and len(sys.argv) > 3:
        remap = -np.ones(n, int); remap[used] = np.arange(len(used))
        t = '%s_core%d' % (tag, k)
        np.save('cnf/%s.squares.npy' % t, remap[E[alive]]); np.save('cnf/%s.points.npy' % t, P[used])
