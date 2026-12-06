"""Shared log handling for p2_run.py / p2_sweep18.py / p2_status.py.
One JSON record per line.  Fields used for bookkeeping:
  m, cls, pass (1 = first solver, 2 = re-check by another solver), scheme ("whole" | "chain"), sub (label of the sub-case,
  "whole" for an unsplit class), nsub (number of sub-cases of the class in this scheme), base_opts (json of the
  class-level options), solver, workers, time_limit, status (INFEASIBLE | FEASIBLE | TIMEOUT | KILLED | ERROR), seconds.
A class is INFEASIBLE in a pass if a "whole" record says so, or if all nsub sub-cases of one (scheme, base_opts) do.
"""
import json, os, time


def append(path, rec):
    """append one line; a lock file serialises writers (several worker processes write the same log)"""
    line = json.dumps(rec) + "\n"
    lock = path + ".lock"
    fd = None
    for _ in range(600):
        try:
            fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            break
        except FileExistsError:
            try:
                if time.time() - os.path.getmtime(lock) > 30:  # stale lock of a killed writer
                    os.remove(lock)
            except OSError:
                pass
            time.sleep(0.05)
        except PermissionError:
            time.sleep(0.05)
    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write(line)
            f.flush()
            os.fsync(f.fileno())
    finally:
        if fd is not None:
            os.close(fd)
            try:
                os.remove(lock)
            except OSError:
                pass


def read(path, m=None):
    recs = []
    if os.path.exists(path):
        for l in open(path, encoding="utf-8", errors="replace"):
            l = l.strip()
            if not l:
                continue
            try:
                r = json.loads(l)
            except Exception:
                continue
            if m is None or r.get("m") == m:
                recs.append(r)
    return recs


def fam(s):
    return (s or "").split("-")[0]


def conclusions(recs, pas):
    """class -> dict(status = INFEASIBLE / FEASIBLE / None, fams = solver families that contributed,
                     subs = {(scheme, base_opts): set of INFEASIBLE sub labels})"""
    out = {}
    for r in recs:
        if r.get("pass", 1) != pas or r.get("status") not in ("INFEASIBLE", "FEASIBLE"):
            continue
        d = out.setdefault(r["cls"], dict(status=None, subs={}, fams=set()))
        d["fams"].add(fam(r.get("solver")))
        sub = r.get("sub", "whole")
        if r["status"] == "FEASIBLE":
            d["status"] = "FEASIBLE"
        elif sub == "whole":
            d["status"] = d["status"] or "INFEASIBLE"
        else:
            key = (r.get("scheme", "chain"), r.get("base_opts", "{}"))
            d["subs"].setdefault(key, set()).add(sub)
            if r.get("nsub") and len(d["subs"][key]) >= r["nsub"]:
                d["status"] = d["status"] or "INFEASIBLE"
    return out
