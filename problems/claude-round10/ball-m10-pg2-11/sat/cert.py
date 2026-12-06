# -*- coding: utf-8 -*-
"""Certificate loop, run INSIDE WSL (python3, no ortools needed).
For every branch that runs.jsonl reports INFEASIBLE and that has no record yet in
cert.jsonl: build the CNF (model.build_cnf, sequential-counter encoding), sha256 it,
run cadical with a DRAT proof on the native file system, check with drat-trim,
append the outcome to cert.jsonl, delete proof and CNF.
usage: python3 cert.py DEADLINE_EPOCH [CADICAL_TIMEOUT] [control]"""
import sys, os, json, time, hashlib, subprocess
import model

HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.expanduser("~/m10cert")
DRAT = os.path.expanduser("~/tools/drat-trim/drat-trim")
os.makedirs(WORK, exist_ok=True)
deadline = float(sys.argv[1])
ctime = int(sys.argv[2]) if len(sys.argv) > 2 else 300
PART = sys.argv[4] if len(sys.argv) > 4 else None          # "i/k": take every k-th candidate
CERT = os.path.join(HERE, "cert.jsonl" if PART is None else "cert_p%s.jsonl" % PART.split("/")[0])
import glob, zlib


def run_one(b, tag, n=32, drop_line=None):
    bid = model.branch_id(b)
    cnf = model.build_cnf(b, n=n, drop_line=drop_line)
    text = cnf.dimacs(["PG(2,11) double blocking set, n=%d, branch %s" % (n, bid)])
    sha = hashlib.sha256(text.encode()).hexdigest()
    fc, fp = os.path.join(WORK, tag + ".cnf"), os.path.join(WORK, tag + ".drat")
    open(fc, "w").write(text)
    rec = dict(id=bid, tag=tag, n=n, cnf_sha256=sha, cnf_vars=cnf.n, cnf_clauses=len(cnf.clauses),
               cadical="1.7.3", ts=time.strftime("%H:%M:%S"))
    t0 = time.time()
    try:
        p = subprocess.run(["cadical", "-q", "--no-binary", "-t", str(ctime), fc, fp],
                           capture_output=True, text=True, timeout=ctime + 60)
        rc, out = p.returncode, p.stdout
    except subprocess.TimeoutExpired:
        rc, out = -1, ""
    rec["cadical_time"] = round(time.time() - t0, 2)
    rec["cadical_exit"] = rc
    rec["cadical_status"] = {10: "SATISFIABLE", 20: "UNSATISFIABLE"}.get(rc, "UNKNOWN")
    if rc == 10:
        lits = [int(x) for l in out.splitlines() if l.startswith("v ") for x in l[2:].split()]
        pts = model.decode_cnf_model(lits)
        ok, sizes = model.check_blocking_set(pts, n_expected=n)
        rec["points"] = pts
        rec["independent_check"] = ok
        rec["two_longest"] = sorted(sizes.values())[-2:]
    if rc == 20:
        rec["proof_bytes"] = os.path.getsize(fp)
        t1 = time.time()
        try:
            q = subprocess.run([DRAT, fc, fp, "-t", "3000"], capture_output=True, text=True, timeout=3100)
            tail = [l for l in q.stdout.splitlines() if l.strip()][-6:]
            rec["drat_trim_verified"] = any(l.strip() == "s VERIFIED" for l in q.stdout.splitlines())
            rec["drat_trim_tail"] = tail
        except subprocess.TimeoutExpired:
            rec["drat_trim_verified"] = False
            rec["drat_trim_tail"] = ["TIMEOUT"]
        rec["drat_trim_time"] = round(time.time() - t1, 2)
    for f in (fc, fp):
        if os.path.exists(f):
            os.remove(f)
    with open(CERT, "a") as fo:
        fo.write(json.dumps(rec) + "\n")
    print(rec["ts"], tag, rec["cadical_status"], rec["cadical_time"], rec.get("drat_trim_verified"),
          rec.get("independent_check"), flush=True)
    return rec


if len(sys.argv) > 3 and sys.argv[3] == "control":
    byid = {model.branch_id(b): b for b in model.branches("weak")}
    # positive control on the CNF path: n=33 on a branch of the 210 list must be SAT and pass the checker
    run_one(byid["t10_s9_c1_U012345678_V01234567"], "CTRL_POS_n33_t10s9", n=33)
    run_one(dict(t=12, s=12, c=1, U=list(range(11)), V=list(range(11))), "CTRL_POS_n33_triangle", n=33)
    # negative control on the CNF path: drop one line from a refuted branch
    b = byid["t10_s10_c1_U012345678_V012345678"]
    run_one(b, "CTRL_NEG_base_t10s10")
    for dl in [("uv", 9, 9), ("uv", 9, 10), ("uv", 0, 0), ("pencil", 1)]:
        run_one(b, "CTRL_NEG_drop_%s" % "_".join(map(str, dl)), drop_line=dl)
    sys.exit()

allb = {model.branch_id(b): b for b in model.branches("weak")}
while time.time() < deadline - ctime - 30:
    done = set()
    for f in glob.glob(os.path.join(HERE, "cert*.jsonl")):
        done |= {json.loads(l)["tag"] for l in open(f) if l.strip()}
    cand = {}
    for l in open(os.path.join(HERE, "runs.jsonl")):
        try:
            r = json.loads(l)
        except Exception:
            continue
        if PART is not None:
            pi, pk = map(int, PART.split("/"))
            if zlib.crc32(r["id"].encode()) % pk != pi:
                continue
        if r["status"] == "INFEASIBLE" and r["id"] not in done and r["id"] in allb:
            cand[r["id"]] = min(cand.get(r["id"], 1e9), r["time"])
    if not cand:
        if PART is not None:
            break
        time.sleep(20)
        continue
    # 210-list branches first, then cheapest first
    gpt = lambda i: not (lambda b: b["s"] >= 6 and b["t"] <= 10 and (b["t"], b["s"]) != (10, 10)
                         and (b["c"] == 1 or (b["t"], b["s"]) == (6, 6)))(allb[i])
    for bid in sorted(cand, key=lambda i: cand[i])[:10]:      # cheapest (by CP-SAT time) first
        if time.time() > deadline - ctime - 30:
            break
        run_one(allb[bid], bid)
