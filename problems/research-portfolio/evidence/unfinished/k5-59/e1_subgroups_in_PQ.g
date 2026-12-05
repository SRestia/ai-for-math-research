# E1: which subgroups H of a finite group T can lie inside a product SET  P * Q^x,
# P a Sylow p-subgroup, Q a Sylow q-subgroup (p<q).  (If H is inside P0*Q0 for any
# p-subgroup P0 and q-subgroup Q0, it is inside some P*Q^x with Sylow subgroups.)
# For every pair (P, Q^x) up to simultaneous conjugacy we list
#   - prime-order elements g of order r not in {p,q} with <g> contained in D = P*Q^x
#   - the largest subgroups of D that are not {p,q}-groups (greedy closure search).
# Output: one line per (group,p,q) with aggregated findings; details for hits.

CyclicClosed := function(g, D)
  local h;
  h := g*g;
  while not IsOne(h) do
    if not (h in D) then return false; fi;
    h := h*g;
  od;
  return true;
end;

SubInD := function(H, D)
  local h;
  if Size(H) > Length(D) then return false; fi;
  for h in H do
    if not (h in D) then return false; fi;
  od;
  return true;
end;

# greedy maximal subgroups of D containing g; cand = cyclic-closed elements of D
MaxSubsContaining := function(g, cand, D, limit)
  local res, stack, H, K, c, grew, seen, key, count;
  res := []; stack := [Group(g)]; seen := []; count := 0;
  while Length(stack) > 0 and count < limit do
    H := Remove(stack); count := count + 1;
    grew := false;
    for c in cand do
      if not (c in H) then
        K := ClosureGroup(H, c);
        if SubInD(K, D) then
          grew := true;
          key := [Size(K), Set(GeneratorsOfGroup(K))];
          if ForAll(seen, s -> s <> AsSSortedList(K)) then
            Add(seen, AsSSortedList(K));
            Add(stack, K);
          fi;
        fi;
      fi;
    od;
    if not grew then Add(res, H); fi;
  od;
  return res;
end;

ONLYPQ := fail;   # set to [p,q] to restrict
TestGroup := function(T, name, deep)
  local primes, p, q, P, Q, NP, NQ, reps, x, Qx, D, a, b, g, o, r, hits, ix,
        cand, byorder, summary, H, maxs, best, pq, nontriv, Lp, Lq, tot, f;
  primes := PrimeDivisors(Size(T));
  for p in primes do for q in primes do if p < q and (ONLYPQ = fail or ONLYPQ = [p,q]) then
    P := SylowSubgroup(T, p); Q := SylowSubgroup(T, q);
    NP := Normalizer(T, P); NQ := Normalizer(T, Q);
    reps := List(DoubleCosetRepsAndSizes(T, NQ, NP), r -> r[1]);
    Lp := AsList(P);
    summary := rec(); tot := 0; best := [];
    ix := 0;
    for x in reps do
      ix := ix + 1;
      Qx := Q^x; Lq := AsList(Qx);
      D := [];
      for a in Lp do for b in Lq do Add(D, a*b); od; od;
      D := Set(D);
      if Length(D) <> Size(P)*Size(Q) then Error("size"); fi;
      cand := [];
      for g in D do
        if not IsOne(g) then
          o := Order(g);
          if IsPrimeInt(o) and o <> p and o <> q and CyclicClosed(g, D) then
            Add(cand, g);
            if not IsBound(summary.(o)) then summary.(o) := 0; fi;
            summary.(o) := summary.(o) + 1;
          fi;
        fi;
      od;
      if deep and Length(cand) > 0 then
        # all cyclic-closed elements (any order) as extension candidates
        f := Filtered(D, g -> not IsOne(g) and CyclicClosed(g, D));
        for g in cand do
          maxs := MaxSubsContaining(g, f, D, 200);
          for H in maxs do
            if Size(H) > Order(g) then
              AddSet(best, [Size(H), StructureDescription(H), IsSolvableGroup(H), ix]);
              if not IsSolvableGroup(H) then
                Print("!!! NONSOLVABLE subgroup inside D: ", name, " p=", p, " q=", q, " H=", StructureDescription(H),
                      " gens=", GeneratorsOfGroup(H), " P=", GeneratorsOfGroup(P), " Qx=", GeneratorsOfGroup(Qx), "\n");
              fi;
            fi;
          od;
        od;
      fi;
    od;
    Print(name, " |T|=", Size(T), " p=", p, " q=", q, " pairs=", Length(reps),
          " |D|=", Size(P)*Size(Q), " closed-prime-order-nonpq-elts(by r)=", summary, "\n");
    if Length(best) > 0 then
      Print("   larger non-{p,q} subgroups inside D: ", best{[Maximum(1,Length(best)-7)..Length(best)]}, "\n");
    fi;
  fi; od; od;
end;
