# census_normal.g -- groups SmallGroup(ORD, i), i in [LO..HI], with an EVEN number of NORMAL abelian subgroups
# of maximal abelian order.  (If Q is a maximal subgroup of a 21.51 counterexample M and Q contains a member
# of script-A(M), then M permutes the Q-normal members of script-A(Q) without fixed points, so their number
# is even and, by the scan of orders <= 256, nonzero.)
# usage: gap -q -c 'ORD:=256; LO:=1; HI:=7000; OUT:="cn_a.txt";' census_normal.g
Read("lib.g");
n := 0; ne := 0; nskip := 0; nsmall := 0;
if not IsBound(STEP) then STEP := 1; fi;
for i in [LO, LO + STEP .. LO + STEP * QuoInt(HI - LO, STEP)] do
  R := SmallGroup(ORD, i);
  if not IsAbelian(R) then
    n := n + 1;
    a := MaxAb(R);
    # If R has an abelian subgroup of index 2, the number of such subgroups is 1 or 3 (two distinct ones
    # meet in Z(R) of index 4, and then exactly the 3 maximal subgroups containing Z(R) are abelian):
    # odd, so R is skipped without enumeration.
    if a * 2 = Size(R) then
      nskip := nskip + 1;
      continue;
    fi;
    # Optional skip (only when MINA is set): groups with a(R) < MINA are not needed as seeds.
    # For ORD = 256 use MINA = 32: a 2-group M of order 2^9 has a normal abelian subgroup of order >= 2^4
    # (a maximal normal abelian subgroup A of order 2^k is self-centralizing, so 9 - k <= k(k-1)/2, k >= 4),
    # hence a 21.51 counterexample M of order 2^9 has a(M) >= 32, and a seed Q has a(Q) = a(M).
    if IsBound(MINA) and a < MINA then
      nsmall := nsmall + 1;
      continue;
    fi;
    L := AllNormalMaxAb(R, a);
    if Length(L) mod 2 = 0 then
      ne := ne + 1;
      AppendTo(OUT, "EVEN ", ORD, " ", i, " a=", a, " normalcount=", Length(L),
               " class=", NilpotencyClassOfGroup(R), " |Z|=", Size(Centre(R)), "\n");
    fi;
  fi;
od;
AppendTo(OUT, "DONE ", ORD, " ", LO, " ", HI, " step=", STEP, " nonabelian=", n,
         " index2_skipped=", nskip, " small_a_skipped=", nsmall, " even=", ne, "\n");
QUIT;
