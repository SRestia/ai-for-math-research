"""negative controls for check_opb_file.py: write mutated copies of an OPB file (one change each)."""
import sys, re
src, out = sys.argv[1], sys.argv[2]
L = open(src).read().splitlines()
muts = {}
# 1: change rhs of the 500th line (a line-ub row in LF) by one
a = list(L); a[500] = re.sub(r">= (-?\d+) ;", lambda mm: f">= {int(mm.group(1)) - 1} ;", a[500]); muts["rhs"] = a
# 2: drop one variable from a row
b = list(L); b[300] = re.sub(r"^[+-]\d+ x\d+ ", "", b[300]); muts["dropvar"] = b
# 3: delete one row (and fix header count)
c = list(L[:1]) + L[1:700] + L[701:]
c[0] = re.sub(r"#constraint= (\d+)", lambda mm: f"#constraint= {int(mm.group(1)) - 1}", c[0])
c[0] = re.sub(r"#equal= (\d+)", lambda mm: f"#equal= {int(mm.group(1)) - (1 if ' = ' in L[700] else 0)}", c[0]); muts["delrow"] = c
# 4: cut B: change a z coefficient 2 -> 1 in the last >= 2 row
d = list(L); i = max(k for k, s in enumerate(d) if s.endswith(">= 2 ;")); d[i] = d[i].replace("+2 x", "+1 x"); muts["zcoef"] = d
for k, v in muts.items():
    open(f"{out}_{k}.opb", "w", newline="\n").write("\n".join(v) + "\n")
    print(k, sum(1 for x, y in zip(L, v) if x != y) + abs(len(L) - len(v)), "lines changed")
