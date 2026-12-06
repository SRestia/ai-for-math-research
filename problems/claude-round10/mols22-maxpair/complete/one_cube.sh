#!/usr/bin/env bash
# 处理一个立方体: 生成 CNF -> prove_cube 写 DRUP -> drat-trim 检查 -> 记一行结果 -> 通过则删 CNF 和证明。
# 用法: one_cube.sh <complete 目录> a b c
D="$1"; a=$2; b=$3; c=$4
W=~/molscomplete; R=$W/res; mkdir -p $R $W/run; cd $W/run
id=${a}_${b}_${c}
[ -s $R/$id.res ] && grep -q "s VERIFIED" $R/$id.res && exit 0
P="$D/.."
python3 "$D/gen_complete.py" "$P/FOUND_L.txt" "$P/FOUND_M.txt" "$P/FOUND_common_transversals.txt" $id.cnf --unit 21:$a --unit 0:$b --unit 1:$c
sha=$(sha256sum $id.cnf | cut -c1-64)
t0=$(date +%s.%N)
pc=$($W/bin/prove_cube "$P/FOUND_L.txt" "$P/FOUND_M.txt" $id.drat 21:$a 0:$b 1:$c)
t1=$(date +%s.%N)
~/tools/drat-trim/drat-trim $id.cnf $id.drat -t 20000 2>&1 | tr '\r' '\n' > $id.dt; rc=${PIPESTATUS[0]}
t2=$(date +%s.%N)
st=$(grep -E '^s ' $id.dt | head -1); core=$(grep -E 'lemmas in core' $id.dt | sed 's/^c //;s/ using.*//'); triv=$(grep -c 'UNSAT propagating\|trivial' $id.dt)
printf "%s %s %s | cnf_sha256=%s | %s | drat-trim: %s exit=%s | core: %s | gen=%.1fs check=%.1fs\n" $a $b $c $sha "$pc" "$st" $rc "$core" $(echo "$t1 - $t0" | bc) $(echo "$t2 - $t1" | bc) > $R/$id.res
if [ "$st" = "s VERIFIED" ] && [ $rc -eq 0 ]; then rm -f $id.cnf $id.drat $id.dt; fi
