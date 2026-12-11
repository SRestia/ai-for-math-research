"""Independent reconstruction of equations, quotient maps and spherical regions."""
import os
os.environ['OMP_NUM_THREADS']='1'
import itertools
import json
import sqlite3
import struct
import zlib
from collections import Counter, defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent
K=[(u,v) for u,v in itertools.combinations(range(7),2) if (u,v) not in [(1,2),(3,4),(5,6)]]

def rebuild(base,p):
    k=len(p[0])
    n=(1+max(max(e) for e in base))*k
    assert len(base)==len(p) and all(sorted(t)==list(range(k)) for t in p)
    edges=[(u*k+s,v*k+t) for (u,v),perm in zip(base,p) for s,t in enumerate(perm)]
    adj=[[] for _ in range(n)]
    for u,v in edges:
        adj[u].append(v)
        adj[v].append(u)
    for s,neighbors in enumerate(adj):
        assert sorted(t//k for t in neighbors)==sorted(sum(e)-s//k for e in base if s//k in e)
    visited={0}
    order=[0]
    for u in order:
        for v in adj[u]:
            if v not in visited:
                visited.add(v)
                order.append(v)
    return edges,len(order)==n

def kind(a,b,c,d,k):
    assert len({a,b,c,d})==4
    common={a//k,b//k}&{c//k,d//k}
    return 0 if not common else 1 if common=={0} else 2 if len(common)==1 else 3

def crossing(a,b,c,d):
    word=sorted(((a,0),(b,0),(c,1),(d,1)))
    return word[0][1]==word[2][1]

def check_negative(edges,k,cert,stage):
    parity=set()
    rhs=False
    kinds=set()
    for i,j in cert:
        assert 0<=i<j<len(edges)
        a,b=edges[i]
        c,d=edges[j]
        kinds.add(kind(a,b,c,d,k))
        parity.symmetric_difference_update(((i,c),(i,d),(j,a),(j,b)))
        rhs^=crossing(a,b,c,d)
    assert not parity and rhs and max(kinds)==stage

def positive_A(base,p,edges):
    # Independent proof of the A prefix. Use unpacked vertex columns and
    # Python integers, in the reverse base-pair order from the native solver.
    k=len(p[0])
    n=7*k
    basis={}
    pairs=[(i,j) for i,j in itertools.combinations(range(len(base)),2) if set(base[i]).isdisjoint(base[j])]
    def rows():
        for i,j in reversed(pairs):
            for f in range(j*k,(j+1)*k):
                c,d=edges[f]
                for e in range(i*k,(i+1)*k):
                    a,b=edges[e]
                    yield ((1<<(1+e*n+c))|(1<<(1+e*n+d))|
                           (1<<(1+f*n+a))|(1<<(1+f*n+b))|((a<c<b)!=(a<d<b)))
    for row in rows():
        while row>1:
            i=row.bit_length()-1
            if i not in basis:
                basis[i]=row
                break
            row^=basis[i]
        assert row!=1
    value=1
    for i,r in sorted(basis.items()):
        if (value&r).bit_count()%2: value|=1<<i
    assert all((r&value).bit_count()%2==0 for r in rows())
    return [format((value>>(1+i*n))&((1<<n)-1),f'0{(n+3)//4}x') for i in range(len(edges))]

def normalize(p):
    k=len(p[0])
    L=[list(range(k))]+p[:6]
    return [[L[v].index(q[L[u][s]]) for s in range(k)] for (u,v),q in zip(K,p)]

def iso(q,r):
    # Check an actual conjugation at every port.
    q,r=normalize(q),normalize(r)
    m={0:0}
    order=[0]
    for u in order:
        for a,b in zip(q,r):
            if a[u] not in m:
                m[a[u]]=b[m[u]]
                order.append(a[u])
            assert m[a[u]]==b[m[u]]
    assert sorted(m.values())==list(range(len(q[0])))

def geometry(edges,k,meta):
    rot={int(s):v for s,v in meta['rotation'].items()}
    darts={(a,b) for u,v in edges for a,b in [(u,v),(v,u)]}
    assert {(u,v) for u,neigh in rot.items() for v in neigh}==darts
    F=meta['face_walks']
    face={}
    for i,w in enumerate(F):
        for j,u in enumerate(w):
            v=w[(j+1)%len(w)]
            assert (u,v) not in face
            face[u,v]=i
            assert w[(j+2)%len(w)]==rot[v][rot[v].index(u)-1]
    assert set(face)==darts and len(rot)-len(edges)+len(F)==2
    ab=meta['ab']
    # Merge face labels with union-find, including nested skeleton components.
    P=list(range(len(F)))
    def root(i):
        while P[i]!=i: i=P[i]
        return i
    for u,v in edges:
        if u//k in ab or v//k in ab:
            P[root(face[u,v])]=root(face[v,u])
    groups=defaultdict(list)
    for i in range(len(F)): groups[root(i)].append(i)
    assert sorted(groups.values())==meta['regions']
    boundary=[]
    for group,(aa,bb) in zip(meta['regions'],meta['vertices']):
        verts={v for i in group for v in F[i] if v//k in ab}
        assert sorted(v for v in verts if v//k==ab[0])==aa
        assert sorted(v for v in verts if v//k==ab[1])==bb
        boundary.append(sum(1 for i in group for j,u in enumerate(F[i])
                            if u//k not in ab and F[i][j-1]//k not in ab))
    assert meta['fail']==[i for i,(a,b) in enumerate(meta['vertices']) if len(a)!=len(b)]
    assert all(not a or not b for a,b in meta['vertices'])
    return boundary

def audit():
    db=sqlite3.connect(ROOT/'results.sqlite')
    db.execute("pragma journal_mode=MEMORY")
    db.execute("create table if not exists audit(id text primary key, detail text)")
    hist=Counter()
    for key,family,k,status,raw,sha,details,blob in db.execute("select * from runs order by rowid"):
        import hashlib
        assert hashlib.sha256(raw.encode()).hexdigest()==sha
        p=json.loads(raw)
        d=json.loads(details)
        base=d.get('base',K)
        edges,connected=rebuild(base,p)
        assert connected==(status!='DISCONNECTED')
        audit={}
        if family=='region':
            audit['boundary_lengths']=geometry(edges,k,d)
        elif status=='QUOTIENT':
            q=d['proof']['quotient']
            image=d['proof']['image']
            pn=normalize(p)
            assert len(set(Counter(image).values()))==1 and len(pn[0])//len(q[0])%2==1
            assert all(image[g[s]]==h[image[s]] for g,h in zip(pn,q) for s in range(k))
            if 'parent' in d['proof']:
                st,dat=db.execute('select status,perms from runs where id=?',(d['proof']['parent'],)).fetchone()
                assert st in ('A_UNSAT','B_UNSAT')
                iso(q,json.loads(dat))
            else:
                assert len(q[0])==4
                assert all(a[b[s]]==b[a[s]] for a,b in itertools.combinations(q,2) for s in range(4))
            audit['quotient_checked']=True
        elif status=='DUPLICATE':
            dat,=db.execute("select perms from runs where id=?",(d['duplicate'],)).fetchone()
            assert normalize(p)==normalize(json.loads(dat))
        if blob:
            cert=list(struct.iter_unpack('<HH',zlib.decompress(blob)))
            check_negative(edges,k,cert,d['level'])
            audit['certificate_rows']=len(cert)
        if status=='B_UNSAT' and (family.startswith('Q') or family=='calibration'):
            audit['A_hex']=positive_A(K,p,edges)
        if d.get('bits'):
            x=list(map(lambda h:int(h,16),d['bits']))
            for i,j in itertools.combinations(range(len(edges)),2):
                a,b=edges[i]
                c,f=edges[j]
                if len({a,b,c,f})<4: continue
                t=kind(a,b,c,f,k)
                if t>1 and status=='AB_SAT': continue
                assert ((x[i]>>c ^ x[i]>>f ^ x[j]>>a ^ x[j]>>b)&1)==crossing(a,b,c,f)
        db.execute("insert or replace into audit values(?,?)",(key,json.dumps(audit,separators=(',',':'))))
        hist[family,status]+=1
    db.commit()
    print('Verified every record',sum(hist.values()),flush=True)

if __name__=='__main__':
    audit()
