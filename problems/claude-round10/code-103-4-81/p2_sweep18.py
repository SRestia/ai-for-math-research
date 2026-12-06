"""Resumable sweep driver: one worker process (p2_run.py) per class; the workers append their records to the log.

usage (from this directory):
  ./venv/Scripts/python p2_sweep18.py [--m 18] [--procs 14] [--workers 1] [--solver highs|cpsat|scip]
        [--scheme chain|whole] [--opts '<json>'] [--tl 7200] [--start 0] [--end 100000] [--only 3,17,...]
        [--pass 1|2] [--log logs/p2_sweep<m>.jsonl] [--order desc|asc]
        [--bal-solver S] [--bal-workers N] [--bal-opts JSON] [--stopfile STOP]

  queue    : classes [start,end) of classes_m<m>.json, most cap-lines (5-point lines for m=18) first (--order asc: fewest first).
  --scheme : whole = one problem per class;  chain = the class is cut into the sub-cases of p2_model.chain_tasks
             (for the j-th line of H with cap-1 points: pencils 0..j-1 balanced (all five affine planes have 21 points),
             pencil j has one of the 7 non-balanced point-count vectors up to AGL(1,5); last sub-case: all balanced).
  --tl     : time limit per sub-case (seconds).
  --bal-*  : chain scheme: solver / threads / extra model options for the "balanced" sub-case (default: same as the rest).
  resume   : classes that already have a conclusion in this pass are skipped; inside a class the worker skips sub-cases
             that are concluded or that timed out with the same solver at a time limit >= --tl.
             So "second round" = the same command with a larger --tl (or another --bal-solver).
  --pass 2 : re-check, with the solver given here, every class that pass 1 concluded INFEASIBLE; classes whose pass-1
             conclusion came from the same solver family are skipped with a warning, unless --allow-same-solver is given
             (use that only for a re-check with a different MODEL, e.g. --opts '{}' = no cuts, and say so in the report).
  stop     : create the file STOP (or the name given by --stopfile) in this directory: no new class is started, running
             classes finish, the driver exits.  STOP_NOW: workers are killed at once (finished sub-cases stay in the log).
  several drivers may share one log (e.g. a probe driver with --only): a class is claimed through a file
             logs/p2_tmp/claim_m<m>_c<cls>_p<pass> while a worker runs; claimed or already concluded classes are skipped.
             If a driver is killed hard (not via STOP / STOP_NOW), delete its claim files before restarting.
  procs    : if the file PROCS_m<m> (or --procsfile) exists and holds an integer, it overrides --procs while the driver
             runs (checked every second; lowering it does not kill running workers, it only delays new starts).
  FOUND    : a FEASIBLE record makes the worker write FOUND_class<cls>.json + FOUND_class<cls>.verify.txt
             (verify_code.py); the driver then stops starting new classes.
Total threads = procs * max(workers, bal-workers).
"""
import argparse, glob, json, os, subprocess, sys, time

ap = argparse.ArgumentParser()
ap.add_argument("--m", type=int, default=18)
ap.add_argument("--procs", type=int, default=14)
ap.add_argument("--workers", type=int, default=1)
ap.add_argument("--solver", default="highs")
ap.add_argument("--scheme", default="chain")
ap.add_argument("--opts", default="{}")
ap.add_argument("--tl", type=float, default=7200)
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--end", type=int, default=100000)
ap.add_argument("--only", default=None)
ap.add_argument("--pass", dest="pas", type=int, default=1)
ap.add_argument("--log", default=None)
ap.add_argument("--order", default="desc")
ap.add_argument("--bal-solver", default=None)
ap.add_argument("--bal-workers", type=int, default=None)
ap.add_argument("--bal-opts", default="{}")
ap.add_argument("--stopfile", default="STOP")
ap.add_argument("--procsfile", default=None)
ap.add_argument("--allow-same-solver", action="store_true")
a = ap.parse_args()

os.chdir(os.path.dirname(os.path.abspath(__file__)))
import p2_log

PY = sys.executable
LOG = a.log or f"logs/p2_sweep{a.m}.jsonl"
PROCSFILE = a.procsfile or f"PROCS_m{a.m}"
TMP = "logs/p2_tmp"
os.makedirs(TMP, exist_ok=True)
opts = json.loads(a.opts)
BASEKEY = json.dumps(opts, sort_keys=True)
classes = json.load(open(f"classes_m{a.m}.json"))["classes"]
cap = (a.m + 7) // 5
capl = [c["line_hist"].get(str(cap), 0) for c in classes]


def build_tasks():
    recs = p2_log.read(LOG, a.m)
    con1 = p2_log.conclusions(recs, 1)
    conp = p2_log.conclusions(recs, a.pas)
    idx = [i for i in range(len(classes)) if a.start <= i < a.end]
    if a.only:
        only = {int(v) for v in a.only.split(",")}
        idx = [i for i in idx if i in only]
    idx.sort(key=lambda i: (-capl[i] if a.order == "desc" else capl[i], i))
    tasks = []
    for i in idx:
        if a.pas == 2:
            c1 = con1.get(i)
            if not c1 or c1["status"] != "INFEASIBLE":
                continue
            if (a.solver in c1["fams"] or (a.bal_solver or a.solver) in c1["fams"]) and not a.allow_same_solver:
                print(f"pass 2: class {i} skipped, pass-1 conclusion used the same solver family", flush=True)
                continue
        if conp.get(i) and conp[i]["status"]:
            continue
        tasks.append(i)
    return tasks


tasks = build_tasks()
print(f"{time.strftime('%F %T')} driver pid={os.getpid()} m={a.m} pass={a.pas} scheme={a.scheme} solver={a.solver} "
      f"workers={a.workers} bal={a.bal_solver}/{a.bal_workers}/{a.bal_opts} opts={BASEKEY} tl={a.tl} procs={a.procs} "
      f"classes queued={len(tasks)} log={LOG}", flush=True)
running = []  # (Popen, class, outfile name, t0)
ndone = 0
flags = getattr(subprocess, "CREATE_NO_WINDOW", 0)
halt = False
while tasks or running:
    if os.path.exists("STOP_NOW"):
        for p, ci, *_ in running:
            p.kill()
            try:
                os.remove(f"{TMP}/claim_m{a.m}_c{ci}_p{a.pas}")
            except OSError:
                pass
        print("STOP_NOW: killed running workers, exiting", flush=True)
        break
    stop = halt or os.path.exists(a.stopfile)
    if stop and not running:
        print("STOP: exiting", flush=True)
        break
    nproc = a.procs
    try:
        nproc = int(open(PROCSFILE).read().strip())
    except Exception:
        pass
    while tasks and len(running) < nproc and not stop:
        ci = tasks.pop(0)
        # another driver may have decided or may be working on this class (several drivers can share one log)
        c_now = p2_log.conclusions(p2_log.read(LOG, a.m), a.pas).get(ci)
        if c_now and c_now["status"]:
            continue
        claim = f"{TMP}/claim_m{a.m}_c{ci}_p{a.pas}"
        try:
            if os.path.exists(claim) and time.time() - os.path.getmtime(claim) > a.tl * 3 + 3600:
                os.remove(claim)  # stale claim of a dead driver
            os.close(os.open(claim, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
        except FileExistsError:
            print(f"{time.strftime('%T')} cls={ci} is claimed by another driver ({claim}), skipped", flush=True)
            continue
        name = f"{TMP}/m{a.m}_c{ci}_p{a.pas}_{a.solver}.out"
        of = open(name, "w")
        cmd = [PY, "p2_run.py", str(a.m), str(ci), a.solver, str(a.tl), BASEKEY, str(a.workers),
               "--scheme", a.scheme, "--log", LOG, "--pass", str(a.pas), "--bal-opts", a.bal_opts]
        if a.bal_solver:
            cmd += ["--bal-solver", a.bal_solver]
        if a.bal_workers:
            cmd += ["--bal-workers", str(a.bal_workers)]
        p = subprocess.Popen(cmd, stdout=of, stderr=subprocess.STDOUT, stdin=subprocess.DEVNULL, creationflags=flags)
        of.close()
        running.append((p, ci, name, time.time()))
    time.sleep(1)
    still = []
    for p, ci, name, t0 in running:
        rc = p.poll()
        if rc is None:
            still.append((p, ci, name, t0))
            continue
        st = {}; secs = 0.0; nrec = 0
        try:
            os.remove(f"{TMP}/claim_m{a.m}_c{ci}_p{a.pas}")
        except OSError:
            pass
        try:
            for l in open(name, encoding="utf-8", errors="replace"):
                if l.startswith("{"):
                    r = json.loads(l); nrec += 1
                    st[r["status"]] = st.get(r["status"], 0) + 1
                    secs += r.get("seconds", 0) * r.get("workers", 1)
        except Exception as e:
            st["PARSE_ERROR"] = str(e)
        ndone += 1
        con = p2_log.conclusions(p2_log.read(LOG, a.m), a.pas).get(ci)
        verdict = (con or {}).get("status") or "OPEN"
        if rc != 0:
            verdict += f" (worker exit code {rc}, see {name})"
            p2_log.append(LOG, dict(m=a.m, cls=ci, **{"pass": a.pas}, scheme=a.scheme, sub="worker", status="ERROR",
                                    returncode=rc, base_opts=BASEKEY, solver=a.solver, seconds=round(time.time() - t0, 1),
                                    ts=time.strftime("%Y-%m-%d %H:%M:%S")))
        print(f"{time.strftime('%T')} cls={ci} cap_lines={capl[ci]} -> {verdict}  records {st}  core-s {secs:.0f}  "
              f"wall {time.time()-t0:.0f}s  (classes done {ndone}, queued {len(tasks)}, running {len(still)})", flush=True)
        if "FEASIBLE" in st or glob.glob("FOUND_class*.json"):
            print("!!!! FEASIBLE solution found - see FOUND_class*.json; no new classes will be started", flush=True)
            halt = True
        if rc == 0:
            try:
                os.remove(name)
            except OSError:
                pass
    running = still
print(f"{time.strftime('%F %T')} driver finished", flush=True)
