#!/bin/bash
# verify_found.sh [threads] -- re-check the claimed 2-maxMOLS(22) from scratch, without the search programs
# (qdm.cpp / ctrans.cpp / xcover.cpp are NOT used here).
#   Step 1  verify_py.py : L, M Latin + orthogonal; every listed transversal is a common transversal; exhaustive
#                          Python search shows that no 22 listed transversals partition the 484 cells.
#   Step 2  ctrans2.cpp  : independent complete enumeration of ALL common transversals (generic dancing links on
#                          88 items, no symmetry used); the result must equal the list as a set.
# Steps 1+2 together prove: no Latin square is orthogonal to both L and M.
th=${1:-4}
set -e
cd "$(dirname "$0")"
{ echo 22; cat FOUND_L.txt FOUND_M.txt; } > FOUND_pair.txt
python3 verify_py.py FOUND_pair.txt FOUND_common_transversals.txt
g++ -O3 -march=native -fopenmp -o bin/ctrans2 ctrans2.cpp
./bin/ctrans2 FOUND_pair.txt /tmp/found_recheck.tr $th
if cmp <(sort /tmp/found_recheck.tr) <(sort FOUND_common_transversals.txt); then echo "STEP 2 OK: independent enumeration == list (complete)"; else echo "STEP 2 MISMATCH"; exit 1; fi
