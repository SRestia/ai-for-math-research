# ext2.g -- all groups G of order 2|M| containing a given p-group M (p = 2) as a subgroup of index 2.
#
# G = <M, u>, m^u = alpha(m), u^2 = m0, where alpha in Aut(M), alpha^2 = inn(m0), alpha(m0) = m0.
# Up to isomorphism it suffices to take
#   * alpha-bar over representatives of the conjugacy classes of Out(M) of elements of order <= 2,
#   * for each alpha (one lift), m0 = m1*z with alpha^2 = inn(m1), z in Z(M), alpha(m1 z) = m1 z,
#     z modulo { w*alpha(w) : w in Z(M) }.
# (The list may contain isomorphic duplicates; it is complete.)
#
# Construction: W = M : <a>, a of order 2^L acting as alpha; C = <a^2 * m0^-1> is central in W and meets M
# trivially when 2^(L-1) >= exponent(M); G = W / C.
LoadPackage("autpgrp");

# element m of M with inn(m) = beta (beta an inner automorphism), or fail
InnerRep := function(M, beta)
  local gens;
  gens := GeneratorsOfGroup(M);
  return RepresentativeAction(M, gens, List(gens, g -> Image(beta, g)), OnTuples);
end;

# filt: a function alpha -> true/false; classes whose representative fails the filter are skipped.
# The filter must be invariant under composing alpha with inner automorphisms and under Aut(M)-conjugacy
# only in the sense needed by the caller (seeds_up.g uses "alpha fixes no M-normal member of script-A(M)",
# which is invariant under inner automorphisms; Aut(M)-conjugate classes give isomorphic extensions and the
# property "the extension has a normal member" is an isomorphism invariant, so skipping is safe).
Extensions2F := function(M, includeInnerClass, filt)
  local A, gensA, isoP, AP, InnA, InnP, nat, Out, cls, c, abar, alphaP, alpha, m1, Z, cz, sols, z, N, reps,
        seenN, m0, L, Cy, a, hom, W, embM, embC, cen, G, res, w, zz, target, T, x, e1, e2, mm;
  res := [];
  A := AutomorphismGroup(M);
  isoP := IsomorphismPermGroup(A);
  AP := Image(isoP);
  InnA := InnerAutomorphismsAutomorphismGroup(A);
  InnP := Image(isoP, InnA);
  nat := NaturalHomomorphismByNormalSubgroup(AP, InnP);
  Out := Image(nat);
  Z := Centre(M);
  L := LogInt(Exponent(M), 2) + 2;
  for c in ConjugacyClasses(Out) do
    abar := Representative(c);
    if (IsOne(abar) and includeInnerClass) or Order(abar) = 2 then
      if IsOne(abar) then
        alpha := IdentityMapping(M);
        m1 := One(M);
      else
        alphaP := PreImagesRepresentative(nat, abar);
        alpha := PreImagesRepresentative(isoP, alphaP);
        if not filt(alpha) then continue; fi;
        m1 := InnerRep(M, alpha * alpha);
        if m1 = fail then Error("alpha^2 not inner"); fi;
      fi;
      # solve z * alpha(z)^-1 = m1^-1 * alpha(m1) for z in Z(M)
      target := m1^-1 * Image(alpha, m1);
      sols := Filtered(Elements(Z), z -> z * Image(alpha, z)^-1 = target);
      if Length(sols) > 0 then
        N := Subgroup(Z, List(GeneratorsOfGroup(Z), w -> w * Image(alpha, w)));
        # representatives of sols modulo N
        reps := []; seenN := [];
        for z in sols do
          if not ForAny(reps, x -> x^-1 * z in N) then Add(reps, z); fi;
        od;
        for z in reps do
          m0 := m1 * z;
          Cy := CyclicGroup(IsPcGroup, 2^L);
          a := MinimalGeneratingSet(Cy)[1];
          hom := GroupHomomorphismByImages(Cy, A, [a], [alpha]);
          W := SemidirectProduct(Cy, hom, M);
          embM := Embedding(W, 2);
          embC := Embedding(W, 1);
          cen := Image(embC, a)^2 * Image(embM, m0)^-1;
          T := Subgroup(W, [cen]);
          if not IsNormal(W, T) then Error("C not normal"); fi;
          G := W / T;
          if Size(G) <> 2 * Size(M) then Error("wrong order"); fi;
          Add(res, G);
        od;
      fi;
    fi;
  od;
  return res;
end;

Extensions2 := function(M, includeInnerClass)
  return Extensions2F(M, includeInnerClass, alpha -> true);
end;
