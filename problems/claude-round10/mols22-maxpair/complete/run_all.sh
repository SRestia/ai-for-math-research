#!/usr/bin/env bash
# 跑全部立方体 (cubes.txt), 并行度 $2 (默认 6)。可重入: 已 VERIFIED 的跳过。
D="$1"; J=${2:-6}
( grep ' nontrivial ' "$D/cubes.txt"; grep ' trivial ' "$D/cubes.txt" ) | awk '{print $1, $2, $3}' | xargs -P $J -L 1 bash "$D/one_cube.sh" "$D"
