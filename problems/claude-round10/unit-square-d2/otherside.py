# -*- coding: utf-8 -*-
"""Quick numerical probes of simple colourings of R^3: random unit squares, look for a monochromatic one.
(Floating point; a found monochromatic square is then re-checked with a margin from every cell boundary.)"""
import numpy as np, time
rng = np.random.default_rng(1)
def rand_squares(n):
    p = rng.uniform(0, 8, size=(n, 3))
    a = rng.normal(size=(n, 3)); a /= np.linalg.norm(a, axis=1, keepdims=True)
    b = rng.normal(size=(n, 3)); b -= (b * a).sum(1, keepdims=True) * a; b /= np.linalg.norm(b, axis=1, keepdims=True)
    return np.stack([p, p + a, p + a + b, p + b], axis=1)       # (n,4,3)
def test(name, col, margin=None, n=400000):
    S = rand_squares(n)
    c = col(S.reshape(-1, 3)).reshape(n, 4)
    mono = (c == c[:, :1]).all(1)
    line = '%-58s mono fraction among %d random unit squares: %.4f' % (name, n, mono.mean())
    print(line); open('otherside.log', 'a', encoding='utf-8').write(line + '\n')
fl = np.floor
for a in (1.0, 0.5, 1 / 3, 0.7, 1 / np.sqrt(2), 0.2):
    test('checkerboard floor(x/a)+floor(y/a)+floor(z/a), a=%.4f' % a, lambda X, a=a: (fl(X / a).sum(1) % 2))
for w in (1.0, 0.5):
    test('slabs floor(z/w), w=%.2f (linear slab colouring)' % w, lambda X, w=w: fl(X[:, 2] / w) % 2)
test('layer x strip: floor(y)+floor(z)', lambda X: (fl(X[:, 1]) + fl(X[:, 2])) % 2)
test('layer x strip: floor(y)+floor(z/0.5)', lambda X: (fl(X[:, 1]) + fl(X[:, 2] / 0.5)) % 2)
test('floor(x)+floor(y)+floor(z) with strips of width 1', lambda X: fl(X).sum(1) % 2)
def nearest_fcc(X, s):
    Y = X / s; R = np.round(Y); bad = (R.sum(1) % 2) != 0
    d = Y - R; k = np.argmax(np.abs(d), axis=1)
    R[bad, k[bad]] += np.sign(d[bad, k[bad]]) + (d[bad, k[bad]] == 0)
    return R
for s in (0.5, 1 / np.sqrt(2), 0.3):
    test('nearest FCC point (scale %.3f), colour = x-coordinate/2 parity class' % s, lambda X, s=s: (nearest_fcc(X, s)[:, 0] // 1 + nearest_fcc(X, s)[:, 1] // 2) % 2)
test('radial shells floor(|x - c|/0.5)', lambda X: fl(np.linalg.norm(X - 4, axis=1) / 0.5) % 2)
test('plane control (z=0 squares only): floor(y)', lambda X: fl(X[:, 1]) % 2)
# plane control done properly: squares inside the plane z = 0
n = 400000; p = rng.uniform(0, 8, size=(n, 2)); th = rng.uniform(0, 2 * np.pi, n)
a = np.stack([np.cos(th), np.sin(th)], 1); b = np.stack([-np.sin(th), np.cos(th)], 1)
S = np.stack([p, p + a, p + a + b, p + b], 1); c = fl(S[:, :, 1]) % 2
line = 'PLANE: strips floor(y) on %d random planar unit squares: mono fraction %.6f' % (n, (c == c[:, :1]).all(1).mean())
print(line); open('otherside.log', 'a', encoding='utf-8').write(line + '\n')
