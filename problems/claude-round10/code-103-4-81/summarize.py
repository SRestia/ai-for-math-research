"""Summary of the per-class runs from the jsonl logs. usage: python summarize.py"""
import json, collections, statistics
rs = [json.loads(l) for l in open("logs/s3_milp.jsonl")]
for m in (8, 13, 18):
    d = json.load(open(f"classes_m{m}.json"))["classes"]
    cap = str((m + 7) // 5)
    runs = [r for r in rs if r["m"] == m]
    ok = {}
    for r in runs:
        if r["status"] == 2:
            ok[r["cls"]] = min(ok.get(r["cls"], 1e9), r["seconds"])
    tmo = sorted({r["cls"] for r in runs if r["status"] != 2 and r["cls"] not in ok})
    feas = [r["cls"] for r in runs if r["status"] == 0]
    print(f"m={m}: classes={len(d)}  HiGHS INFEASIBLE={len(ok)}  FEASIBLE={feas}  timeout-only={tmo}  "
          f"never-run={len(d) - len({r['cls'] for r in runs})}  total HiGHS seconds logged={round(sum(r['seconds'] for r in runs))}")
    by = collections.defaultdict(list)
    for c, s in ok.items():
        by[d[c]["line_hist"].get(cap, 0)].append(s)
    allc = collections.Counter(c["line_hist"].get(cap, 0) for c in d)
    for k in sorted(allc):
        v = by.get(k, [])
        print(f"   cap-lines={k}: classes={allc[k]} solved={len(v)}" +
              (f" min={min(v):.0f}s median={statistics.median(v):.0f}s max={max(v):.0f}s" if v else ""))
