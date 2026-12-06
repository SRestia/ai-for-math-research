"""Projective geometry over F_5: points, planes, lines, incidences. Self-written, no third-party code."""
import itertools
import numpy as np

Q = 5


def normalized_vectors(dim, q=Q):
    """All nonzero vectors of F_q^dim whose first nonzero coordinate is 1 (one per projective point)."""
    out = []
    for v in itertools.product(range(q), repeat=dim):
        nz = [x for x in v if x != 0]
        if nz and nz[0] == 1:
            out.append(v)
    return out


def normalize(v, q=Q):
    v = [x % q for x in v]
    for x in v:
        if x != 0:
            inv = pow(x, q - 2, q)
            return tuple((inv * y) % q for y in v)
    raise ValueError("zero vector")


class PG:
    """PG(dim-1, 5). points = hyperplanes (as coordinate vectors); inc[h, p] = 1 iff p on hyperplane h."""

    def __init__(self, dim):
        self.dim = dim
        self.points = normalized_vectors(dim)
        self.index = {p: i for i, p in enumerate(self.points)}
        self.n = len(self.points)
        P = np.array(self.points, dtype=np.int64)
        self.P = P
        self.inc = ((P @ P.T) % Q == 0).astype(np.int8)  # hyperplane h (row) contains point p (col)
        self.hyp_points = [np.flatnonzero(self.inc[h]).tolist() for h in range(self.n)]

    def lines(self):
        """All lines as sorted tuples of point indices."""
        seen = set()
        out = []
        for i in range(self.n):
            for j in range(i + 1, self.n):
                a, b = self.points[i], self.points[j]
                pts = {i, j}
                for t in range(1, Q):
                    pts.add(self.index[normalize([x + t * y for x, y in zip(a, b)])])
                key = tuple(sorted(pts))
                if key not in seen:
                    seen.add(key)
                    out.append(key)
        return out


def self_check():
    g3 = PG(4)
    assert g3.n == 156
    assert (g3.inc.sum(axis=1) == 31).all() and (g3.inc.sum(axis=0) == 31).all()
    L = g3.lines()
    assert len(L) == 806 and all(len(l) == 6 for l in L)
    # each line lies in exactly 6 planes, each pair of planes meets in a line (6 points)
    M = g3.inc.astype(np.int64)
    pp = M @ M.T
    assert (pp[~np.eye(156, dtype=bool)] == 6).all()
    for l in L[:50]:
        assert int((M[:, list(l)].sum(axis=1) == 6).sum()) == 6
    g2 = PG(3)
    assert g2.n == 31 and (g2.inc.sum(axis=1) == 6).all() and (g2.inc.sum(axis=0) == 6).all()
    L2 = g2.lines()
    assert len(L2) == 31
    return dict(points3=g3.n, planes3=g3.n, lines3=len(L), pts_per_plane=31, planes_per_pt=31,
                pts_per_line=6, points2=g2.n, lines2=len(L2))


if __name__ == "__main__":
    print(self_check())
