#!/bin/bash
# Role A: build, controls, main run.
set -e
D="/mnt/g/Projects/Ai For Math - Claude/第九轮/research/mols22-maxpair"
V="$D/verify2"
cd "$V"
gcc -O2 -march=native -o A_verify A_verify.c
gcc -O2 -march=native -DN=7 -o A_verify7 A_verify.c
gcc -O2 -march=native -DN=3 -o A_verify3 A_verify.c
gcc -O2 -march=native -DN=9 -o A_verify9 A_verify.c  # unused
# controls: cyclic MOLS L=i+j, M=i+2j mod n
for n in 3 7; do
  python3 - "$n" <<'PY'
import sys
n=int(sys.argv[1])
open(f"A_ctrl{n}_L.txt","w").write("\n".join(" ".join(str((i+j)%n) for j in range(n)) for i in range(n))+"\n")
open(f"A_ctrl{n}_M.txt","w").write("\n".join(" ".join(str((i+2*j)%n) for j in range(n)) for i in range(n))+"\n")
PY
  echo "== control n=$n (expected: n=3 no cover, n=7 cover exists)"
  ./A_verify$n A_ctrl${n}_L.txt A_ctrl${n}_M.txt A_ctrl${n}_list.txt
done
echo "== MAIN n=22"
/usr/bin/time -v ./A_verify "$D/FOUND_L.txt" "$D/FOUND_M.txt" A_transversals.txt 2> A_time.txt
grep -E "Elapsed|Maximum resident" A_time.txt
echo "lines: $(wc -l < A_transversals.txt)"
echo "sha256(sorted list, one transversal per line, cols by row space-separated, LF, trailing LF):"
LC_ALL=C sort A_transversals.txt | sha256sum
echo "sha256(file as written, numeric-tuple order):"; sha256sum A_transversals.txt
