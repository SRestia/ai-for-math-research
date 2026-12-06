#!/usr/bin/env bash
# 22 阶负对照: 取一个恰含清单中 1 条横截线 T_i 的立方体, 生成 "少阻断 T_i" 的 CNF。
#  (1) prove_cube 写的证明 (与正式运行相同的生成器) 交给 drat-trim -> 应当 NOT VERIFIED;
#  (2) cadical 求解 -> 应当 SAT, 且模型取真的格恰是 T_i。
# 用法: neg22.sh <complete 目录> a b c
D="$1"; a=$2; b=$3; c=$4; P="$D/.."; W=~/molscomplete/neg; mkdir -p $W; cd $W
i=$(awk -v a=$a -v b=$b -v c=$c '$22==a && $1==b && $2==c {print NR-1}' "$P/FOUND_common_transversals.txt")
[ $(echo "$i" | wc -w) -eq 1 ] || { echo "cube $a $b $c: need exactly one listed transversal, got: $i"; exit 1; }
python3 "$D/gen_complete.py" "$P/FOUND_L.txt" "$P/FOUND_M.txt" "$P/FOUND_common_transversals.txt" neg.cnf --skip $i --unit 21:$a --unit 0:$b --unit 1:$c
pc=$(~/molscomplete/bin/prove_cube "$P/FOUND_L.txt" "$P/FOUND_M.txt" neg.drat 21:$a 0:$b 1:$c)
dt=$(~/tools/drat-trim/drat-trim neg.cnf neg.drat -t 20000 2>&1 | tr '\r' '\n' | grep -E '^s |ERROR' | tr '\n' ' ')
t0=$(date +%s); cadical -q neg.cnf > neg.out; rc=$?; t1=$(date +%s)
m=$(python3 - "$P/FOUND_common_transversals.txt" $i neg.out <<'PY'
import sys
T=[list(map(int,l.split())) for l in open(sys.argv[1])]; i=int(sys.argv[2]); n=22
tv=set()
for l in open(sys.argv[3]):
    if l.startswith('v '): tv |= {int(x) for x in l.split()[1:] if int(x)>0}
print('model_equals_omitted_T' if tv=={1+n*r+T[i][r] for r in range(n)} else 'MODEL_DIFFERS')
PY
)
echo "cube ($a,$b,$c) omit list line $i (0-based) | $(head -1 neg.cnf) sha256=$(sha256sum neg.cnf | cut -c1-64) | $pc | drat-trim on generator proof: $dt| cadical exit=$rc $(grep '^s ' neg.out) $m (${t1}-${t0} -> $((t1-t0)) s)"
rm -rf $W
