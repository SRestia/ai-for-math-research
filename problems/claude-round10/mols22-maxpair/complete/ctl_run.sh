#!/usr/bin/env bash
# 小阶正负对照。在 WSL 里运行:  bash ctl_run.sh <complete 目录>
# 正: 阻断全部 -> 应 UNSAT, DRAT 证明由 drat-trim 检查。
# 负: 少阻断第 i 条 -> 应 SAT, 且模型取真的格恰是第 i 条。
D="$1"; W=~/molscomplete/ctl; mkdir -p "$W"; cd "$W"
DT=~/tools/drat-trim/drat-trim
for n in 7 11 13; do
  L="$D/ctl/ctl${n}_L.txt"; M="$D/ctl/ctl${n}_M.txt"; T="$D/ctl/ctl${n}_list.txt"
  N=$(wc -l < "$T")
  python3 "$D/gen_complete.py" "$L" "$M" "$T" full$n.cnf
  cadical -q full$n.cnf full$n.drat > full$n.out; rc=$?
  dt=$($DT full$n.cnf full$n.drat | tr '\r' '\n' | grep -E '^(s |c verification time)' | tr '\n' ' ')
  echo "n=$n list=$N FULL: cadical_exit=$rc $(grep '^s ' full$n.out) | drat-trim: $dt | cnf_sha256=$(sha256sum full$n.cnf | cut -c1-64) | $(head -1 full$n.cnf)"
  if [ $n -le 11 ]; then idx=$(seq 0 $((N-1))); else idx=$(seq 0 97 $((N-1))); idx="$idx $((N-1))"; fi
  ok=0; bad=0; cnt=0
  for i in $idx; do
    cnt=$((cnt+1))
    python3 "$D/gen_complete.py" "$L" "$M" "$T" skip.cnf --skip $i
    cadical -q skip.cnf > skip.out; rc=$?
    r=$(python3 - "$T" $i $n skip.out $rc <<'PY'
import sys
T=[list(map(int,l.split())) for l in open(sys.argv[1])]; i=int(sys.argv[2]); n=int(sys.argv[3]); rc=int(sys.argv[5])
tv=set()
for l in open(sys.argv[4]):
    if l.startswith('v '):
        tv |= {int(x) for x in l.split()[1:] if int(x)>0}
want={1+n*r+T[i][r] for r in range(n)}
print('OK' if rc==10 and tv==want else 'BAD rc=%d'%rc)
PY
)
    if [ "$r" = OK ]; then ok=$((ok+1)); else bad=$((bad+1)); echo "  n=$n skip=$i $r"; fi
  done
  echo "n=$n SKIP-ONE: tested=$cnt  SAT_and_model_equals_omitted=$ok  bad=$bad"
done
rm -rf "$W"
