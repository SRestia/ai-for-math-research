"""Bounded, round-robin production. Run after controls.py and regions.py."""
from candidates import *
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from datetime import datetime
import subprocess
import queue

CAPS={1:96,2:96,3:100,4:64,5:24,6:64,7:24}

def work(p):
    r=run(K,p)
    if r['level']==2:
        r=run(K,p,solution=True)
    return r

class SolverPool:
    """Four independent single-thread workers over ordinary standard streams."""
    def __init__(self):
        self.executor=ThreadPoolExecutor(4)
        self.workers=[]
        self.free=queue.Queue()
        for _ in range(4):
            child=subprocess.Popen([sys.executable,'-B',__file__,'--worker'],stdin=subprocess.PIPE,
                                   stdout=subprocess.PIPE,text=True,creationflags=subprocess.CREATE_NO_WINDOW)
            self.workers.append(child)
            self.free.put(child)
    def submit(self,fn,p):
        def exchange():
            child=self.free.get()
            try:
                child.stdin.write(dump(p)+'\n')
                child.stdin.flush()
                return json.loads(child.stdout.readline())
            finally:
                self.free.put(child)
        return self.executor.submit(exchange)
    def shutdown(self,**options):
        self.executor.shutdown(**options)
        for child in self.workers:
            child.stdin.close()
            child.wait()
            child.stdout.close()

def known_quot(p,known):
    if regular4(p): return dict(theorem='d regular four',image=list(range(4)),quotient=p)
    for q,image in odd_quotients(p):
        key=canonical(q)
        if key in known:
            return dict(parent=known[key],image=image,quotient=q)
        if regular4(q):
            return dict(theorem='d regular four',image=image,quotient=q)
    return None

def record_hit(c,key,p,r):
    import subprocess
    from verify_ab import verify
    k=len(p[0])
    doc=dict(schema='negami-ab-1',k=k,perms=p,x_hex=r['bits'])
    counts=verify(doc)
    file=ROOT/'certificate.json'
    file.write_text(dump(doc),encoding='utf8')
    out=subprocess.check_output([sys.executable,'-B',str(ROOT/'verify_ab.py'),str(file)],text=True)
    for field in ('bit','perm'):
        bad=json.loads(dump(doc))
        if field=='perm': bad['perms'][0][0]=bad['perms'][0][1]
        else:
            i=next(i for i,e in enumerate(K) if not set(e)&set(K[0]))
            v=K[i][0]*k
            bad['x_hex'][0]=format(int(bad['x_hex'][0],16)^(1<<v),f'0{(7*k+3)//4}x')
        try: verify(bad)
        except ValueError as err: out+=f'{field} corruption rejected: {err}\n'
        else: raise AssertionError(field)
    G=graph(K,p)
    details=dict(source=key,sha256=hashlib.sha256(file.read_bytes()).hexdigest(),rows=counts,
                 connectivity=nx.node_connectivity(G),planar=nx.check_planarity(G)[0])
    (ROOT/'verification.txt').write_text(out+dump(details)+'\n',encoding='utf8')

def search():
    c=db()
    assert c.execute("select count(*) from runs where family='region' and status='IMBALANCE'").fetchone()[0]
    assert c.execute("select count(*) from runs where id='cal24'").fetchone()[0]
    assert not c.execute("select 1 from runs where family like 'Q%'").fetchone()
    masks=list(map(int,(ROOT/'hard_masks.txt').read_text().split()))
    mothers=[]
    rng=random.Random(1222)
    for t in range(12): mothers.extend(rng.sample(masks[t*49:t*49+49],2))
    known={}
    seen={}
    for key,data in c.execute("select id,perms from runs where id like 'mask%' or id like 'torus-%' or family='calibration'"):
        p=json.loads(data)
        seen[dump(normalized(p))]=key
        known[canonical(p)]=key
    counts=Counter({3:2}) # the index-8 and index-24 calibration inputs
    proposals=Counter()
    parents={}
    mutations={}
    seeds=None
    periods=interleaved_periods()
    q6index=0
    pending={}
    limits={}
    done=set()
    rr=itertools.cycle(CAPS)
    start=json.loads(c.execute("select value from metrics where key='control_start'").fetchone()[0])
    deadline=start+7*3600
    proc=psutil.Process()
    pool=SolverPool()
    peak_total=0
    try:
        while len(done)<7 or pending:
            now=time.time()
            assert now < deadline, 'production deadline'
            total=proc.memory_info().rss+sum(ch.memory_info().rss for ch in proc.children(recursive=True) if ch.is_running())
            peak_total=max(peak_total,total)
            limit=total>=18*(1<<30) or any(time.monotonic()>t for t in limits.values())
            if limit:
                for ch in proc.children(recursive=True): ch.kill()
                for f,(key,fam,p,meta) in pending.items():
                    store(c,key,'Q'+str(fam),p,'UNKNOWN',dict(**meta,reason='resource watchdog'))
                pool.shutdown(wait=True,cancel_futures=True)
                pool=SolverPool()
                pending.clear()
                limits.clear()
            for f in list(pending):
                if not f.done(): continue
                key,fam,p,meta=pending.pop(f)
                limits.pop(f)
                try: r=f.result()
                except Exception as err:
                    store(c,key,'Q'+str(fam),p,'UNKNOWN',dict(**meta,error=repr(err)))
                    continue
                save_run(c,key,'Q'+str(fam),p,r,**meta)
                if r['level']==2:
                    record_hit(c,key,p,r)
                    return
                known[canonical(p)]=key
            batch=0
            for _ in range(7):
                if len(pending)>=4: break
                fam=next(rr)
                if fam in done: continue
                j=counts[fam]
                trial=proposals[fam]
                if j>=CAPS[fam] or trial>=20*CAPS[fam] or (fam==3 and trial>=len(periods)) or (fam==6 and q6index>=64):
                    done.add(fam)
                    continue
                if fam==6 and seeds is None:
                    fresh=c.execute("select id,perms from runs where family='Q1' and k in (4,8) and status='B_UNSAT' order by rowid limit 4").fetchall()
                    if len(fresh)<4: continue
                    periodic=c.execute("select id,perms from runs where id like 'torus-%' and k=4 order by rowid limit 4").fetchall()
                    seeds=[(key,json.loads(data)) for pair in zip(fresh,periodic) for key,data in pair]
                k=(None,(4,8,12,16)[j%4],14,
                   periods[min(proposals[3],len(periods)-1)][0]*periods[min(proposals[3],len(periods)-1)][1],
                   (8,12,14,16,20,24)[j%6],(8,14,24)[j%3],len(seeds[q6index//8][1][0]) if fam==6 else 0,(8,12,16,24)[j%4])[fam]
                if k>=20 and sum(len(item[2][0])>=20 for item in pending.values())>=2: continue
                rng=random.Random(f'1222/{fam}/{k}/{trial}')
                started=time.monotonic()
                if fam==1: p,m=family1(j,rng,mothers)
                if fam==2: p,m=family2(j,rng,masks)
                if fam==3:
                    h=periods[trial]
                    p,m=torus(h),dict(hnf=h)
                if fam==4: p,m=join(k,rng,j,parents)
                if fam==5: p,m=emu(k,rng)
                if fam==6:
                    p,m=mutate(q6index,rng,seeds,mutations)
                    q6index+=1
                if fam==7: p,m=probe(k,rng)
                proposals[fam]+=1
                key=f'q{fam}-{trial:04d}'
                meta=dict(proposal=trial,slot=j,construction=m)
                G=graph(K,p)
                pn=normalized(p)
                data=dump(pn)
                why=None
                if not nx.is_connected(G): why='DISCONNECTED'
                elif data in seen:
                    why='DUPLICATE'
                    meta['duplicate']=seen[data]
                else:
                    quotient=known_quot(pn,known)
                    if quotient:
                        why='QUOTIENT'
                        meta['proof']=quotient
                    seen[data]=key
                meta['generation_s']=time.monotonic()-started
                if meta['generation_s']>=60: why='UNKNOWN'
                if why:
                    store(c,key,'Q'+str(fam),p,why,meta)
                    continue
                counts[fam]+=1
                assert sum(counts.values())<=468 and k<=24
                f=pool.submit(work,p)
                pending[f]=(key,fam,p,meta)
                limits[f]=time.monotonic()+180
                batch+=1
            if pending and not batch: wait(pending,timeout=.05,return_when=FIRST_COMPLETED)
    finally:
        pool.shutdown(wait=True,cancel_futures=True)
    c.execute("create table if not exists metrics(key text primary key,value text)")
    c.executemany("insert into metrics values(?,?)",[(k,dump(v)) for k,v in [('counts',counts),('proposals',proposals),('peak_sampled_rss',peak_total),('ended',datetime.now().isoformat()),('mothers',mothers)]])
    c.commit()
    print('completed',counts,proposals,peak_total,flush=True)

if __name__=='__main__':
    if '--worker' in sys.argv:
        for line in sys.stdin:
            print(dump(work(json.loads(line))),flush=True)
    else:
        search()
