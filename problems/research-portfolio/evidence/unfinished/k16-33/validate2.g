# validate2.g -- second validation layer: orders 128 (all) and 256 (pseudo-random sample)
# independent methods: a(G) by plain recursion over all noncentral class representatives,
# normal abelian subgroups by brute force over NormalSubgroups(G).
# usage: gap -q -c 'ORD:=128; LIST:=[1..2328]; OUT:="v.txt";' validate2.g
Read("lib.g");
MaxAbPlain := function(G)
  local best, c, v;
  if IsAbelian(G) then return Size(G); fi;
  best := 1;
  for c in ConjugacyClasses(G) do
    if Size(c) > 1 and Size(G)/Size(c) > best then
      v := MaxAbPlain(Centralizer(G, Representative(c)));
      if v > best then best := v; fi;
    fi;
  od;
  return best;
end;
bad := 0; cnt := 0;
for i in LIST do
  G := SmallGroup(ORD, i);
  a := MaxAb(G);
  cnt := cnt + 1;
  if a <> MaxAbPlain(G) then bad := bad + 1; AppendTo(OUT, "MISMATCH MaxAb ", ORD, " ", i, "\n"); fi;
  if HasNormalAb(G, a) <> (BruteNormalAb(G) = a) then bad := bad + 1; AppendTo(OUT, "MISMATCH HasNormalAb ", ORD, " ", i, "\n"); fi;
od;
AppendTo(OUT, "VALID ", ORD, " checked=", cnt, " mismatches=", bad, "\n");
QUIT;
