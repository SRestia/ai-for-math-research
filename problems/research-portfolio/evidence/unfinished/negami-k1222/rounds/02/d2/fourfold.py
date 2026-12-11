"""Fourfold covers, with arbitrary S4 edge matchings. Run with python -B."""
from itertools import combinations, permutations
from time import monotonic
import numpy as np
from numba import njit, prange, set_num_threads, get_num_threads, types
from numba.extending import intrinsic
from llvmlite import ir
from check_x1 import test_lift


@intrinsic
def high_bit(typingctx, val):
    def codegen(context, builder, sig, args):
        i64 = ir.IntType(64)
        return builder.sub(ir.Constant(i64,63), builder.ctlz(args[0], ir.Constant(ir.IntType(1),0)))
    return types.int64(types.uint64), codegen


def graph_data(cols, full=False):
    n=3+cols
    graph=[(0,i) for i in range(1,n)]+[(i,j) for j in range(3,n) for i in (1,2)]
    if full:
        graph += [(i,j) for i in (3,4) for j in (5,6)]
    row_pairs=[]
    for i,j in combinations(range(len(graph)),2):
        common=set(graph[i]) & set(graph[j])
        if not common or common == {0}:
            for s in range(4):
                for t in range(4):
                    if not common or s != t:
                        row_pairs.append((4*i+s,4*j+t))
    return graph,np.asarray(graph,np.int64),np.asarray(row_pairs,np.int64)


@njit
def linear(check_graph, pairs, p, words):
    n=4*(1+check_graph.max())
    ne=4*len(check_graph)
    hi=np.empty(ne,np.int64)
    lo=np.empty(ne,np.int64)
    for e in range(ne):
        i,s=divmod(e,4)
        a,b=check_graph[i]
        lo[e]=4*a+s
        hi[e]=4*b+p[words[i],s]
    length=(n*ne+1+63)//64
    pivots=np.empty((n*ne+1,length),np.uint64)
    used=np.zeros(n*ne+1,np.uint8)
    row=np.empty(length,np.uint64)
    one=np.uint64(1)
    for j in range(len(pairs)):
        e,f=pairs[j]
        a,b,c,d=lo[e],hi[e],lo[f],hi[f]
        row[:]=0
        row[0]=int((a<c<b) != (a<d<b))
        for bit in (1+n*e+c,1+n*e+d,1+n*f+a,1+n*f+b):
            row[bit//64] |= one << np.uint64(bit % 64)
        w=(1+n*f+max(a,b))//64
        while w >= 0:
            v=row[w]
            if v == 0:
                w-=1
                continue
            lead=64*w+high_bit(v)
            if lead==0:
                return False
            if not used[lead]:
                used[lead]=1
                for k in range(w+1):
                    pivots[lead,k]=row[k]
                break
            for k in range(w+1):
                row[k] ^= pivots[lead,k]
    return True


def group_data():
    perms=list(permutations(range(4)))
    def inverse(x):
        return tuple(x.index(i) for i in range(4))
    inv=np.array([perms.index(inverse(p)) for p in perms],np.int64)
    transform=[]
    for sigma in perms:
        change=[perms.index(tuple(sigma[p[j]] for j in inverse(sigma))) for p in perms]
        for flip in (0,1):
            transform.append([24*change[(x,y)[flip]]+change[(y,x)[flip]]
                              for x,y in (divmod(z,24) for z in range(576))])
    return np.asarray(perms,np.int64),inv,np.array(transform,np.int64)


@njit
def sort3(a,b,c):
    if a>b: a,b=b,a
    if b>c: b,c=c,b
    if a>b: a,b=b,a
    return a,b,c


@njit
def sort4(a,b,c,d):
    if a>b: a,b=b,a
    if c>d: c,d=d,c
    if a>c: a,c=c,a
    if b>d: b,d=d,b
    if b>c: b,c=c,b
    return a,b,c,d


@njit
def ptr(a,b,c):
    return a+b*(b+1)//2+c*(c+1)*(c+2)//6


@njit
def triples(trans):
    size=trans.shape[1]
    ids=np.zeros(ptr(size-1,size-1,size-1)+1,np.int32)
    out=[(0,0,0)]
    for c in range(size):
        for b in range(c+1):
            for a in range(b+1):
                if ids[ptr(a,b,c)]:
                    continue
                i=len(out)
                out.append((a,b,c))
                for f in trans:
                    x,y,z=sort3(f[a],f[b],f[c])
                    ids[ptr(x,y,z)]=i
    return ids,np.array(out)


@njit(parallel=True)
def test_cores(reps,g,pairs,p):
    out=np.zeros(len(reps),np.uint8)
    for j in prange(len(reps)):
        words=np.zeros(len(g),np.int64)
        for i,col in enumerate(reps[j]):
            words[2+len(reps[j])+2*i]=col//24
            words[3+len(reps[j])+2*i]=col%24
        out[j]=linear(g,pairs,p,words)
    return out


@njit
def fours(good,trans):
    size=trans.shape[1]
    out=[(0,0,0,0)]
    for a in range(size):
        if a != trans[:,a].min():
            continue
        for b in range(a,size):
            if trans[:,b].min()<a:
                continue
            for c in range(b,size):
                if not good[ptr(a,b,c)] or trans[:,c].min()<a:
                    continue
                for d in range(c,size):
                    if not (good[ptr(a,b,d)] and good[ptr(a,c,d)] and good[ptr(b,c,d)]):
                        continue
                    rep=(a,b,c,d)
                    for f in trans:
                        if sort4(f[a],f[b],f[c],f[d]) < rep:
                            break
                    else:
                        out.append(rep)
    return np.array(out[1:])


@njit
def packed(a,b,c,d):
    return ((a*576+b)*576+c)*576+d


@njit
def expand(reps,trans):
    keys=np.empty(len(reps)*len(trans),np.int64)
    for i,rep in enumerate(reps):
        a,b,c,d=rep
        for j,f in enumerate(trans):
            x,y,z,w=sort4(f[a],f[b],f[c],f[d])
            keys[len(trans)*i+j]=packed(x,y,z,w)
    return np.unique(keys)


@njit
def have(keys,a,b,c,d):
    x,y,z,w=sort4(a,b,c,d)
    key=packed(x,y,z,w)
    i=np.searchsorted(keys,key)
    return i<len(keys) and keys[i]==key


@njit
def column_back(col1,col2,index,inv):
    a=(col1//24 if index==0 else col1%24)
    b=(col2//24 if index==0 else col2%24)
    return 24*inv[a]+inv[b]


@njit(parallel=True)
def join(reps,keys,good,inv,maps,g,pairs,p,offsets,witnesses):
    counts=np.zeros((len(reps),3),np.int64)
    for i in prange(len(reps)):
        for order in maps:
            c0,c1,c2,c3=reps[i,order[0]],reps[i,order[1]],reps[i,order[2]],reps[i,order[3]]
            u0,u1=column_back(c0,c1,0,inv),column_back(c0,c1,1,inv)
            v0,v1=column_back(c2,c3,0,inv),column_back(c2,c3,1,inv)
            options=[0]
            for z in range(576):
                a,b,c=sort3(u0,u1,z)
                if good[ptr(a,b,c)]:
                    options.append(z)
            for j in range(1,len(options)):
                z=options[j]
                for k in range(1,len(options)):
                    w=options[k]
                    if not have(keys,u0,u1,z,w):
                        continue
                    counts[i,0]+=1
                    v2,v3=column_back(z,w,0,inv),column_back(z,w,1,inv)
                    if not have(keys,v0,v1,v2,v3):
                        continue
                    counts[i,1]+=1
                    words=np.zeros(18,np.int64)
                    for t in range(4):
                        col=reps[i,order[t]]
                        words[6+2*t],words[7+2*t]=divmod(col,24)
                    words[14],words[16]=divmod(z,24)
                    words[15],words[17]=divmod(w,24)
                    if len(offsets):
                        pos=offsets[i]+counts[i,1]-1
                        witnesses[pos,:]=words
                    if linear(g,pairs,p,words):
                        counts[i,2]+=1
    return counts


def run():
    start=monotonic()
    def log(*s): print(round(monotonic()-start,2),*s,flush=True)
    set_num_threads(min(get_num_threads(),12))
    p,inv,trans=group_data()
    rng=np.random.default_rng(714)
    for cols,full in [(3,False),(4,False),(4,True)]:
        base,g,pairs=graph_data(cols,full)
        for j in range(64):
            words=rng.integers(24,size=len(g))
            words[:cols+2]=0
            assert linear(g,pairs,p,words)==(test_lift(base,p[words].tolist(),4)=='consistent')
    log('direct equation controls passed')
    ids,t=triples(trans)
    log('triple representatives',len(t)-1)
    _,g,pairs=graph_data(3)
    ok=test_cores(t,g,pairs,p)
    good=ok[ids]
    log('compatible triple orbits',ok[1:].sum(),'unordered triples',good.sum())
    f=fours(good,trans)
    log('four-column representatives after triple restrictions',len(f))
    _,g,pairs=graph_data(4)
    f=f[test_cores(f,g,pairs,p).astype(bool)]
    log('compatible four-column orbits',len(f))
    keys=expand(f,trans)
    log('compatible unordered quadruples',len(keys))
    orders=np.array([(0,1,2,3),(0,2,1,3),(0,3,1,2)],np.int64)
    base,g,pairs=graph_data(4,True)
    acc=join(f,keys,good,inv,orders,g,pairs,p,np.empty(0,np.int64),np.empty((0,18),np.int64))
    n=acc.sum(axis=0)
    log('two cores, three cores, full survivors',list(map(int,n)))
    assert n[2]==0
    active=acc[:,1]>0
    offsets=np.cumsum(acc[active,1])-acc[active,1]
    witnesses=np.full((n[1],18),-1,np.int64)
    recount=join(f[active],keys,good,inv,orders,g,pairs,p,offsets,witnesses)
    assert np.array_equal(recount,acc[active]) and (witnesses>=0).all()
    stages={'A':0,'B':0,'consistent':0}
    assert len(f)==12400
    for w in witnesses:
        perms=p[w].tolist()
        for part in ((1,2),(3,4),(5,6)):
            ids=[i for i,(a,b) in enumerate(base) if a==0 or a in part or b in part]
            assert test_lift([base[i] for i in ids],[perms[i] for i in ids],4)=='consistent'
        stages[test_lift(base,perms,4)]+=1
    log('independent crown-cycle elimination on every final word',stages)
    assert stages['consistent']==0
    assert (len(t)-1,int(ok[1:].sum()),int(good.sum()),len(f),len(keys))==(673736,90240,4244279,12400,550137)
    assert list(n)==[9085614,1138,0]


if __name__=='__main__':
    run()
