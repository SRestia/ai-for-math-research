"""The six search families and the girth probes from plan.md."""
from controls import *
from collections import Counter
from functools import lru_cache
from scipy.optimize import linear_sum_assignment

def normalized(p):
    k=len(p[0])
    labels=[list(range(k))]+p[:6]
    inv=[[q.index(s) for s in range(k)] for q in labels]
    return [[inv[v][q[labels[u][s]]] for s in range(k)] for (u,v),q in zip(K,p)]

def canonical(p):
    p=normalized(p)
    seen={0:0}
    order=[0]
    for s in order:
        for q in p[6:]:
            t=q[s]
            if t not in seen:
                seen[t]=len(order)
                order.append(t)
    assert len(order)==len(p[0])
    return tuple(tuple(seen[q[s]] for s in order) for q in p[6:])

def regular4(p):
    return len(p[0])==4 and all(a[b[s]]==b[a[s]] for a,b in itertools.combinations(p[6:],2) for s in range(4))

def odd_quotients(p):
    k=len(p[0])
    targets=[d for d in range(3,k,2) if k%d==0]
    if not targets: return
    gens=p[6:]
    # Equivariant maps send a block partition to itself. Closure of point
    # identifications generates every intermediate partition containing them.
    singleton=tuple(range(k))
    todo=[singleton]
    seen={singleton}
    for labels in todo:
        block=[i for i,t in enumerate(labels) if t==labels[0]]
        d=len(block)
        if d in targets:
            part=sorted(set(labels))
            image=[part.index(t) for t in labels]
            q=[[image[g[t]] for t in part] for g in p]
            assert all(image[g[s]]==h[image[s]] for g,h in zip(p,q) for s in range(k))
            yield q,image
        if not any(x>d and x%d==0 for x in targets): continue
        for t in sorted(set(labels)) [1:]:
            parent=list(labels)
            def root(a):
                while a!=parent[a]:
                    a=parent[a]
                return a
            pairs=[(0,t)]
            for a,b in pairs:
                x,y=root(a),root(b)
                if x==y: continue
                parent[max(x,y)]=min(x,y)
                pairs.extend((g[x],g[y]) for g in gens)
            new=tuple(root(i) for i in range(k))
            if new in seen: continue
            seen.add(new)
            if len(set(new))>1 and any(v%new.count(0)==0 for v in targets):
                todo.append(new)

def torus(h):
    return crossing.torus_perms(*h)

def hnfs(k):
    return [(a,k//a,h) for a in range(1,k+1) if k%a==0 for h in range(a)]

def interleaved_periods():
    return [h for row in itertools.zip_longest(*(hnfs(k) for k in (8,12,16,18,20,24))) for h in row if h]

def swap(p,e,s,t):
    p[e][s],p[e][t]=p[e][t],p[e][s]

def family1(j,rng,mothers):
    mask=mothers[j//4]
    d=(2,4,6,8)[j%4]
    cyclic=(j//4+j%4)%2==0
    return refine(mask_p(mask),d,rng,cyclic),dict(mask=mask,d=d,cyclic=cyclic)

def family2(j,rng,mothers):
    if j%2==0:
        mask=rng.choice(mothers)
        p=refine(mask_p(mask),7,rng)
        changes=[]
        for i in rng.sample(range(6,18),(1,2,4)[(j//2)%3]):
            s,t=rng.randrange(7),7+rng.randrange(7)
            swap(p,i,s,t)
            changes.append([i,s,t])
        return p,dict(mask=mask,swaps=changes,type='broken-two')
    periodic=j%4==1
    h=rng.choice(hnfs(7)) if periodic else None
    q=torus(h) if periodic else [list(range(7)) for _ in range(6)]+[list(range(1,7))+[0]]+[rng.sample(range(7),7) for _ in range(11)]
    p=[[2*t+(b^r) for t,b in zip(g,[rng.randrange(2) for _ in g]) for r in (0,1)] for g in q]
    return p,dict(type='seven-pairs',hnf=h,parent_perms=q)

def join(k,rng,j,parents):
    opts=[(a,k-a) for a in (2,4,6) if 2*a<=k]
    a,b=rng.choice(opts)
    h=rng.choice(hnfs(a))
    h2=rng.choice([t for t in hnfs(b) if t!=h])
    p1,p2=torus(h),torus(h2)
    p=[u+[a+t for t in v] for u,v in zip(p1,p2)]
    targeted=j%2==0
    cert=[]
    if targeted:
        key=('join',h)
        if key not in parents:
            with sqlite3.connect(ROOT/'results.sqlite') as c:
                blob=c.execute('select cert from runs where id=?',(f'torus-{h[0]}-{h[1]}-{h[2]}',)).fetchone()[0]
            parents[key]=np.frombuffer(zlib.decompress(blob),'<u2').reshape(-1,2).tolist()
        cert=parents[key]
    untouched=set(range(18))
    changes=[]
    for _ in range((1,2,4)[j%3]):
        cand=sorted({e for pair in cert for e in pair if e//a in untouched})
        if cand:
            eid=rng.choice(cand)
            i,s=divmod(eid,a)
        else:
            i,s=rng.choice(sorted(untouched)),rng.randrange(a)
        untouched.remove(i)
        t=a+rng.randrange(b)
        swap(p,i,s,t)
        changes.append((i,s,t))
    G=graph(K,p)
    dirs=[1,3,2,6,4,5]
    rotation={u:sorted(G[u],key=lambda v:dirs.index((v//k-u//k)%7)) for u in G}
    emb=nx.PlanarEmbedding()
    emb.set_data(rotation)
    from regions import faces
    _,walks=faces(emb)
    genus=(2-len(G)+G.number_of_edges()-len(walks))//2 if nx.is_connected(G) else None
    return p,dict(hnf=[h,h2],targeted=targeted,swaps=changes,rotation_genus=genus)

@lru_cache(None)
def emulator():
    old,edges=json.loads((ROOT/'../../../ry.json').read_text())
    colors=[[6,0,3,1,4,2,5].index(x) for x in old]
    arr=np.ones((len(old),len(old)),dtype=np.int32)
    for a,b in edges:
        arr[a,b]=arr[b,a]=0
    for a,c in enumerate(colors):
        assert {colors[b] for b in np.flatnonzero(arr[a]==0)}=={u+v-c for u,v in K if c in (u,v)}
    return arr,[[i for i,c in enumerate(colors) if c==v] for v in range(7)]

def emu(k,rng):
    arr,groups=emulator()
    def match(anchors):
        p=[]
        paid=[]
        for i,(a,b) in enumerate(K):
            left=rng.sample(range(k),k)
            right=rng.sample(range(k),k)
            cost=arr[np.ix_([anchors[a][s] for s in left],[anchors[b][s] for s in right])]
            ix,jx=linear_sum_assignment(cost)
            perm=[0]*k
            for x,y in zip(ix,jx):
                s,t=left[x],right[y]
                perm[s]=t
                if cost[x,y]: paid.append((i,s,t))
            p.append(perm)
        return p,paid
    anchors=[rng.sample(g,k) if len(g)>=k else rng.choices(g,k=k) for g in groups]
    p,paid=match(anchors)
    best=(not nx.is_connected(graph(K,p)),len(paid))
    start_cost=len(paid)
    for _ in range(12):
        trial=[x[:] for x in anchors]
        for _ in range(rng.randint(1,3)):
            a=rng.randrange(7)
            trial[a][rng.randrange(k)]=rng.choice(groups[a])
        q,cost=match(trial)
        score=(not nx.is_connected(graph(K,q)),len(cost))
        if score<=best:
            best,p,paid,anchors=score,q,cost,trial
    return p,dict(anchors=anchors,paid=paid,initial_cost=start_cost)

@lru_cache(None)
def cycles():
    index={e:i for i,e in enumerate(K)}
    out=[]
    for n in (3,4):
        for seq in itertools.permutations(range(7),n):
            if seq[0]!=min(seq) or seq[1]>seq[-1]: continue
            seq2=seq[1:]+seq[:1]
            es=[tuple(sorted(e)) for e in zip(seq,seq2)]
            if all(e in index for e in es):
                out.append([(index[e],u<v) for (u,v),e in zip(zip(seq,seq2),es)])
    return out

def short(p):
    k=len(p[0])
    inverse=[[q.index(t) for t in range(k)] for q in p]
    bad=[]
    for word in cycles():
        for s in range(k):
            t=s
            for i,pos in word:
                t=(p[i] if pos else inverse[i])[t]
            if t==s:
                i,pos=word[0]
                bad.append((len(word),i,s if pos else inverse[i][s]))
    return bad

def probe(k,rng):
    p=[list(range(k)) for _ in range(6)]+[rng.sample(range(k),k) for _ in range(12)]
    bad=short(p)
    old=len(bad)
    for _ in range(32):
        if not bad: break
        _,i,s=rng.choice(bad)
        t=(s+rng.randrange(1,k))%k
        swap(p,i,s,t)
        new=short(p)
        if len(new)<=len(bad): bad=new
        else: swap(p,i,s,t)
    return p,dict(initial=old,triangles=sum(x[0]==3 for x in bad),squares=sum(x[0]==4 for x in bad))

def mutate(j,rng,seeds,cache):
    name,p=seeds[j//8]
    k=len(p[0])
    if name not in cache:
        cache[name]=[run(K,p,order=o)['cert'] for o in (None,1222,2444)]
        assert all(cache[name])
    certs=cache[name]
    support=[{e for pair in c for e in pair} for c in certs]
    q=[g[:] for g in p]
    changed=set()
    swaps=[]
    for _ in range(1+j%4):
        pool=sorted(set().union(*support)-changed)
        if not pool: break
        rng.shuffle(pool)
        eid=max(pool,key=lambda e:sum(e in s and not changed&s for s in support))
        i,s=divmod(eid,k)
        opts=[t for t in range(k) if t!=s and i*k+t not in changed]
        if not opts: break
        t=rng.choice(opts)
        swap(q,i,s,t)
        changed.update((eid,i*k+t))
        swaps.append([i,s,t])
    replay=[a for a,s in enumerate(support) if not changed&s]
    for a in replay: verify_dep(K,q,certs[a],1)
    return q,dict(parent=name,swaps=swaps,hit=[len(changed&s) for s in support],
                  replay=replay,orders=[None,1222,2444])

def archive_lineages():
    """Replay generation claims and store all original mutation certificates."""
    with sqlite3.connect(ROOT/'results.sqlite',timeout=300) as c:
        c.execute("pragma journal_mode=MEMORY")
        c.execute("create table if not exists mutation_proofs(parent text, ordering text, support text, cert blob, primary key(parent,ordering))")
        arr,_=emulator()
        for raw,m in c.execute("select perms,details from runs where family='Q5' and status='A_UNSAT'"):
            p=json.loads(raw)
            m=json.loads(m)['construction']
            anchors=m['anchors']
            paid=[[i,s,t] for i,((a,b),q) in enumerate(zip(K,p)) for s,t in enumerate(q)
                  if arr[anchors[a][s],anchors[b][t]]]
            assert paid==sorted(m['paid'])
        for raw,m in c.execute("select perms,details from runs where family='Q7' and status='A_UNSAT'"):
            G=graph(K,json.loads(raw))
            m=json.loads(m)['construction']
            triangles=sum(len(set(G[u])&set(G[v])) for u,v in G.edges)//3
            squares=sum(n*(n-1)//2 for u,v in itertools.combinations(G,2)
                        for n in [len(set(G[u])&set(G[v]))])//2
            assert (triangles,squares)==(m['triangles'],m['squares'])
        cache={}
        for raw,m in c.execute("select perms,details from runs where family='Q6'"):
            p=json.loads(raw)
            m=json.loads(m)['construction']
            parent=m['parent']
            q=json.loads(c.execute("select perms from runs where id=?",(parent,)).fetchone()[0])
            k=len(q[0])
            if parent not in cache:
                supports=[]
                for o in m['orders']:
                    cert=run(K,q,order=o)['cert']
                    verify_dep(K,q,cert,1)
                    support=sorted({e for pair in cert for e in pair})
                    c.execute("insert or replace into mutation_proofs values(?,?,?,?)",(parent,str(o),dump(support),zlib.compress(np.asarray(cert,'<u2').tobytes())))
                    supports.append(set(support))
                cache[parent]=supports
            changed=set()
            for e,s,t in m['swaps']:
                swap(q,e,s,t)
                changed.update([e*k+s,e*k+t])
            assert q==p and m['hit']==[len(changed&s) for s in cache[parent]]
        c.commit()
        print('Replayed emulator repairs, triangle/square counts, and all mutation supports.')

if __name__=='__main__':
    archive_lineages()
