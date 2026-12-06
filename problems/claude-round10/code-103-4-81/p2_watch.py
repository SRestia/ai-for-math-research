"""Thread balancer for the session-independent runs (each driver process below uses 4 threads):
the main m=18 sweep driver gets  TOTAL - (number of other active drivers)  processes via the file PROCS_m18.
Other drivers = the m=13 CP-SAT re-check (logs/p2_m13_cpsat.out) and the m=18 probe driver (logs/p2_sweep18_probe.out);
a driver counts as active while its .out file does not end (after the last 'driver pid=' line) with
'driver finished' / 'exiting'.  Exits after writing TOTAL once both are inactive.
usage: python p2_watch.py [TOTAL=3]
"""
import os, sys, time
os.chdir(os.path.dirname(os.path.abspath(__file__)))
total = int(sys.argv[1]) if len(sys.argv) > 1 else 3
others = ["logs/p2_m13_cpsat.out", "logs/p2_sweep18_probe.out"]


def active(fn):
    try:
        txt = open(fn, encoding="utf-8", errors="replace").read()
    except OSError:
        return False
    last = txt.rfind("driver pid=")
    return last >= 0 and "driver finished" not in txt[last:] and "exiting" not in txt[last:]


prev = None
while True:
    n_act = sum(active(f) for f in others)
    n = max(1, total - n_act)
    if n != prev:
        open("PROCS_m18", "w").write(str(n))
        print(time.strftime("%F %T"), "other active drivers:", n_act, "-> PROCS_m18 =", n, flush=True)
        prev = n
    if n_act == 0:
        break
    time.sleep(30)
