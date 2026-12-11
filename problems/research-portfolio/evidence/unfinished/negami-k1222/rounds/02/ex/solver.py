"""Exact streamed-prefix GF(2) solver, with reproducible row dependencies."""
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
             "NUMBA_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[name] = "1"
import sys
sys.dont_write_bytecode = True
import itertools
import time
from pathlib import Path
import numpy as np
from numba import njit
import psutil
import networkx as nx

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "../../01/q2"))
import crossing
K = crossing.K

def graph(base, p):
    k = len(p[0])
    assert len(base) == len(p) and all(sorted(x) == list(range(k)) for x in p)
    n = (1 + max(map(max,base))) * k
    G = nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from(crossing.lift(base,p,k))
    for v in G:
        want = sorted(a+b-v//k for a,b in base if v//k in (a,b))
        assert sorted(t//k for t in G[v]) == want
    return G

def tables(base, p, full=False, shuffle=None):
    k = len(p[0])
    edges = np.asarray(crossing.lift(base,p,k), dtype=np.int32)
    groups = [[] for _ in range(4)]
    for j, f in enumerate(base):
        for i in range(j+1):
            common = set(base[i]).intersection(f)
            g = 3 if i==j else 0 if not common else 1 if common=={0} else 2
            if not full and g>1:
                continue
            groups[g].append((i,j))
    blocks = []
    for g in groups:
        arr = makepairs(edges, np.asarray(g,dtype=np.int32).reshape(-1,2), k)
        if shuffle is not None:
            shuffle.shuffle(arr)
        blocks.append(arr)
    return edges, np.vstack(blocks), np.cumsum([len(a) for a in blocks])

@njit
def makepairs(edges, blocks,k):
    out = np.empty((len(blocks)*k*k,2),np.int32)
    count = 0
    for i,j in blocks:
        for u in range(i*k,(i+1)*k):
            a,b = edges[u]
            for v in range(j*k,(j+1)*k):
                c,d = edges[v]
                if (i==j and u>=v) or a==c or a==d or b==c or b==d:
                    continue
                out[count,0],out[count,1] = u,v
                count += 1
    return out[:count]

@njit
def fill(row, es, pair,n):
    i,j = pair
    a,b = es[i]
    c,d = es[j]
    row[0] = np.uint64((a<c<b) != (a<d<b))
    for e,v,l,h in ((i,c,a,b),(i,d,a,b),(j,a,c,d),(j,b,c,d)):
        col = 1+e*(n-2)+v-int(l<v)-int(h<v)
        row[col//64] |= np.uint64(1)<<np.uint64(col%64)

@njit
def highbit(w):
    b = 0
    for s in (32,16,8,4,2,1):
        if w>>np.uint64(s):
            w >>= np.uint64(s)
            b += s
    return b

@njit
def eliminate(es,pairs,n,solve):
    nc = 1+len(es)*(n-2)
    nw = (nc+63)//64
    basis = np.empty((len(pairs),nw),np.uint64)
    piv = np.full(nc,-1,np.int32)
    row = np.zeros(nw,np.uint64)
    dependency = np.zeros(len(pairs),np.uint8)
    fail = -1
    rank = ops = words = 0
    for r in range(len(pairs)):
        row[:] = 0
        fill(row,es,pairs[r],n)
        w = min(nw-1, ((1+(pairs[r,1]+1)*(n-2))//64))
        while w>=0:
            if row[w]==0:
                w -= 1
                continue
            bit = 64*w+highbit(row[w])
            if bit==0:
                fail = r
                break
            prev = piv[bit]
            if prev<0:
                piv[bit] = r
                basis[r,:w+1] = row[:w+1]
                rank += 1
                break
            for h in range(w+1):
                row[h] ^= basis[prev,h]
            ops += 1
            words += w+1
        if fail>=0:
            break
    answer = np.zeros(nc,np.uint8)
    if fail>=0:
        dependency[fail] = 1
        for r in range(fail,-1,-1):
            if not dependency[r]:
                continue
            row[:] = 0
            fill(row,es,pairs[r],n)
            for w in range(min(nw-1,((1+(pairs[r,1]+1)*(n-2))//64)),-1,-1):
                done = False
                while row[w]:
                    bit = 64*w+highbit(row[w])
                    if bit==0 or piv[bit]==r:
                        done = True
                        break
                    prev = piv[bit]
                    assert 0<=prev<r
                    dependency[prev] ^= 1
                    for h in range(w+1):
                        row[h] ^= basis[prev,h]
                if done:
                    break
    elif solve:
        for col in range(1,nc):
            r = piv[col]
            if r<0:
                continue
            val = int(basis[r,0] & np.uint64(1))
            for b in range(1,col):
                if answer[b]:
                    val ^= int((basis[r,b//64]>>np.uint64(b%64)) & np.uint64(1))
            answer[col] = val
    return fail, rank, ops, words, dependency, answer

def verify_dep(base,p,cert,level):
    k = len(p[0])
    es = crossing.lift(base,p,k)
    left = set()
    rhs = 0
    for i,j in cert:
        a,b = es[i]
        c,d = es[j]
        assert len({a,b,c,d}) == 4
        common = {a//k,b//k} & {c//k,d//k}
        stage = 0 if not common else 1 if common=={0} else 3 if len(common)==2 else 2
        assert stage<=level
        lhs_terms = {(i,c),(i,d),(j,a),(j,b)}
        left.symmetric_difference_update(lhs_terms)
        rhs ^= sorted(((a,0),(b,0),(c,1),(d,1)))[0][1] == sorted(((a,0),(b,0),(c,1),(d,1)))[2][1]
    assert not left and rhs==1

def run(base,p,full=False,order=None,solution=False):
    start = time.perf_counter()
    G = graph(base,p)
    assert nx.is_connected(G)
    es,pairs,ends = tables(base,p,full, None if order is None else np.random.default_rng(order))
    n = len(G)
    built = time.perf_counter()
    fail,rank,ops,words,dep,ans = eliminate(es,pairs,n,solution)
    ended = time.perf_counter()
    level = int(np.searchsorted(ends,fail,side='right')) if fail>=0 else (4 if full else 2)
    cert = pairs[dep.astype(bool)].tolist()
    if cert:
        verify_dep(base,p,cert,level)
    bits = None
    if solution and fail<0:
        bits = []
        for i,(a,b) in enumerate(es.tolist()):
            xs = [v for v in range(n) if v not in (a,b)]
            bits.append(format(sum(int(ans[1+i*(n-2)+t])<<v for t,v in enumerate(xs)), f'0{(n+3)//4}x'))
        for i,j in pairs:
            a,b = map(int,es[i])
            c,d = map(int,es[j])
            x,y = int(bits[i],16),int(bits[j],16)
            assert ((x>>c ^ x>>d ^ y>>a ^ y>>b)&1)==((a<c<b)!=(a<d<b))
    return dict(level=level, cert=cert, bits=bits, rows=int(fail+1 if fail>=0 else len(pairs)),
                A_rows=int(ends[0]),B_rows=int(ends[1]-ends[0]), rank=rank,xors=ops,words=words,
                build_s=built-start,elim_s=ended-built,elapsed=time.perf_counter()-start,
                peak_RSS=psutil.Process().memory_info().peak_wset)

def mask_p(mask, size=12):
    return [[0,1] for _ in range(6)]+[[1,0] if mask>>i&1 else [0,1] for i in range(size)]
