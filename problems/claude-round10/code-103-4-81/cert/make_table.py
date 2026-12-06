"""Build the markdown record table for cert_report.md from cert/runlogs/runs_clean.jsonl, plus CP-SAT seconds
(4 threads, cuts A+B) read (read-only) from logs/p2_sweep18.jsonl and logs/p2_m13_cpsat.jsonl / p2_m8_cpsat.jsonl."""
import hashlib, json, os, re, statistics
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
runs = [json.loads(l) for l in open(os.path.join(HERE, "runlogs", "runs_clean.jsonl"))]
cl = {m: json.load(open(os.path.join(ROOT, f"classes_m{m}.json")))["classes"] for m in (8, 13, 18)}
cps = {}
for m, f in ((18, "p2_sweep18.jsonl"), (13, "p2_m13_cpsat.jsonl"), (8, "p2_m8_cpsat.jsonl")):
    for l in open(os.path.join(ROOT, "logs", f)):
        r = json.loads(l)
        if r.get("status") in ("INFEASIBLE", "TIMEOUT"):
            k = (m, r["cls"])
            tag = ("" if r["status"] == "INFEASIBLE" else ">") + f"{r['seconds']:.0f}"
            if r.get("opts", {}).get("lbcut"):
                cps[k] = tag + " (割)"
            else:
                cps.setdefault(k, tag + " (基础)")
FAM = {"min": "base", "LF": "base+L+F", "LFA": "base+L+F+A", "LFAB": "base+L+F+A+B", "CONTROL23": "阳性对照：base，平面≤23"}
print("| 运行 | m | 类 | 满线数 | 模型 | OPB sha256（前 12 位） | RoundingSat 结果 | 求解秒 | 证明大小 | VeriPB 秒 | VeriPB 结论 | CP-SAT 4 线程秒（全扫日志） |")
print("|---|---|---|---|---|---|---|---|---|---|---|---|")
for r in runs:
    mm = re.fullmatch(r"m(\d+)_c(\d+)_(\w+?)(rerun|2)?", r["name"])
    if not mm:
        continue
    m, c, fam = int(mm.group(1)), int(mm.group(2)), mm.group(3)
    capl = cl[m][c]["line_hist"].get(str((m + 7) // 5), 0)
    res = r["result"].replace("s ", "")
    if r["rs_rc"] == 124:
        res = f"超时（限 {r['timeout']} 秒）"
    if r["rs_rc"] == 143:
        res = "手动停（让出线程）"
    sec = "—" if r["rs_sec"] is None else f"{r['rs_sec']:.0f}"
    vp = r.get("veripb_verdict") or ("—" if fam != "CONTROL23" else "VERIFIED SATISFIABLE（手动跑）")
    vps = f"{r['vp_sec']:.1f}" if r["vp_sec"] else "—"
    name = r["name"] + {"rerun": "（重跑）", "2": "（第二次，限时见右）", None: ""}[mm.group(4)]
    kept = os.path.join(HERE, "opb", f"m{m}_c{c}_{fam}.opb")
    same = hashlib.sha256(open(kept, "rb").read()).hexdigest() == r["opb_sha256"]
    assert same, "OPB used in the run differs from the kept file: " + r["name"]
    print(f"| {name} | {m} | {c} | {capl} | {FAM.get(fam, fam)} | {r['opb_sha256'][:12]} | {res} | {sec} | "
          f"{r['proof_bytes'] / 1e6:.0f} MB | {vps} | {vp} | {cps.get((m, c), '未跑完/没有')} |")
ok = [r for r in runs if (r.get("veripb_verdict") or "").endswith("VERIFIED UNSATISFIABLE") and r["name"].startswith("m")]
print()
for m in (8, 13, 18):
    xs = [r for r in ok if r["name"].startswith(f"m{m}_") and r["name"].endswith("_LF")]
    if xs:
        t = [r["rs_sec"] for r in xs]; v = [r["vp_sec"] for r in xs]; p = [r["proof_bytes"] / 1e6 for r in xs]
        print(f"m={m} L+F 已验证 {len(xs)} 类：求解秒 中位 {statistics.median(t):.0f}（{min(t):.0f}–{max(t):.0f}），"
              f"检查秒 中位 {statistics.median(v):.1f}（最大 {max(v):.1f}），证明 中位 {statistics.median(p):.0f} MB（最大 {max(p):.0f}）")
