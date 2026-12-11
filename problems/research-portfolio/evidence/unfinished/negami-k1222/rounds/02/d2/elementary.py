"""Exact extension sieve for elementary abelian monodromy. Run with python -B."""
from itertools import combinations, permutations, product
from functools import lru_cache
from collections import Counter
import numpy as np
from numba import njit
from check_x1 import RIM, SPOKES, test_lift

# Introduce the first five ordinary colors before the last one.
RIM_ORDER = sorted(RIM, key=lambda e: (max(e), min(e)))
BITS = {**dict.fromkeys(SPOKES, 0), **{e: 1 << i for i, e in enumerate(RIM_ORDER)}}


def local_models(kind):
    """All directly routed or internally vertex-disjoint subdivided models."""
    base = ([(a,b) for a in range(3) for b in range(3,6)] if kind == 3
            else list(combinations(range(5), 2)))
    cycles = ([[0,3*i,j,3*i+j] for i,j in product((1,2),repeat=2)] if kind == 3
              else [[a-1,b-1,i] for i,(a,b) in enumerate(base) if a])
    n = max(max(e) for e in base)+1
    models = set()
    for tail in permutations(range(1,7), n-1):
        if kind == 3 and (tail[0] > tail[1] or list(tail[2:]) != sorted(tail[2:])):
            continue
        if kind == 5 and list(tail) != sorted(tail):
            continue
        branch = (0,)+tail
        extra = set(range(7))-set(branch)

        def route(i, remaining, paths):
            if i == len(base):
                model = []
                for cyc in cycles:
                    v = 0
                    for j in cyc:
                        v ^= paths[j]
                    model.append(v)
                models.add(tuple(model))
                return
            a,b = (branch[j] for j in base[i])
            for size in range(len(remaining)+1):
                for inner in permutations(remaining, size):
                    path = (a,)+inner+(b,)
                    bits = [BITS.get(tuple(sorted(e))) for e in zip(path,path[1:])]
                    if None not in bits:
                        route(i+1, remaining-set(inner), paths+[sum(bits)])
        route(0,extra,[])
    return sorted(models)


def kernel_basis(values):
    targets = {}
    relations = []
    for j,v in enumerate(values):
        relation = 1 << j
        while v and v.bit_length() in targets:
            x,y = targets[v.bit_length()]
            v ^= x
            relation ^= y
        if v:
            targets[v.bit_length()] = v,relation
        else:
            relations.append(relation)
    return tuple(relations)


@lru_cache(None)
def compatible(kind, ker):
    dim = 4 if kind == 3 else 6
    free = [i for i in range(dim) if i+1 not in [v.bit_length() for v in ker]]
    generators = [0]*dim
    for j,i in enumerate(free):
        generators[i] = 1 << j
    for row in ker:
        pivot = row.bit_length()-1
        for i in range(pivot):
            if row >> i & 1:
                generators[pivot] ^= generators[i]
    base = ([(a,b) for a in range(3) for b in range(3,6)] if kind == 3
            else list(combinations(range(5),2)))
    tree = ([0,1,2,3,6] if kind == 3 else [0,1,2,3])
    gen = iter(generators)
    k = 1 << len(free)
    match = []
    for j in range(len(base)):
        z = 0 if j in tree else next(gen)
        match.append(tuple(v^z for v in range(k)))
    passed = test_lift(base,match,k) == 'consistent'
    assert passed == raw_local(base,match,k)
    return passed


def raw_local(base, match, k):
    """Check the local table independently with all original A/B rows."""
    n = k*(1+max(max(e) for e in base))
    edges = [(a*k+s,b*k+match[i][s]) for i,(a,b) in enumerate(base) for s in range(k)]
    pivots = {}
    for e,(a,b) in enumerate(edges):
        for f in range(e):
            c,d = edges[f]
            if len({a,b,c,d}) < 4:
                continue
            overlap = set(base[e//k]) & set(base[f//k])
            if overlap and overlap != {0}:
                continue
            row = int((a<c<b) != (a<d<b))
            for i,v in ((e,c),(e,d),(f,a),(f,b)):
                row |= 1 << (1+i*n+v)
            while row > 1:
                col = row.bit_length()-1
                if col not in pivots:
                    pivots[col] = row
                    break
                row ^= pivots[col]
            if row == 1:
                return False
    return True


def tables(rank, models):
    size = 1 << rank
    # Classify triples by their normalized coordinates. The fourth value
    # is either one of the at most eight triple sums, or is independent.
    names = {}
    lookup = np.zeros((size,size,size),np.int16)
    sums = np.zeros((size,size,size,8),np.uint8)
    for a,b,c in product(range(size),repeat=3):
        triple = (a,b,c)
        ker = kernel_basis(triple)
        if ker not in names:
            names[ker] = len(names)
        lookup[a,b,c] = names[ker]
        sums[a,b,c] = [0,a,b,a^b,c,a^c,b^c,a^b^c]
    choices = {}
    data = []
    for model in models:
        top = max(model).bit_length()-1
        last = next(i for i,m in enumerate(model) if m >> top)
        others = [i for i in range(4) if i != last]
        masks = [model[i] ^ (model[last] if model[i] >> top else 0) for i in others]
        masks.append(model[last] ^ (1 << top))
        pattern = tuple((i,model[i] >> top) for i in others)+(last,)
        if pattern not in choices:
            table = np.zeros((len(names),9),np.uint8)
            for ker, ident in names.items():
                example = tuple(map(int, np.argwhere(lookup == ident)[0]))
                for j,val in enumerate([*sums[example],size]):
                    orig = [0]*4
                    orig[last] = int(val)
                    for x,i in zip(example,others):
                        orig[i] = x ^ (int(val) if model[i] >> top else 0)
                    table[ident,j] = compatible(3,kernel_basis(orig))
            choices[pattern] = len(choices),table
        data.append([top,*masks,choices[pattern][0]])
    data.sort()
    offsets = np.searchsorted([d[0] for d in data],np.arange(13))
    return np.asarray(data,np.int64), offsets, lookup, sums, np.array([v[1] for v in choices.values()])


@njit
def evaluate(mask, vals):
    ans = 0
    i = 0
    while mask:
        if mask & 1:
            ans ^= vals[i]
        i += 1
        mask >>= 1
    return ans


@njit
def search(depth,dim,rank,vals,statistics,output,data,offsets,lookup,sums,table):
    if depth == 12:
        if dim == rank:
            output.append(vals.copy())
        return
    new_options = (1 << dim) + (dim < rank)
    allowed = (np.uint64(1) << np.uint64(new_options))-np.uint64(1)
    if dim + 12-depth == rank:
        allowed = np.uint64(1) << np.uint64(1 << dim)
    for j in range(offsets[depth],offsets[depth+1]):
        _,m1,m2,m3,m4,t = data[j]
        a,b,c = evaluate(m1,vals),evaluate(m2,vals),evaluate(m3,vals)
        h = evaluate(m4,vals)
        conf = table[t,lookup[a,b,c]]
        good = np.uint64(0)
        for i in range(8):
            if conf[i] != conf[8]:
                good |= np.uint64(1) << np.uint64(h ^ sums[a,b,c,i])
        if conf[8]:
            good = ~good
        allowed &= good
        if not allowed:
            return
    for v in range(new_options):
        if (allowed >> np.uint64(v)) & np.uint64(1):
            vals[depth] = v
            statistics[depth+1] += 1
            search(depth+1,dim+(v == 1 << dim),rank,vals,statistics,output,data,offsets,lookup,sums,table)


def run(rank):
    from numba.typed import List
    assert 1 <= rank <= 5
    models = local_models(3)
    args = tables(rank,models)
    stats = np.zeros(13,np.int64)
    output = List()
    output.append(np.zeros(12,np.int64))
    print('rank',rank,'K33 models',len(models),'order', RIM_ORDER,flush=True)
    search(0,0,rank,np.zeros(12,np.int64),stats,output,*args)
    n = len(output)-1
    print('prefix counts', stats,'K33 survivors',n,flush=True)
    five = local_models(5)
    surv = []
    for i in range(1,len(output)):
        vals = list(map(int, output[i]))
        def val(bits):
            z=0
            for j in range(12):
                if bits >> j & 1:
                    z ^= vals[j]
            return z
        if all(compatible(5,kernel_basis(tuple(map(val,model)))) for model in five):
            surv.append(vals)
    print('K5 models',len(five),'survivors',len(surv),flush=True)
    if rank >= 3:
        assert n == {3:25304,4:29330,5:5570}[rank] and not surv
    stages = Counter()
    for vals in surv:
        k = 1 << rank
        perms = [tuple(i^z for i in range(k)) for z in [0]*6+vals]
        stages[test_lift(SPOKES+RIM_ORDER,perms,k)] += 1
    print('full system',stages,flush=True)
    assert not stages['consistent']


if __name__ == '__main__':
    import sys
    for rank in map(int,sys.argv[1:]):
        run(rank)
