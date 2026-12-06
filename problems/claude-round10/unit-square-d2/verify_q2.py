# independent recount (no usq.py): unit vectors of (1/4)Z[sqrt2]^3 and orthogonal pairs. element = (a,b) ~ (a+b*sqrt2)/4
import itertools
E = [(a, b) for a in range(-4, 5) for b in range(-3, 4) if abs(a + b * 2 ** .5) <= 4 + 1e-9 and abs(a - b * 2 ** .5) <= 4 + 1e-9]
mul = lambda x, y: (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
sq = {e: mul(e, e) for e in E}
U = [(x, y, z) for x in E for y in E for z in E if sq[x][0] + sq[y][0] + sq[z][0] == 16 and sq[x][1] + sq[y][1] + sq[z][1] == 0]
def canon(u):
    for c in u:
        for t in c:
            if t: return u if t > 0 else tuple((-a, -b) for a, b in u)
D = sorted(set(canon(u) for u in U))
dot = lambda u, v: tuple(sum(mul(a, b)[k] for a, b in zip(u, v)) for k in (0, 1))
pairs = [(i, j) for i in range(len(D)) for j in range(i + 1, len(D)) if dot(D[i], D[j]) == (0, 0)]
print('independent count: unit vectors %d, directions %d, orthogonal pairs %d' % (len(U), len(D), len(pairs)))
