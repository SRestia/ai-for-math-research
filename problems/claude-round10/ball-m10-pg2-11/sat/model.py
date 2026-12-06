# -*- coding: utf-8 -*-
"""
32-point double blocking sets in PG(2,11): independent model.

Coordinates.  Points are normalised triples (x:y:z) over F_11 (first non-zero
coordinate = 1).  Axes:
    L : X = 0   points  P=(0:0:1) and (0:1:u), u in F_11
    M : Y = 0   points  P=(0:0:1) and (1:0:v), v in F_11
    off-axis    points  (1:lam:z), lam in F_11^*, z in F_11          (110)
Lines other than L, M:
    pencil  Y = lam X  (lam != 0): P and (1:lam:z), z in F_11         (10)
    Z = uY + vX        : (0:1:u), (1:0:v), (1:lam:u*lam+v), lam != 0  (121)

A branch is (t, s, c, U, V): |L∩B| = t, |M∩B| = s, c = 1_B(P),
U = {u : (0:1:u) in B}, V = {v : (1:0:v) in B}, |U| = t-c, |V| = s-c.
Constraints of a branch (n = 32 by default):
    |B| = n ; axis points fixed by (c,U,V) ; every one of the other 131 lines
    meets B in between 2 and s points.
Nothing else (no polynomial lemma, no redundant constraint) is in the base model.
"""
import itertools, json, sys

Q = 11
F = range(Q)
NZ = range(1, Q)

# ----------------------------------------------------------------------------
# points and variable numbering (1..133, DIMACS style)
# ----------------------------------------------------------------------------
P0 = (0, 0, 1)


def pt_L(u):
    return (0, 1, u % Q)


def pt_M(v):
    return (1, 0, v % Q)


def pt_off(lam, z):
    assert lam % Q != 0
    return (1, lam % Q, z % Q)


POINTS = [P0] + [pt_L(u) for u in F] + [pt_M(v) for v in F] + \
         [pt_off(lam, z) for lam in NZ for z in F]
VAR = {p: i + 1 for i, p in enumerate(POINTS)}          # point -> DIMACS var
assert len(POINTS) == 133 and len(set(POINTS)) == 133


def model_lines():
    """The 133 lines as produced by the parametrisation used in the model.
    Returns list of (name, frozenset(points))."""
    out = []
    out.append((("L",), frozenset([P0] + [pt_L(u) for u in F])))
    out.append((("M",), frozenset([P0] + [pt_M(v) for v in F])))
    for lam in NZ:
        out.append((("pencil", lam), frozenset([P0] + [pt_off(lam, z) for z in F])))
    for u in F:
        for v in F:
            out.append((("uv", u, v), frozenset(
                [pt_L(u), pt_M(v)] + [pt_off(lam, u * lam + v) for lam in NZ])))
    return out


# ----------------------------------------------------------------------------
# independent PG(2,11) incidence (brute force from the definition)
# ----------------------------------------------------------------------------
def normalise(v):
    v = tuple(a % Q for a in v)
    for a in v:
        if a:
            inv = pow(a, Q - 2, Q)
            return tuple((inv * b) % Q for b in v)
    raise ValueError("zero vector")


def independent_lines():
    """All lines of PG(2,11): for every normalised [a:b:c], the set of
    normalised points with a x + b y + c z = 0.  Returns dict coeff -> frozenset."""
    pts = sorted({normalise(v) for v in itertools.product(F, repeat=3) if any(v)})
    assert len(pts) == 133
    lines = {}
    for co in pts:                       # same normal forms serve as line coords
        a, b, c = co
        lines[co] = frozenset(p for p in pts if (a * p[0] + b * p[1] + c * p[2]) % Q == 0)
    return pts, lines


def verify_incidence(verbose=False):
    """Compare model_lines() with independent_lines(); check PG(2,11) axioms."""
    pts, ind = independent_lines()
    assert set(pts) == set(POINTS)
    assert len(ind) == 133 and all(len(s) == 12 for s in ind.values())
    # every pair of points on exactly one line
    cnt = {}
    for s in ind.values():
        for a, b in itertools.combinations(sorted(s), 2):
            cnt[(a, b)] = cnt.get((a, b), 0) + 1
    assert len(cnt) == 133 * 132 // 2 and set(cnt.values()) == {1}
    ml = model_lines()
    assert len(ml) == 133
    mset = [s for _, s in ml]
    assert len(set(mset)) == 133
    assert set(mset) == set(ind.values())
    # explicit line-by-line identification
    for name, s in ml:
        if name[0] == "L":
            co = (1, 0, 0)
        elif name[0] == "M":
            co = (0, 1, 0)
        elif name[0] == "pencil":
            co = normalise((name[1], -1, 0))            # lam X - Y = 0
        else:
            _, u, v = name
            co = normalise((v, u, -1))                  # vX + uY - Z = 0
        assert ind[co] == s, name
    if verbose:
        print("incidence OK: 133 model lines == 133 independent lines, "
              "each 12 points, every point pair on exactly one line")
    return True


IND_PTS, IND_LINES = independent_lines()


def check_blocking_set(B, n_expected=None, lo=2):
    """Independent checker: B iterable of points (any representatives).
    Returns (ok, list of intersection sizes by line coeff)."""
    Bn = {normalise(p) for p in B}
    sizes = {co: len(s & Bn) for co, s in IND_LINES.items()}
    ok = all(v >= lo for v in sizes.values())
    if n_expected is not None:
        ok = ok and len(Bn) == n_expected
    return ok, sizes


# ----------------------------------------------------------------------------
# AGL(1,11) orbits of masks
# ----------------------------------------------------------------------------
def canon_mask(S):
    """lexicographically least image of S under x -> a x + b, a != 0."""
    S = tuple(S)
    best = None
    for a in NZ:
        for b in F:
            img = tuple(sorted((a * x + b) % Q for x in S))
            if best is None or img < best:
                best = img
    return best


_orb_cache = {}


def mask_orbits(k):
    """orbit representatives (canonical) of k-subsets of F_11 under AGL(1,11)."""
    if k not in _orb_cache:
        reps = sorted({canon_mask(S) for S in itertools.combinations(F, k)})
        _orb_cache[k] = reps
    return _orb_cache[k]


def branches(mode):
    """mode 'gpt'  : 6<=s<=t<=10, (t,s)!=(10,10), c=1 always, c=0 only t=s=6.
       mode 'weak' : TMIN<=t<=12, 2<=s<=t, c in {0,1}; no other assumption.
                     (t>=6 is the elementary three-moment count; see report.)
       mode 'tiny' : t in 2..5 (covered by counting; only for completeness).
    Yields dicts t,s,c,U,V.  For t==s unordered pairs of masks."""
    out = []
    if mode == "gpt":
        ts = [(t, s, c) for t in range(6, 11) for s in range(6, t + 1)
              for c in (1, 0) if (t, s) != (10, 10) and (c == 1 or (t, s) == (6, 6))]
    elif mode == "weak":
        ts = [(t, s, c) for t in range(6, 13) for s in range(2, t + 1) for c in (1, 0)]
    elif mode == "tiny":
        ts = [(t, s, c) for t in range(2, 6) for s in range(2, t + 1) for c in (1, 0)]
    else:
        raise ValueError(mode)
    for t, s, c in ts:
        if t - c > 11 or s - c > 11 or t - c < 0 or s - c < 0:
            continue
        OU, OV = mask_orbits(t - c), mask_orbits(s - c)
        for i, U in enumerate(OU):
            for j, V in enumerate(OV):
                if t == s and j < i:
                    continue
                out.append(dict(t=t, s=s, c=c, U=list(U), V=list(V)))
    return out


def branch_id(b):
    return "t%d_s%d_c%d_U%s_V%s" % (b["t"], b["s"], b["c"],
                                    "".join("%x" % u for u in b["U"]) or "-",
                                    "".join("%x" % v for v in b["V"]) or "-")


# ----------------------------------------------------------------------------
# constraint list of a branch (shared by the CP-SAT and the CNF back ends)
# ----------------------------------------------------------------------------
def branch_constraints(b, n=32, drop_line=None, upper=True):
    """Returns (fixed, cards):
       fixed : dict var -> 0/1 for the 23 axis points
       cards : list of (name, [vars], lo, hi) cardinality constraints over ALL
               133 point variables (axis ones are fixed by unit constraints).
    drop_line: name of a line whose constraint is omitted (negative control).
    upper=False drops the '<= s' bounds (used only in controls)."""
    t, s, c, U, V = b["t"], b["s"], b["c"], set(b["U"]), set(b["V"])
    assert len(U) == t - c and len(V) == s - c
    fixed = {VAR[P0]: c}
    for u in F:
        fixed[VAR[pt_L(u)]] = int(u in U)
    for v in F:
        fixed[VAR[pt_M(v)]] = int(v in V)
    cards = [(("total",), [VAR[p] for p in POINTS], n, n)]
    for name, pts in model_lines():
        if name[0] in ("L", "M"):
            continue                     # fully fixed: sizes t and s by construction
        if drop_line is not None and tuple(name) == tuple(drop_line):
            continue
        cards.append((name, sorted(VAR[p] for p in pts), 2, s if upper else 12))
    return fixed, cards


# ----------------------------------------------------------------------------
# CP-SAT back end
# ----------------------------------------------------------------------------
def build_cpsat(b, n=32, drop_line=None, upper=True, redundant=False, plant=None, tight=False):
    from ortools.sat.python import cp_model
    fixed, cards = branch_constraints(b, n=n, drop_line=drop_line, upper=upper)
    m = cp_model.CpModel()
    x = {v: m.NewBoolVar("x%d" % v) for v in range(1, 134)}
    for v, val in fixed.items():
        m.Add(x[v] == val)
    for name, vs, lo, hi in cards:
        m.AddLinearConstraint(sum(x[v] for v in vs), lo, hi)
    if redundant:
        add_redundant(m, x, b, n)
    if tight:
        add_tight(m, x, b, n)
    if plant is not None:               # planted point set: force x == indicator
        Bn = {normalise(p) for p in plant}
        for p in POINTS:
            m.Add(x[VAR[p]] == int(p in Bn))
    return m, x


def add_tight(m, x, b, n):
    """Implied (hence sound) upper bounds, obtained by summing the base constraints
    over the pencil of a point Q NOT in B:
        sum_{l through Q} |l∩B| = n   (every point of B is on exactly one line through Q)
    and every line has >= 2, so for any line l through Q and any other line l0 through Q
        |l∩B| <= n - 2*10 - |l0∩B|.
    Used with Q on L (l0 = L, |L∩B| = t), Q on M (l0 = M, |M∩B| = s), and Q = P when
    c = 0 (two known lines: bound n - 2*9 - t - s)."""
    t, s, c, U, V = b["t"], b["s"], b["c"], set(b["U"]), set(b["V"])
    for name, pts in model_lines():
        if name[0] == "uv":
            _, u, v = name
            hi = None
            if u not in U:
                hi = n - 20 - t
            if v not in V:
                hi = n - 20 - s if hi is None else min(hi, n - 20 - s)
        elif name[0] == "pencil":
            hi = n - 18 - t - s if c == 0 else None
        else:
            continue
        if hi is not None:
            m.Add(sum(x[VAR[p]] for p in pts) <= hi)


def add_redundant(m, x, b, n):
    """Implied (hence sound) constraint: pair count
         sum over the 133 lines of C(|line∩B|,2) = C(n,2).
    Every pair of points of B lies on exactly one line.  Encoded with one-hot
    count indicators per line."""
    t, s = b["t"], b["s"]
    terms, terms2 = [], []
    const = t * (t - 1) // 2 + s * (s - 1) // 2
    for name, pts in model_lines():
        if name[0] in ("L", "M"):
            continue
        vs = [x[VAR[p]] for p in pts]
        ind = [m.NewBoolVar("") for _ in range(s + 1)]
        m.AddExactlyOne(ind)
        m.Add(sum(vs) == sum(k * ind[k] for k in range(s + 1)))
        terms.append(sum((k * (k - 1) // 2) * ind[k] for k in range(s + 1)))
        terms2.append(sum(((k - 2) * (k - 5)) * ind[k] for k in range(s + 1)))
    m.Add(sum(terms) + const == n * (n - 1) // 2)
    # same information in the form used by the hand count (also implied):
    #   sum_l n_l = 12 n  and  sum_l C(n_l,2) = C(n,2)  give
    #   sum_l (n_l-2)(n_l-5) = n^2 - 73 n + 1330      (= 18 for n = 32)
    m.Add(sum(terms2) + (t - 2) * (t - 5) + (s - 2) * (s - 5) == n * n - 73 * n + 1330)


def solve_cpsat(b, time_limit=600, workers=1, seed=0, lin=None, **kw):
    from ortools.sat.python import cp_model
    import time
    m, x = build_cpsat(b, **kw)
    sol = cp_model.CpSolver()
    if lin is not None:
        sol.parameters.linearization_level = lin
    sol.parameters.max_time_in_seconds = time_limit
    sol.parameters.num_workers = workers
    sol.parameters.random_seed = seed
    t0 = time.time()
    st = sol.Solve(m)
    dt = time.time() - t0
    name = sol.StatusName(st)
    pts = None
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        pts = [p for p in POINTS if sol.Value(x[VAR[p]])]
    return name, dt, pts


# ----------------------------------------------------------------------------
# CNF back end.  Cardinality encoding = Sinz sequential counter (documented):
#   for inputs x_1..x_m and bound K (0 < K < m) "at most K":
#     registers r[i][j], 1<=i<=m-1, 1<=j<=K   (r[i][j]: among x_1..x_i at least j true)
#       (-x_1  v r[1][1])
#       (-r[1][j])                         2<=j<=K
#       (-x_i  v r[i][1])                  2<=i<=m-1
#       (-r[i-1][1] v r[i][1])             2<=i<=m-1
#       (-x_i v -r[i-1][j-1] v r[i][j])    2<=i<=m-1, 2<=j<=K
#       (-r[i-1][j] v r[i][j])             2<=i<=m-1, 2<=j<=K
#       (-x_i v -r[i-1][K])                2<=i<=m
#   "at most 0": unit clauses -x_i.   "at most K" with K>=m: nothing.
#   "at least K" (1 <= K < m): registers a[i][j], 1<=i<=m, 1<=j<=K
#   (a[i][j] true  =>  at least j of x_1..x_i true):
#       (-a[1][1] v x_1) ; (-a[1][j]) for 2<=j<=K
#       (-a[i][j] v a[i-1][j] v x_i)            2<=i<=m, 1<=j<=K
#       (-a[i][j] v a[i-1][j] v a[i-1][j-1])    2<=i<=m, 2<=j<=K
#       (a[m][K])
#   "at least m": unit clauses x_i.  "at least K" with K>m: empty clause.
# Axis points are first substituted (true inputs lower both bounds by one,
# false inputs are removed), so each CNF has only the 110 off-axis point
# variables 24..133 plus counter registers; variables 1..23 appear as units.
# ----------------------------------------------------------------------------
class CNF:
    def __init__(self, nvars):
        self.n = nvars
        self.clauses = []

    def new(self):
        self.n += 1
        return self.n

    def add(self, *lits):
        self.clauses.append(tuple(lits))

    def at_most(self, lits, K):
        m = len(lits)
        if K >= m:
            return
        if K < 0:
            self.add()                   # empty clause: infeasible
            return
        if K == 0:
            for l in lits:
                self.add(-l)
            return
        r = [[None] * (K + 1) for _ in range(m)]       # r[i][j], i=1..m-1
        for i in range(1, m):
            for j in range(1, K + 1):
                r[i][j] = self.new()
        xs = [None] + list(lits)
        self.add(-xs[1], r[1][1])
        for j in range(2, K + 1):
            self.add(-r[1][j])
        for i in range(2, m):
            self.add(-xs[i], r[i][1])
            self.add(-r[i - 1][1], r[i][1])
            for j in range(2, K + 1):
                self.add(-xs[i], -r[i - 1][j - 1], r[i][j])
                self.add(-r[i - 1][j], r[i][j])
        for i in range(2, m + 1):
            self.add(-xs[i], -r[i - 1][K])

    def at_least(self, lits, K):
        m = len(lits)
        if K <= 0:
            return
        if K > m:
            self.add()
            return
        if K == m:
            for l in lits:
                self.add(l)
            return
        a = [[None] * (K + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, K + 1):
                a[i][j] = self.new()
        xs = [None] + list(lits)
        self.add(-a[1][1], xs[1])
        for j in range(2, K + 1):
            self.add(-a[1][j])
        for i in range(2, m + 1):
            for j in range(1, K + 1):
                self.add(-a[i][j], a[i - 1][j], xs[i])
                if j >= 2:
                    self.add(-a[i][j], a[i - 1][j], a[i - 1][j - 1])
        self.add(a[m][K])

    def dimacs(self, comments=()):
        lines = ["c " + c for c in comments]
        lines.append("p cnf %d %d" % (self.n, len(self.clauses)))
        lines += [" ".join(map(str, cl)) + " 0" for cl in self.clauses]
        return "\n".join(lines) + "\n"


def build_cnf(b, n=32, drop_line=None, upper=True):
    fixed, cards = branch_constraints(b, n=n, drop_line=drop_line, upper=upper)
    cnf = CNF(133)
    for v in sorted(fixed):
        cnf.add(v if fixed[v] else -v)
    for name, vs, lo, hi in cards:
        ntrue = sum(1 for v in vs if fixed.get(v) == 1)
        free = [v for v in vs if v not in fixed]
        lo2, hi2 = lo - ntrue, hi - ntrue
        if lo2 > len(free) or hi2 < 0:
            cnf.add()
            continue
        cnf.at_least(free, lo2)
        cnf.at_most(free, hi2)
    return cnf


def decode_cnf_model(lits):
    """lits: iterable of signed ints (cadical 'v' lines) -> list of points."""
    pos = {l for l in lits if 0 < l <= 133}
    return [p for p in POINTS if VAR[p] in pos]


if __name__ == "__main__":
    verify_incidence(verbose=True)
    print("orbit counts n_k, k=0..11:", [len(mask_orbits(k)) for k in range(12)])
    for mode in ("gpt", "weak", "tiny"):
        bs = branches(mode)
        print(mode, len(bs))
    g = branches("gpt")
    c1 = [b for b in g if b["c"] == 1]
    eq = [b for b in c1 if b["t"] == b["s"]]
    print("gpt: c=1:", len(c1), "(t==s:", len(eq), ", t>s:", len(c1) - len(eq), ")  c=0:", len(g) - len(c1))
    from collections import Counter
    print(sorted(Counter((b["t"], b["s"], b["c"]) for b in g).items()))
