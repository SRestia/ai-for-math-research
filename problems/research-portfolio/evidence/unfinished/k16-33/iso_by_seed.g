# iso_by_seed.g -- isomorphism types of the order-512 21.51-counterexamples, seed by seed.
# Justification for working seed by seed: every such M has |J(M)| = 256 and one conjugacy class in script-A(M),
# so the seed Q (a maximal subgroup containing a member of script-A(M)) equals J(M); hence the isomorphism type
# of the seed is an invariant of M and groups coming from different seeds are never isomorphic.
# Input file BYSEED (made by aux/make_byseed.py) defines  BYSEED := [ [seedid, [code1, code2, ...]], ... ].
# usage: gap -q -c 'INFILE:="byseed512.g"; PROC:=0; NPROC:=2; OUT:="iso512_0.txt";' iso_by_seed.g
Read(INFILE);
inv := function(G)
  local cl;
  cl := ConjugacyClasses(G);
  return [Exponent(G), AbelianInvariants(G), Size(Centre(G)), Length(cl),
          Collected(List(cl, c -> [Order(Representative(c)), Size(c)])),
          List(LowerCentralSeries(G), Size), List(DerivedSeries(G), Size)];
end;
for k in [1..Length(BYSEED)] do
  if k mod NPROC <> PROC then continue; fi;
  groups := List(BYSEED[k][2], c -> PcGroupCode(c, 512));
  invs := List(groups, inv);
  reps := []; repinv := []; count := [];
  for i in [1..Length(groups)] do
    found := false;
    for j in [1..Length(reps)] do
      if repinv[j] = invs[i] and IsomorphismGroups(groups[i], reps[j]) <> fail then
        found := true; count[j] := count[j] + 1; break;
      fi;
    od;
    if not found then Add(reps, groups[i]); Add(repinv, invs[i]); Add(count, 1); fi;
  od;
  AppendTo(OUT, "SEED ", BYSEED[k][1], " groups=", Length(groups), " types=", Length(reps),
           " multiplicities=", count, " invariant_tuples=", Length(Set(invs)), "\n");
od;
AppendTo(OUT, "DONE proc ", PROC, "\n");
QUIT;
