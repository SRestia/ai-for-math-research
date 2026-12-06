#!/usr/bin/env bash
# Certificate sweep (run inside WSL oma-claude, detached).  usage: sweep_cert.sh M TIMEOUT_SEC PARALLEL [class list file]
# For every class of classes_mM.json: generate the L+F OPB with the independent generator gen_opb.py, run RoundingSat with
# proof logging and VeriPB (run_one.sh), keep OPB sha256 + logs, delete the proof after a successful check (deterministic;
# rerun to regenerate).  Skips classes already certified in runs.jsonl.  Stop: touch STOP_CERT in the cert/ folder.
set -u
M=$1; TL=$2; PAR=$3; LIST=${4:-}
D="/mnt/g/Projects/Ai For Math - Claude/第九轮/research/code-103-4-81"
W=~/certtools/work
cd $W
N=$(python3 -c "import json;print(len(json.load(open('$D/classes_m$M.json'))['classes']))")
if [ -n "$LIST" ]; then CLS=$(cat "$LIST"); else CLS=$(seq 0 $((N-1))); fi
job() {
  c=$1; name=m${M}_c${c}_LF
  [ -f "$D/cert/STOP_CERT" ] && return
  if grep -q "s VERIFIED UNSATISFIABLE" $W/$name.vp.out 2>/dev/null && grep -q "^s UNSATISFIABLE" $W/$name.rs.out 2>/dev/null; then return; fi
  python3 "$D/cert/gen_opb.py" "$D/classes_m$M.json" $M $c $W/$name --fam LF > /dev/null 2>&1 || { echo "GENFAIL $name"; return; }
  [ -f $W/$name.opb ] || mv $W/$name $W/$name.opb 2>/dev/null
  bash $W/run_one.sh $name $TL
  if grep -q "s VERIFIED UNSATISFIABLE" $W/$name.vp.out 2>/dev/null; then rm -f $W/$name.pbp; echo "$name VERIFIED" >> $W/certified.txt; fi
  echo "$(date '+%F %T') done $name: $(tail -n 1 runs.jsonl | grep -o '"result":"[^"]*"') $(grep -h "^s " $W/$name.vp.out 2>/dev/null)"
}
export -f job; export M TL D W
echo "$(date '+%F %T') sweep m=$M tl=$TL par=$PAR start"
printf "%s\n" $CLS | xargs -P $PAR -I{} bash -c 'job {}'
echo "$(date '+%F %T') sweep m=$M finished"
