"""Finite checks for answer.md. Only the Python standard library is needed."""
from itertools import combinations, permutations, product
from collections import Counter, deque
from functools import lru_cache
from random import Random


def bit_indices(x):
    while x:
        b = x & -x
        yield b.bit_length() - 1
        x ^= b


class Span:
    def __init__(self):
        self.rows = {}

    def reduce(self, x):
        while x and x.bit_length() in self.rows:
            x ^= self.rows[x.bit_length()]
        return x

    def add(self, x):
        x = self.reduce(x)
        if x:
            self.rows[x.bit_length()] = x


rim = [e for e in combinations(range(1, 7), 2)
       if e not in [(1, 2), (3, 4), (5, 6)]]
r1 = [[1,2,0,3],[3,1,2,0],[0,3,1,2],[1,3,0,2],
      [3,0,2,1],[0,2,1,3],[2,1,3,0],[2,0,3,1],
      [0,1,2,3],[0,1,3,2],[2,3,1,0],[2,3,0,1]]
r1_orders = [[1,2,4,6,3,5],[1,2,5,3,6,4],
             [1,2,3,5,6,4],[1,2,4,6,5,3]]
ex6 = [[1,2,0,4,5,3],[4,2,1,3,0,5],[0,3,1,4,5,2],[1,5,0,3,4,2],
       [5,1,0,3,2,4],[0,2,1,3,4,5],[5,3,1,0,2,4],[4,3,2,0,1,5],
       [1,0,2,3,4,5],[0,1,3,2,4,5],[5,1,3,0,4,2],[4,5,3,0,1,2]]
ex8 = [[3,2,6,7,4,5,1,0],[0,1,6,7,2,3,4,5],[6,7,2,3,1,0,4,5],[3,2,4,5,1,0,6,7],
       [0,1,4,5,6,7,3,2],[5,4,2,3,6,7,0,1],[5,4,1,0,2,3,6,7],[7,6,1,0,4,5,3,2],
       [0,1,2,3,4,5,7,6],[7,6,2,3,1,0,4,5],[1,3,2,0,4,5,6,7],[0,1,2,3,4,5,6,7]]
ex27 = [[3,0,1,2],[3,0,1,2],[0,1,2,3],[0,1,2,3],[0,3,2,1],[2,1,0,3],
        [0,1,2,3],[2,3,0,1],[1,2,3,0],[2,1,0,3],[1,2,3,0],[0,3,2,1]]


def local_obstructions(n, edges):
    adj = [[] for _ in range(7*n)]
    for v,w in edges:
        adj[v].append(w)
        adj[w].append(v)
    def path(u,v,colors):
        par = {u:None}
        q = deque([u])
        while q:
            x = q.popleft()
            if x == v:
                p = []
                while x is not None:
                    p.append(divmod(x,n))
                    x = par[x]
                return p[::-1]
            for y in adj[x]:
                if y//n in colors and y not in par:
                    par[y] = x
                    q.append(y)
        return []
    found = {}
    for z in range(7*n):
        for a,b,c,d in combinations(sorted(adj[z]),4):
            rem = sorted(set(range(7))-{v//n for v in [z,a,b,c,d]})
            proofs = []
            for i,j,k,l in [(a,b,c,d),(a,c,b,d),(a,d,b,c)]:
                for s in range(1<<len(rem)):
                    extra = {v for h,v in enumerate(rem) if s>>h & 1}
                    p = path(i,j,{i//n,j//n}|extra)
                    q = path(k,l,{k//n,l//n}|(set(rem)-extra))
                    if p and q:
                        proofs.append((p,q))
                        break
            if len(proofs)==3:
                found.setdefault(divmod(z,n), proofs)
    return found


@lru_cache(None)
def site_types(d):
    inside = list(combinations(range(1,d),2))
    tests = []
    for a,b,c,e in combinations(range(d),4):
        tests.extend([(a,b,c,e),(a,c,b,e),(a,e,b,c)])
    masks = []
    for w in range(1<<(len(inside)-1)):
        def bit(i,j):
            p = tuple(sorted((i,j)))
            return (int(i>j) ^ ((w>>inside.index(p))&1 if p[0] else 0))
        masks.append(sum((bit(a,c)^bit(a,e)^bit(b,c)^bit(b,e))<<h
                         for h,(a,b,c,e) in enumerate(tests)))
    real = {sum(((p[a]>p[c])^(p[a]>p[e])^(p[b]>p[c])^(p[b]>p[e]))<<h
                for h,(a,b,c,e) in enumerate(tests)) for p in permutations(range(d))}
    return tests,masks,real


def independent_site_counts(n,edges):
    adj = [[] for _ in range(7*n)]
    for v,w in edges:
        adj[v].append(w)
        adj[w].append(v)
    comps = []
    for mask in range(128):
        cc = [-1]*len(adj)
        for i in range(len(adj)):
            if mask>>(i//n)&1 and cc[i]<0:
                cc[i] = i
                stack = [i]
                while stack:
                    for v in adj[stack.pop()]:
                        if mask>>(v//n)&1 and cc[v]<0:
                            cc[v] = i
                            stack.append(v)
        comps.append(cc)
    result = []
    for z,neighbors in enumerate(adj):
        ns = sorted(neighbors)
        tests,types,real = site_types(len(ns))
        forced = 0
        for h,test in enumerate(tests):
            a,b,c,d = [ns[i] for i in test]
            left = (1<<(a//n))|(1<<(b//n))
            right = (1<<(c//n))|(1<<(d//n))
            rem = 127^left^right^(1<<(z//n))
            extra = rem
            while True:
                x,y = comps[left|extra],comps[right|(rem^extra)]
                if x[a]==x[b] and y[c]==y[d]:
                    forced |= 1<<h
                    break
                if not extra:
                    break
                extra = (extra-1)&rem
        result.append((sum((w&forced)==0 for w in types),
                       sum((w&forced)==0 for w in real)))
    return result


def lift(n, perms, deleted=()):
    edges = []
    for a, b in [(0, i) for i in range(1, 7)] + rim:
        if (a, b) in deleted:
            continue
        p = perms[rim.index((a, b))] if a else range(n)
        edges.extend((a*n+s, b*n+p[s]) for s in range(n))
    return edges


def cycle_basis(edges, keep):
    pivots = {}
    cycles = []
    for i in keep:
        a, b = edges[i]
        boundary, chain = (1 << a) ^ (1 << b), 1 << i
        while boundary and boundary.bit_length() in pivots:
            v, c = pivots[boundary.bit_length()]
            boundary ^= v
            chain ^= c
        if boundary:
            pivots[boundary.bit_length()] = boundary, chain
        else:
            cycles.append(chain)
    return cycles


def compare(n, edges):
    cycles = cycle_basis(edges, range(len(edges)))
    r = len(cycles)
    col = [sum(((z >> i) & 1) << k for k, z in enumerate(cycles))
           for i in range(len(edges))]
    def wedge(a, b):
        out = 0
        for i in bit_indices(a | b):
            row = (b if a >> i & 1 else 0) ^ (a if b >> i & 1 else 0)
            out ^= (row >> (i+1)) << (i*r-i*(i+1)//2)
        return out
    raw = Span()
    free, local = Span(), []
    rhs = 0
    for i, j in combinations(range(len(edges)), 2):
        a,b = edges[i]
        c,d = edges[j]
        qi = int(a<c<b<d or c<a<d<b)
        w = wedge(col[i], col[j])
        if qi:
            rhs ^= w
        if set((a,b)) & set((c,d)):
            local.append(w)
            continue
        p, h = {a//n,b//n}, {c//n,d//n}
        if p & h and not (p & h == {0} and p != h):
            free.add(w)
            continue
        line = sum(1 << (1+7*n*k+v) for k,v in [(i,c),(i,d),(j,a),(j,b)])
        raw.add(line | qi)
    rank_free = len(free.rows)
    for w in local:
        free.add(w)
    ans = not free.reduce(rhs)
    assert ans == bool(raw.reduce(1))
    return ans, r, rank_free, len(free.rows)


def label_types(d):
    pairs = list(combinations(range(d), 2))
    interior = list(combinations(range(1,d), 2))
    full = (1 << len(interior))-1
    orders = list(permutations(range(d)))
    def canonical(g):
        f = [0]+[g[0,i] for i in range(1,d)]
        k = sum((g[i,j]^f[i]^f[j]) << s for s,(i,j) in enumerate(interior))
        return min(k, k^full)
    linear = set()
    for p in orders:
        t = sum((p[i]>p[j]) << k for k,(i,j) in enumerate(pairs))
        for s in range(0,1<<d,2):
            linear.add(t^sum((((s>>i)^(s>>j))&1)<<k for k,(i,j) in enumerate(pairs)))
    unseen = set(range((full+1)//2))
    result = []
    while unseen:
        w = min(unseen)
        g = {(0,i):0 for i in range(1,d)}
        g.update({e:(w>>k)&1 for k,e in enumerate(interior)})
        g.update({(j,i):b^1 for (i,j),b in list(g.items())})
        orbit = {canonical({(i,j):g[p[i],p[j]] for i,j in pairs}) for p in orders}
        tight = [(i,j) for i,j in pairs if
                 len({g[i,k]^g[j,k] for k in range(d) if k not in (i,j)}) == 1]
        mask = sum(g[e]<<i for i,e in enumerate(pairs))
        result.append((w,len(orbit),tight,min((mask^s).bit_count() for s in linear)))
        unseen -= orbit
    return result


def check_apex_t(n, edges, orders):
    """Check Fable T directly on the two cycle bases for each partition."""
    for mask in range(1,1<<6,2):
        sides = [{c for c in range(1,7) if ((mask>>(c-1))&1)==k} for k in (0,1)]
        traces = []
        for side in sides:
            part = [i for i,e in enumerate(edges) if all(v<n or v//n in side for v in e)]
            current = []
            for chain in cycle_basis(edges,part):
                visits = [[] for _ in range(n)]
                for i in bit_indices(chain):
                    a,b = edges[i]
                    if a<n:
                        visits[a].append(b//n)
                current.append(visits)
            traces.append(current)
        for x in traces[0]:
            for y in traces[1]:
                total = sum(o.index(a)>o.index(b) for xs,ys,o in zip(x,y,orders)
                            for a in xs for b in ys)
                if total%2:
                    return False
    return True


def certificate(n,edges):
    matrix = []
    for i,j in combinations(range(len(edges)),2):
        a,b = edges[i]
        c,d = edges[j]
        if {a,b} & {c,d}:
            continue
        shared = {a//n,b//n} & {c//n,d//n}
        if shared not in (set(),{0}):
            continue
        line = sum(1 << (1+7*n*k+v) for k,v in [(i,c),(i,d),(j,a),(j,b)])
        matrix.append((bool(shared), i, j, line|int(a<c<b<d or c<a<d<b)))
    matrix.sort()
    echelon = {}
    for t,(kind,i,j,line) in enumerate(matrix):
        dep = 1<<t
        while line and line.bit_length() in echelon:
            x,y = echelon[line.bit_length()]
            line ^= x
            dep ^= y
        if line==1:
            tally = Counter()
            rhs = 0
            for k in bit_indices(dep):
                is_b,i,j,_ = matrix[k]
                tally[is_b] += 1
                end = sorted((v,id_) for id_ in [i,j] for v in edges[id_])
                rhs ^= end[0][1]==end[2][1]
            counts = Counter((a,v) for k in bit_indices(dep)
                             for _,i,j,_ in [matrix[k]] for a,b in [(i,j),(j,i)]
                             for v in edges[b])
            assert rhs and all(x%2==0 for x in counts.values())
            return kind, dict(tally)
        if line:
            echelon[line.bit_length()] = line,dep


def theta_rows(n,edges,limit,var):
    """Three internally disjoint paths. Test the two cycles sharing path 3."""
    adj = [[] for _ in range(7*n)]
    for i,(a,b) in enumerate(edges):
        adj[a].append((b,i))
        adj[b].append((a,i))
    forbidden = [0]*len(edges)
    coeff = {}
    for i,j in combinations(range(len(edges)),2):
        a,b = edges[i]
        c,d = edges[j]
        meet = {a,b}&{c,d}
        common = {a//n,b//n}&{c//n,d//n}
        if meet:
            z = meet.pop()
            x,y = sorted(((a+b-z)//n,(c+d-z)//n))
            coeff[i,j] = var[z,x,y]
        elif common not in (set(),{0}):
            forbidden[i] |= 1<<j
            forbidden[j] |= 1<<i
        else:
            coeff[i,j] = int(a<c<b<d or c<a<d<b)
    for start in range(len(adj)):
        groups = {}
        def visit(v,verts,es,mask,ban):
            if v>start:
                inner = verts^(1<<start)^(1<<v)
                groups.setdefault(v,[]).append((inner,es,mask,ban))
            if len(es)<limit:
                for w,k in adj[v]:
                    if not (verts>>w)&1:
                        visit(w,verts|(1<<w),es+(k,),mask|(1<<k),ban|forbidden[k])
        visit(start,1<<start,(),0,0)
        for paths in groups.values():
            partners = [dict() for _ in paths]
            for j,(inn,es,mask,ban) in enumerate(paths):
                for i in range(j):
                    ni,ei,mi,bi = paths[i]
                    if ni&inn or mi&(mask|ban):
                        continue
                    s = 0
                    for x in ei:
                        for y in es:
                            s ^= coeff[min(x,y),max(x,y)]
                    partners[j][i] = s
                    for h in partners[i].keys() & partners[j].keys():
                        yield s^partners[i][h]^partners[j][h]


def check_ex27_products(edges):
    """All apex lifts may be shared. Each shared ordinary colour has a single
    allowed lift. Edges available on both sides are assigned to either side."""
    n = 4
    cols = [tuple(v//n for v in e) for e in edges]
    var = {(z,i,j):1<<h for h,(z,i,j) in enumerate(
        ((z,i,j) for z in range(7*n) for i,j in combinations(range(7),2)),1)}
    span = Span()
    @lru_cache(maxsize=30000)
    def traces(part):
        ans = []
        for z in cycle_basis(edges,part):
            t = {}
            for k in bit_indices(z):
                for site,c in zip(edges[k],reversed(cols[k])):
                    t.setdefault(site,[]).append(c)
            ans.append(t)
        return ans
    for m in range(7):
        for colors in combinations(range(1,7),m):
            other = [a for a in range(1,7) if a not in colors]
            for layers in product(range(n),repeat=m):
                allowed = dict(zip(colors,layers))
                valid = [i for i,e in enumerate(edges) if all(
                    c not in allowed or v%n==allowed[c] for c,v in zip(cols[i],e))]
                centers = {a*n+s for a,s in allowed.items()}
                degree = Counter(z for i in valid for z in edges[i] if z in centers)
                if any(degree[z]<4 for z in centers):
                    continue
                for mask in range(1<<len(other)):
                    if other and not mask&1:
                        continue
                    side = {c for h,c in enumerate(other) if mask>>h&1}
                    parts,flex = [[],[]],[]
                    for i in valid:
                        which = {int(c not in side) for c in cols[i] if c in other}
                        if not which:
                            flex.append(i)
                        elif len(which)==1:
                            parts[which.pop()].append(i)
                    for assignment in range(1<<len(flex)):
                        indices = [tuple(sorted(p+[i for h,i in enumerate(flex)
                                              if (assignment>>h)&1==k]))
                                   for k,p in enumerate(parts)]
                        if any(any(t[z]<2 for z in centers) for t in
                               (Counter(z for i in part for z in edges[i] if z in centers)
                                for part in indices)):
                            continue
                        for u in traces(indices[0]):
                            for v in traces(indices[1]):
                                row = 0
                                for z in u.keys() & v.keys():
                                    for i in u[z]:
                                        for j in v[z]:
                                            row ^= var[z,min(i,j),max(i,j)] ^ int(i>j)
                                span.add(row)
                                assert span.reduce(1), (m,colors,layers)
    disjoint_rank = len(span.rows)
    for row in theta_rows(n,edges,3,var):
        span.add(row)
    theta_rank = len(span.rows)
    rotations = [
        ["152346","152436","164325","163425"],
        ["06543","06534","03456","04356"],
        ["05463","05364","03645","04635"],
        ["02615","01526","05162","06251"],
        ["05126","02651","06215","01562"],
        ["03412","04312","02143","02134"],
        ["04231","03241","01324","01423"],
    ]
    sol = 1
    for c,group in enumerate(rotations):
        for t,seq in enumerate(group):
            order = tuple(map(int,seq))
            for a,b in combinations(sorted(order),2):
                if order.index(a)>order.index(b):
                    sol |= var[c*n+t,a,b]
    assert all((sol&r).bit_count()%2==0 for r in span.rows.values())
    u = {1,3,5,23,25,31,40,44,53}
    v = {5,17,19,23,40,44,53,56,66}
    for chain in (u,v):
        assert all(d%2==0 for d in Counter(x for i in chain for x in edges[i]).values())
    row = 0
    for i,j in combinations(range(len(edges)),2):
        if ((i in u and j in v) == (j in u and i in v)):
            continue
        a,b = edges[i]
        c,d = edges[j]
        both = {a,b}&{c,d}
        if both:
            z = both.pop()
            x,y = sorted(((a+b-z)//n,(c+d-z)//n))
            row ^= var[z,x,y]
        else:
            assert ({a//n,b//n}&{c//n,d//n}) in (set(),{0})
            row ^= int(a<c<b<d or c<a<d<b)
    assert span.reduce(row)==1 and (sol&row).bit_count()%2==1
    span.add(row)
    return disjoint_rank,theta_rank,len(span.rows)


def sample_counts():
    import json
    from pathlib import Path
    folder = Path(__file__).resolve().parent.parent / "fable"
    for name in ["pipe_n4_s1","walk6_s3","dbl_saved_n8_100","dbl_saved_n12_0"]:
        rows = json.loads((folder/(name+".json")).read_text(encoding="utf8"))
        rejected = 0
        for row in rows:
            p = [row[str(a)+str(b)] for a,b in rim]
            n = len(p[0])
            rejected += any(k==0 for k,_ in independent_site_counts(n,lift(n,p)))
        print(name,len(rows),rejected)


if __name__ == '__main__':
    for d in [5,6]:
        print('types',d,label_types(d))
    swap = {(1,4),(1,6),(2,3),(2,5),(2,6),(4,5)}
    p = [[1,0] if e in swap else [0,1] for e in rim]
    for name,n,edges in [('K-13',2,lift(2,p,[(1,3)])),('K',2,lift(2,p)),
                         ('R1',4,lift(4,r1))]:
        print(name,compare(n,edges))
    rng = Random(413)
    counts = Counter()
    for n in (1,2,3,4):
        for _ in range(20):
            p = [rng.sample(range(n),n) for e in rim]
            deleted = rng.sample(rim,rng.randrange(10))
            counts[n,compare(n,lift(n,p,deleted))[0]] += 1
    print('random', sorted(counts.items()))
    assert check_apex_t(4,lift(4,r1),r1_orders)
    print('R1 T witness verified')
    for n,p in [(4,r1),(6,ex6),(8,ex8)]:
        found = local_obstructions(n,lift(n,p))
        print('single-center',n, sorted(found),next(iter(found.values()),None))
    h = lift(4,ex27)
    print('EX27',compare(4,h),certificate(4,h))
    print('EX27 single-center',independent_site_counts(4,h))
    print('EX27 disjoint, theta, final ranks',check_ex27_products(h))
    import sys
    if '--samples' in sys.argv:
        sample_counts()
