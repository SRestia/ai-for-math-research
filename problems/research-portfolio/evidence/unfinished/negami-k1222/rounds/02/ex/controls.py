"""Regression gates, archived inputs, and exact odd-transfer replays."""
from solver import *
import hashlib
import json
import random
import sqlite3
import zlib

def db():
    c = sqlite3.connect(ROOT/"results.sqlite",timeout=30)
    c.execute("pragma journal_mode=MEMORY")
    c.execute("create table if not exists runs(id text primary key, family text, k int, status text, perms text, sha256 text, details text, cert blob)")
    return c

def dump(v):
    return json.dumps(v,separators=(',',':'))

def store(c,key,family,p,status,details,cert=None):
    data = dump(p)
    blob = None if not cert else zlib.compress(np.asarray(cert,'<u2').tobytes())
    c.execute("insert into runs values(?,?,?,?,?,?,?,?)",(key,family,len(p[0]),status,data,hashlib.sha256(data.encode()).hexdigest(),dump(details),blob))
    c.commit()

def save_run(c,key,family,p,result,**meta):
    result = dict(result)
    cert = result.pop("cert")
    level = result["level"]
    result.update(meta)
    store(c,key,family,p,("A_UNSAT","B_UNSAT","AB_SAT","FULL_3","FULL_SAT")[level],result,cert)

def refine(p,d,rng,cyclic=False,force=True):
    k = len(p[0])
    G = graph(K,p)
    tree = {tuple(sorted(e)) for e in nx.bfs_edges(G,0)}
    out = []
    first = True
    for i,(u,v) in enumerate(K):
        q = []
        for s,t in enumerate(p[i]):
            edge = (u*k+s,v*k+t)
            if edge in tree:
                perm = list(range(d))
            elif first and force:
                perm = [(x+1)%d for x in range(d)]
                first = False
            elif cyclic:
                add = rng.randrange(d)
                perm = [(x+add)%d for x in range(d)]
            else:
                perm = rng.sample(range(d),d)
            q.extend(t*d+x for x in perm)
        out.append(q)
    return out

def run_controls():
    c = db()
    c.execute("create table if not exists metrics(key text primary key,value text)")
    c.execute("insert into metrics values(?,?)",("control_start",dump(time.time())))
    c.commit()
    o = [e for e in K[6:] if e!=(1,3)]+[(0,1),(0,3)]
    p = [[1,0]]*11+[[0,1],[1,0]]
    for full in [False,True]:
        r = run(o,p,full,solution=True)
        assert r['B_rows']==2 and r['level']==2 and bool(r['cert'])==full
        store(c,'oct'+str(full),'control',p,'FULL_UNSAT' if full else 'AB_SAT',
              dict(base=o,**{t:v for t,v in r.items() if t!='cert'}),r['cert'])
    base,p,_,_ = crossing.icosahedron()
    p = list(map(list,p))
    r = run(base,p,True,solution=True)
    assert r['level']==4 and len(p)*2==30 and nx.check_planarity(graph(base,p))[0]
    save_run(c,'icos','control',p,r,base=base)
    masks = []
    for mask in range(1,4096):
        p = mask_p(mask)
        r = run(K,p)
        assert r['level']==crossing.level(K,p,2), mask
        if r['level']==1:
            masks.append(mask)
        save_run(c,'mask'+str(mask),'control',p,r)
    assert len(masks)==588
    (ROOT/'hard_masks.txt').write_text(''.join(str(m)+'\n' for m in masks),encoding='utf8')
    for mask in [masks[0],masks[len(masks)//2],masks[-1]]:
        p = mask_p(mask)
        pp = refine(p,7,random.Random(1222+mask))
        cert = run(K,p)['cert']
        expanded = [(i*7+s,j*7+t) for i,j in cert for s in range(7) for t in range(7)]
        verify_dep(K,pp,expanded,1)
        r = run(K,pp)
        assert r['level']==1
        save_run(c,'transfer'+str(mask),'control',pp,r,expanded_rows=len(expanded),parent=mask)
    for k in (2,4,6,14):
        for a in range(1,k+1):
            if k%a: continue
            for h in range(a):
                p = crossing.torus_perms(a,k//a,h)
                r = run(K,p)
                assert r['level']==1
                save_run(c,f'torus-{a}-{k//a}-{h}','control',p,r,hnf=[a,k//a,h])
    for k in (8,14,24):
        p = crossing.torus_perms(k,1,0)
        r = run(K,p)
        assert r['level']==1
        save_run(c,'cal'+str(k),'calibration',p,r)
    print('All gates passed',flush=True)

if __name__=='__main__':
    run_controls()
