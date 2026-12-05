# seeds_up.g -- library-free "one level up" step.
# Input : a list SEEDS of pc groups (given as [order, code] pairs for PcGroupCode, or SmallGroup ids).
# For each seed Q: all groups M of order 2|Q| with Q maximal (ext2.g, outer classes only).
# Report every M with a(M) = a(Q) that has NO normal abelian subgroup of order a(M) (a 21.51 counterexample
# whose maximal subgroup Q contains a member of script-A(M)), together with:
#   classes = number of M-classes of script-A(M), ok1633, |J(M)|, and the pc code of M (to go one level further).
# usage: gap -q -c 'SEEDFILE:="seeds256.g"; PROC:=0; NPROC:=4; OUT:="up512_0.txt";' seeds_up.g
#   SEEDFILE must define the list SEEDS, entries either [ord, id] (flag "id") or [ord, code] (flag "code"):
#   SEEDS := [ ["id", 256, 1234], ["code", 512, 4711...], ... ];
Read("lib.g");
Read("ext2.g");
Read(SEEDFILE);

for s in [1..Length(SEEDS)] do
  if ((s - 1) mod NPROC) = PROC then
    if SEEDS[s][1] = "id" then
      Q := SmallGroup(SEEDS[s][2], SEEDS[s][3]);
    else
      Q := PcGroupCode(SEEDS[s][3], SEEDS[s][2]);
    fi;
    t0 := Runtime();
    aQ := MaxAb(Q);
    # prune: if alpha fixes a Q-normal member B of script-A(Q), then B is normal in the extension -> not a CE
    NQ := AllNormalMaxAb(Q, aQ);
    if IsBound(NOFILTER) and NOFILTER then
      # control mode: no pruning at all, every outer class of order 2 is built and tested
      exts := Extensions2F(Q, false, alpha -> true);
    elif IsBound(LEVEL2) and LEVEL2 then
      # target: 16.33 counterexamples G containing Q as a maximal subgroup with a(G) = a(Q).
      # If A in script-A(Q) is normal in N_A = <A^Q> and alpha(N_A) = N_A, then N_A is normal in G and
      # A is 2-subnormal in G -> G is not a 16.33 counterexample.  (N_A depends only on the Q-class of A.)
      LQ := UpToConj(Q, AllMaxAb(Q, aQ));
      NCs := [];
      for A in LQ do
        NA := NormalClosure(Q, A);
        if IsNormal(NA, A) and not NA in NCs then Add(NCs, NA); fi;
      od;
      exts := Extensions2F(Q, false, alpha -> not ForAny(NCs, N -> Image(alpha, N) = N));
    else
      exts := Extensions2F(Q, false, alpha -> not ForAny(NQ, B -> Image(alpha, B) = B));
    fi;
    nce := 0;
    for M0 in exts do
      # refine to a fresh pc group (factor groups of pc groups are pc groups already)
      M := M0;
      a := MaxAb(M);
      if a = aQ and not HasNormalAb(M, a) then
        nce := nce + 1;
        L := UpToConj(M, AllMaxAb(M, a));
        J := TrivialSubgroup(M);
        for A in L do J := ClosureGroup(J, A); od;
        J := NormalClosure(M, J);
        ok := ForAny(L, A -> Is2Subnormal(M, A));
        AppendTo(OUT, "CE seed=", SEEDS[s], " |M|=", Size(M), " a=", a, " classes=", Length(L),
                 " ok1633=", ok, " |J|=", Size(J), " JeqM=", Size(J) = Size(M),
                 " class=", NilpotencyClassOfGroup(M), " code=", CodePcGroup(M), "\n");
      fi;
    od;
    AppendTo(OUT, "SEEDDONE ", s, " seed=", SEEDS[s]{[1,2]}, " exts=", Length(exts), " ce=", nce,
             " |Out-classes-used|=?", " ms=", Runtime() - t0, "\n");
  fi;
od;
AppendTo(OUT, "DONE proc ", PROC, "/", NPROC, "\n");
QUIT;
