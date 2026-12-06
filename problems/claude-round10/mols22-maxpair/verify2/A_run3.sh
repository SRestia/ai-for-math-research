#!/bin/bash
# Role A v3 (bitmask enumerator, same search order): controls + main run.
set -e
D="/mnt/g/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair"
cd "$D/verify2"
gcc -O2 -march=native -o A_verify3 A_verify3.c
gcc -O2 -march=native -DN=7 -o A_verify3_7 A_verify3.c
gcc -O2 -march=native -DN=3 -o A_verify3_3 A_verify3.c
for n in 3 7; do
  echo "== v3 control n=$n"
  ./A_verify3_$n A_ctrl${n}_L.txt A_ctrl${n}_M.txt A_ctrl${n}_list_v3.txt 2>/dev/null
  cmp A_ctrl${n}_list.txt A_ctrl${n}_list_v3.txt && echo "list identical to v1"
done
echo "== v3 MAIN n=22"
/usr/bin/time -v ./A_verify3 "$D/FOUND_L.txt" "$D/FOUND_M.txt" A_transversals_v3.txt 2> A_progress_v3.txt
grep -E "Elapsed|Maximum resident" A_progress_v3.txt
echo "lines: $(wc -l < A_transversals_v3.txt)"
echo "sha256(LC_ALL=C text-sorted list, one transversal per line, cols by row 0..21 space-separated, LF):"
LC_ALL=C sort A_transversals_v3.txt | sha256sum
echo "sha256(file as written, numeric-tuple order):"; sha256sum A_transversals_v3.txt
echo "V3DONE"
