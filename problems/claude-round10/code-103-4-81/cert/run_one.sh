#!/usr/bin/env bash
# usage (inside WSL): run_one.sh NAME TIMEOUT_SEC [extra roundingsat args]
# expects ~/certtools/work/NAME.opb ; writes NAME.pbp (proof), NAME.rs.out, NAME.vp.out, and appends a JSON line to runs.jsonl
set -u
W=~/certtools/work; cd $W
N=$1; TL=$2; shift 2
RS=~/certtools/roundingsat/build/roundingsat
VP=~/.cargo/bin/veripb
SHA=$(sha256sum $N.opb | cut -d' ' -f1)
t0=$(date +%s.%N)
/usr/bin/time -f "%e %M" -o $N.rs.time timeout $TL $RS --proof-log=$N.pbp "$@" $N.opb > $N.rs.out 2>&1
rc=$?
t1=$(date +%s.%N)
res=$(grep -E "^s " $N.rs.out | head -1)
psz=$(stat -c %s $N.pbp 2>/dev/null || echo 0)
vres="not_run"; vt=0; vmem=0
if [[ "$res" == "s UNSATISFIABLE" ]]; then
  /usr/bin/time -f "%e %M" -o $N.vp.time $VP $N.opb $N.pbp > $N.vp.out 2>&1
  vrc=$?
  vres="rc=$vrc; $(grep -iE 'succeeded|verification|contradiction|error|fail' $N.vp.out | head -3 | tr '\n' ' ' | tr '"' "'")"
  read vt vmem < $N.vp.time
fi
read rst rmem < $N.rs.time
psha=$(sha256sum $N.pbp 2>/dev/null | cut -d' ' -f1)
echo "{\"name\":\"$N\",\"opb_sha256\":\"$SHA\",\"rs_args\":\"$*\",\"timeout\":$TL,\"rs_rc\":$rc,\"result\":\"$res\",\"rs_sec\":$rst,\"rs_maxrss_kb\":$rmem,\"proof_bytes\":$psz,\"proof_sha256\":\"$psha\",\"veripb\":\"$vres\",\"vp_sec\":$vt,\"vp_maxrss_kb\":$vmem,\"ts\":\"$(date '+%F %T')\"}" >> runs.jsonl
