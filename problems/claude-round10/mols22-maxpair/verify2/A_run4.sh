#!/bin/bash
# Role A v4: controls (v4 vs v1 lists on cyclic MOLS), then main enumeration split in 2 parts (2 threads).
set -e
D="/mnt/g/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair"
cd "$D/verify2"
gcc -O2 -march=native -o A_verify4 A_verify4.c
for n in 3 7 11 13; do
  gcc -O2 -march=native -DN=$n -o A_v4_$n A_verify4.c
  gcc -O2 -march=native -DN=$n -o A_v1_$n A_verify.c
  python3 - "$n" <<'PY'
import sys
n=int(sys.argv[1])
open(f"A_ctrl{n}_L.txt","w").write("\n".join(" ".join(str((i+j)%n) for j in range(n)) for i in range(n))+"\n")
open(f"A_ctrl{n}_M.txt","w").write("\n".join(" ".join(str((i+2*j)%n) for j in range(n)) for i in range(n))+"\n")
PY
  echo "== control n=$n"
  ./A_v1_$n A_ctrl${n}_L.txt A_ctrl${n}_M.txt A_ctrl${n}_list.txt | grep -E "common|exact"
  ./A_v4_$n enum A_ctrl${n}_L.txt A_ctrl${n}_M.txt 0 2 A_ctrl${n}_v4p0.txt 2>/dev/null
  ./A_v4_$n enum A_ctrl${n}_L.txt A_ctrl${n}_M.txt 1 2 A_ctrl${n}_v4p1.txt 2>/dev/null
  cat A_ctrl${n}_v4p0.txt A_ctrl${n}_v4p1.txt | LC_ALL=C sort > A_ctrl${n}_v4.txt
  LC_ALL=C sort A_ctrl${n}_list.txt | cmp - A_ctrl${n}_v4.txt && echo "v4 list == v1 list"
  ./A_v4_$n xc A_ctrl${n}_L.txt A_ctrl${n}_M.txt A_ctrl${n}_v4.txt 2>/dev/null
done
echo "== MAIN n=22 enumeration (2 parts in parallel)"
start=$(date +%s)
./A_verify4 enum "$D/FOUND_L.txt" "$D/FOUND_M.txt" 0 2 A_trans_p0.txt 2> A_progress_p0.txt &
./A_verify4 enum "$D/FOUND_L.txt" "$D/FOUND_M.txt" 1 2 A_trans_p1.txt 2> A_progress_p1.txt &
wait
echo "enum wall seconds: $(( $(date +%s) - start ))"
cat A_trans_p0.txt A_trans_p1.txt | LC_ALL=C sort > A_transversals.txt
echo "lines: $(wc -l < A_transversals.txt)"
echo "sha256(LC_ALL=C text-sorted list; one transversal per line = columns for rows 0..21, space-separated, LF):"
sha256sum A_transversals.txt
echo "== MAIN exact cover"
/usr/bin/time -f "xc elapsed %e s, maxrss %M KB" ./A_verify4 xc "$D/FOUND_L.txt" "$D/FOUND_M.txt" A_transversals.txt
echo "ALLDONE"
