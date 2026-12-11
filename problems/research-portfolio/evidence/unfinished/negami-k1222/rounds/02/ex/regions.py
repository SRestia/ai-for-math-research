"""Enumerate planar two-covers and test faces of spherical cyclic refinements."""
from controls import *
from collections import Counter

def faces(emb):
    index = {}
    walks = []
    for u in emb:
        for v in emb.neighbors_cw_order(u):
            if (u,v) in index: continue
            face = emb.traverse_face(u,v)
            for a,b in zip(face,face[1:]+face[:1]):
                index[a,b] = len(walks)
            walks.append(face)
    return index,walks

def census(emb,ab,k):
    fi,walks = faces(emb)
    assert len(emb)-len(fi)//2+len(walks)==2
    dual = nx.Graph()
    dual.add_nodes_from(range(len(walks)))
    for (u,v),i in fi.items():
        if u//k in ab or v//k in ab:
            dual.add_edge(i,fi[v,u])
    groups = sorted(map(sorted,nx.connected_components(dual)))
    which = {i:j for j,group in enumerate(groups) for i in group}
    counts = [[[],[]] for _ in groups]
    for side,color in enumerate(ab):
        for s in range(k):
            u = k*color+s
            ids = {which[fi[u,v]] for v in emb.neighbors_cw_order(u)}
            assert len(ids)==1
            counts[ids.pop()][side].append(u)
    return dict(rotation={str(u):list(emb.neighbors_cw_order(u)) for u in emb},
                face_walks=walks,regions=groups,vertices=counts,
                fail=[i for i,(x,y) in enumerate(counts) if len(x)!=len(y)])

def branched(p,base,emb,d,F,H):
    fi,walks = faces(emb)
    dual = nx.Graph()
    for (u,v),i in fi.items():
        dual.add_edge(i,fi[v,u],dart=(u,v))
    path = nx.shortest_path(dual,F,H)
    add = Counter()
    for i,j in zip(path,path[1:]):
        u,v = dual[i][j]['dart']
        if fi[u,v]!=i: u,v=v,u
        add[u,v] += 1
        add[v,u] -= 1
    pp = [[t*d+(r+add[u*2+s,v*2+t])%d for s,t in enumerate(q) for r in range(d)]
          for (u,v),q in zip(base,p)]
    rotation = {u*d+r:[v*d+(r+add[u,v])%d for v in emb.neighbors_cw_order(u)]
                for u in emb for r in range(d)}
    lifted = nx.PlanarEmbedding()
    lifted.set_data(rotation)
    lifted.check_structure()
    assert nx.is_connected(graph(base,pp))
    return pp,lifted

def newlabels(ab):
    for perm in itertools.permutations(range(1,7)):
        f = (0,)+perm
        if tuple(sorted([f[1],f[3]]))!=ab: continue
        if {tuple(sorted((f[u],f[v]))) for u,v in K}==set(K):
            return f

def relabel(p,base,rot,f,k):
    idx = lambda u: f[u//k]*k+u%k
    dat = {idx(u):[idx(v) for v in rot.neighbors_cw_order(u)] for u in rot}
    emb = nx.PlanarEmbedding()
    emb.set_data(dat)
    out = {}
    for (u,v),q in zip(base,p):
        x,y = f[u],f[v]
        if x>y:
            x,y = y,x
            q = [q.index(i) for i in range(k)]
        out[x,y] = q
    bg = sorted(out)
    return bg,[out[e] for e in bg],emb

def region_run():
    c = db()
    assert c.execute("select count(*) from runs where id='cal24'").fetchone()[0]
    base = [e for e in K if e!=(1,3)]
    found = []
    for m in range(1,2048):
        p = mask_p(m,11)
        G = graph(base,p)
        ok,rot = nx.check_planarity(G)
        if ok:
            assert nx.is_connected(G)
            found.append((m,p,rot,nx.node_connectivity(G)))
    print('planar masks',[(m,conn) for m,_,_,conn in found],flush=True)
    for num,ab in enumerate(K[6:]):
        f = newlabels(ab)
        for m,p,rot,conn in found:
            def record(pp,emb,tag,**kw):
                k=len(pp[0])
                bg,q,lifted=relabel(pp,base,emb,f,k)
                assert nx.is_connected(graph(bg,q))
                result=census(lifted,ab,k)
                detail=dict(ab=ab,base=bg,mask13=m,**kw,**result)
                key=f'reg-{ab[0]}{ab[1]}-{m}-{tag}'
                store(c,key,'region',q,'IMBALANCE' if result['fail'] else 'BALANCED',detail)
                if not result['fail']:
                    match = [-1]*k
                    for aa,bb in result['vertices']:
                        for a,b in zip(aa,bb): match[a%k]=b%k
                    full=dict(zip(bg,q))
                    full[ab]=match
                    from verify_ab import verify
                    fullp=[full[e] for e in K]
                    r=run(K,fullp,solution=True)
                    assert r['level']==2
                    doc=dict(schema='negami-ab-1',k=k,perms=fullp,x_hex=r['bits'])
                    verify(doc)
                    (ROOT/'certificate.json').write_text(dump(doc),encoding='utf8')
                    raise SystemExit('verified regional hit')
            record(p,rot,'base',connectivity=conn)
            _,walks=faces(rot)
            # Two distinct types of cuts, same spherical lift verified by Euler.
            for d in (2,3,4,6,7,8,9,10,12):
                F=(num+d)%len(walks)
                H=(F+1 if num%2==0 else F+len(walks)//2)%len(walks)
                pp,emb=branched(p,base,rot,d,F,H)
                record(pp,emb,str(d),branch_faces=[F,H],relative_degree=d)
    print('regional census complete',flush=True)

if __name__=='__main__':
    region_run()
