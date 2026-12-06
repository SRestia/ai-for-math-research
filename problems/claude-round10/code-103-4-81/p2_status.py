"""Status of a sweep log.  usage: python p2_status.py [--m 18] [--log logs/p2_sweep<m>.jsonl] [--threads 12] [-v]
Per pass: classes concluded INFEASIBLE / FEASIBLE / touched but open (timeouts or unfinished sub-cases) / not started,
core-hours logged, breakdown by number of cap-lines (5-point lines for m=18), rough estimate of the remaining time.
A class is INFEASIBLE if a "whole" record says so, or if all nsub sub-cases of one (scheme, base_opts) do (p2_log.py).
Estimate: every unfinished class is costed at the median core-time of the finished classes with the same number of
cap-lines; if that group has no finished class yet: the median of the nearest finished group times 2.2 per missing
cap-line (the slope measured for m=13 in phase 1).  Core-time = seconds x solver threads; divided by --threads
(threads in use = driver processes x workers).  Only a rough guide; classes with few cap-lines
may take far longer than the extrapolation.
"""
import argparse, collections, glob, json, os, statistics, time

ap = argparse.ArgumentParser()
ap.add_argument("--m", type=int, default=18)
ap.add_argument("--log", default=None)
ap.add_argument("--threads", type=int, default=12)
ap.add_argument("-v", action="store_true")
a = ap.parse_args()
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import p2_log

LOG = a.log or f"logs/p2_sweep{a.m}.jsonl"
classes = json.load(open(f"classes_m{a.m}.json"))["classes"]
cap = str((a.m + 7) // 5)
capl = [c["line_hist"].get(cap, 0) for c in classes]
recs = p2_log.read(LOG, a.m)
print(f"log {LOG}: {len(recs)} records;  {len(classes)} classes;  now {time.strftime('%F %T')}")
if recs:
    print(f"   first record {min(r.get('ts', '9') for r in recs)}   last record {max(r.get('ts', '') for r in recs)}")
for pas in sorted({r.get("pass", 1) for r in recs} | {1}):
    rs = [r for r in recs if r.get("pass", 1) == pas]
    con = p2_log.conclusions(rs, pas)
    st = {c: d["status"] for c, d in con.items() if d["status"]}
    secs = collections.defaultdict(float); touched = set()
    for r in rs:
        touched.add(r["cls"])
        secs[r["cls"]] += r.get("seconds", 0) * r.get("workers", 1)
    inf = sorted(c for c in st if st[c] == "INFEASIBLE"); fea = sorted(c for c in st if st[c] == "FEASIBLE")
    opn = sorted(touched - set(st))
    tmo = collections.Counter(r["cls"] for r in rs if r.get("status") in ("TIMEOUT", "KILLED", "ERROR", "BAD_SOLUTION"))
    print(f"pass {pas}: INFEASIBLE {len(inf)}   FEASIBLE {len(fea)} {fea}   open (running / timed out) {len(opn)}   "
          f"not started {len(classes) - len(touched)}   core-hours logged {sum(secs.values())/3600:.1f}")
    print("   INFEASIBLE records by solver:", dict(collections.Counter(r.get("solver") for r in rs if r["status"] == "INFEASIBLE")))
    deps = sorted({d for r in rs for d in r.get("depends_on", [])})
    if deps:
        print("   conclusions DEPEND ON:", deps)
    if opn:
        print("   open classes (class: non-conclusive records):", {c: tmo.get(c, 0) for c in opn})
    med = {}
    for k in sorted(set(capl), reverse=True):
        allk = [c for c in range(len(classes)) if capl[c] == k]
        done = [secs[c] for c in allk if st.get(c) == "INFEASIBLE"]
        if done:
            med[k] = statistics.median(done)
        print(f"   cap-lines={k}: classes {len(allk)}  infeasible {len(done)}  open {len([c for c in allk if c in opn])}"
              + (f"  core-seconds min/median/max {min(done):.0f}/{statistics.median(done):.0f}/{max(done):.0f}" if done else ""))
    if med:
        rem = 0.0
        for c in range(len(classes)):
            if c in st:
                continue
            k = capl[c]
            if k in med:
                rem += med[k]
            else:
                kk = min(med, key=lambda j: abs(j - k))
                rem += med[kk] * (2.2 ** (kk - k))
        print(f"   rough remaining: {rem/3600:.1f} core-hours = {rem/3600/a.threads:.1f} h with {a.threads} threads "
              f"(extrapolated for cap-line groups without finished classes)")
    if a.v:
        for r in rs:
            if r.get("sub") in ("whole", "balanced") or r["status"] != "INFEASIBLE" or r.get("seconds", 0) > 30:
                print("   ", r.get("ts", "")[11:], "cls", r["cls"], "cap", r.get("cap_lines"), r.get("solver"), r.get("sub"),
                      r["status"], r.get("seconds"))
for f in ("STOP", "STOP_NOW"):
    if os.path.exists(f):
        print(f"{f} file present")
f = glob.glob("FOUND_class*.json")
if f:
    print("!!!! FOUND files:", f)
