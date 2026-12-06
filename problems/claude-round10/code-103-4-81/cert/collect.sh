#!/usr/bin/env bash
# run inside WSL: copy run records and solver/checker logs from ~/certtools/work into cert/, rebuild a clean runs table
# (timed-out runs have a 2-line /usr/bin/time file, which broke the rs_sec field in runs.jsonl; runs_clean.jsonl fixes that).
set -u
W=~/certtools/work
D="/mnt/g/Projects/Ai For Math - Claude/第九轮/research/code-103-4-81/cert"
mkdir -p "$D/runlogs"
cp $W/runs.jsonl "$D/runlogs/runs_raw.jsonl"
cp $W/run_one.sh "$D/runlogs/run_one.used.sh"
for f in $W/m18_*.rs.out $W/m18_*.vp.out $W/m18_*.rs.time $W/m18_*.vp.time $W/ptest_*.vp.out; do [ -f "$f" ] && cp "$f" "$D/runlogs/"; done
python3 - "$W" "$D/runlogs/runs_clean.jsonl" <<'PY'
import json, re, sys, os
W, out = sys.argv[1], sys.argv[2]
rows = []
for line in open(os.path.join(W, "runs.jsonl")):
    line = re.sub(r'"rs_sec":Command,"rs_maxrss_kb":exited with non-zero status (\d+),', r'"rs_sec":null,"rs_maxrss_kb":null,', line)
    line = line.replace('"rs_sec":,"rs_maxrss_kb":,', '"rs_sec":null,"rs_maxrss_kb":null,')
    r = json.loads(line)
    t = open(os.path.join(W, r["name"] + ".rs.time")).read().split("\n")
    t = [x for x in t if re.fullmatch(r"[\d.]+ \d+", x)]
    if t:
        t = t[-1].split(); r["rs_sec"], r["rs_maxrss_kb"] = float(t[0]), int(t[1])
    if r["rs_rc"] == 143:
        r["note"] = "stopped by hand (slot reassigned to m18_c117_LFAB)"
    vo = os.path.join(W, r["name"] + ".vp.out")
    r["veripb_verdict"] = next((l.strip() for l in open(vo) if l.startswith("s ")), None) if os.path.exists(vo) else None
    rows.append(r)
with open(out, "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
print(len(rows), "runs")
PY
