# lib.g -- core routines for Kourovka 16.33 / 21.51 scans (finite p-groups, pc groups preferred)
#
# a(G)  = MaxAb(G)      : maximal order of an abelian subgroup
# na(G)                  : maximal order of a NORMAL abelian subgroup
# 21.51-counterexample (max-order form): na(G) < a(G)
# 16.33-counterexample : no A of order a(G), abelian, with A normal in <A^G>
#   (equivalence with the problem statement "for some n" is proved in 归约与引理.md)
#
# Elementary-abelian variants: prefix "El".

# ---------- a(G): maximal abelian order, with lower bound lb (returns value <= lb if cannot beat) ----------
MaxAbLB := function(G, lb)
  local Z, best, cl, c, list, pair, C, v, hom, Q, p, x;
  if IsAbelian(G) then return Size(G); fi;
  p := PrimePGroup(G);
  best := lb;
  # a nonabelian p-group has no abelian subgroup of index 1
  if Size(G) / p <= best then return best; fi;
  Z := Centre(G);
  # a maximal abelian subgroup A contains Z and some x with xZ of order p in G/Z; A <= C_G(x).
  # C_G(x) depends only on xZ, and up to conjugacy on the class of xZ in G/Z.
  hom := NaturalHomomorphismByNormalSubgroup(G, Z);
  Q := Image(hom);
  cl := ConjugacyClasses(Q);
  list := [];
  for c in cl do
    if Order(Representative(c)) = p then
      x := PreImagesRepresentative(hom, Representative(c));
      C := Centralizer(G, x);
      Add(list, [Size(C), C]);
    fi;
  od;
  SortBy(list, x -> -x[1]);
  for pair in list do
    if pair[1] <= best then break; fi;
    v := MaxAbLB(pair[2], best);
    if v > best then best := v; fi;
  od;
  return best;
end;

MaxAb := function(G)
  return MaxAbLB(G, 1);
end;

# ---------- does G have a normal abelian subgroup of order >= target (target should be a(G)) ----------
# DFS over G-normal abelian subgroups N with N = Z(C_G(N)); steps are central chief factors inside C_G(N).
# Complete because a normal abelian A of maximal abelian order containing N satisfies:
#   A <= C_G(N), A >= Z(C_G(N)), and if A > N then A/N meets Z(G/N) nontrivially.
HasNormalAb := function(G, target)
  local seen, dfs;
  seen := [];
  dfs := function(N)
    local C, hom, Q, U, u, x, N2;
    C := Centralizer(G, N);
    if Size(C) < target then return false; fi;
    N := Centre(C);
    if Size(N) >= target then return true; fi;
    if IsAbelian(C) then return Size(C) >= target; fi;
    if N in seen then return false; fi;
    Add(seen, N);
    if MaxAbLB(C, target - 1) < target then return false; fi;
    hom := NaturalHomomorphismByNormalSubgroup(G, N);
    Q := Image(hom);
    U := Intersection(Centre(Q), Image(hom, C));
    U := Omega(U, PrimePGroup(G), 1);
    for u in U do
      if not IsOne(u) then
        x := PreImagesRepresentative(hom, u);
        N2 := ClosureGroup(N, x);
        if dfs(N2) then return true; fi;
      fi;
    od;
    return false;
  end;
  return dfs(Centre(G));
end;

# ---------- all abelian subgroups of order target = a(G) (as a list; not reduced up to conjugacy) ----------
# DFS over abelian N with N = Z(C_G(N)); extension by class representatives of C_G(N) outside N.
# Complete up to G-conjugacy: every A in script-A(G) containing N lies in C=C_G(N), contains Z(C),
# and contains some x in C \ N; conjugating A inside C we may take x a class representative of C.
AllMaxAb := function(G, target)
  local seen, leaves, dfs;
  seen := [];
  leaves := [];
  dfs := function(N)
    local C, cl, c, x, N2, hom;
    C := Centralizer(G, N);
    if Size(C) < target then return; fi;
    N := Centre(C);
    if N in seen then return; fi;
    Add(seen, N);
    if IsAbelian(C) then
      if Size(C) = target then Add(leaves, C); fi;
      return;
    fi;
    if MaxAbLB(C, target - 1) < target then return; fi;
    hom := NaturalHomomorphismByNormalSubgroup(C, N);
    cl := ConjugacyClasses(Image(hom));
    for c in cl do
      if Order(Representative(c)) = PrimePGroup(G) then
        x := PreImagesRepresentative(hom, Representative(c));
        N2 := ClosureGroup(N, x);
        dfs(N2);
      fi;
    od;
  end;
  dfs(Centre(G));
  return leaves;
end;

# reduce a list of subgroups up to G-conjugacy
UpToConj := function(G, L)
  local reps, A, found, B;
  reps := [];
  for A in L do
    found := false;
    for B in reps do
      if Size(B) = Size(A) and IsConjugate(G, A, B) then found := true; break; fi;
    od;
    if not found then Add(reps, A); fi;
  od;
  return reps;
end;

# A normal in its normal closure?
Is2Subnormal := function(G, A)
  return IsNormal(NormalClosure(G, A), A);
end;

# 16.33 test (abelian version): returns record
#   a   = max abelian order, na21 = true iff some max-order abelian subgroup is normal in G,
#   ok1633 = true iff some max-order abelian subgroup is normal in its normal closure,
#   nA = number of max-order abelian subgroups found (not up to conjugacy)
Test1633 := function(G)
  local a, L, A, r;
  a := MaxAb(G);
  r := rec(a := a, normal := false, ok1633 := false, nA := 0);
  if HasNormalAb(G, a) then r.normal := true; r.ok1633 := true; return r; fi;
  L := AllMaxAb(G, a);
  r.nA := Length(L);
  for A in L do
    if Is2Subnormal(G, A) then r.ok1633 := true; return r; fi;
  od;
  return r;
end;

# ---------- brute force versions for validation (small orders only) ----------
BruteMaxAb := function(G)
  local best, cc, c, H;
  best := 1;
  for c in ConjugacyClassesSubgroups(G) do
    H := Representative(c);
    if IsAbelian(H) and Size(H) > best then best := Size(H); fi;
  od;
  return best;
end;

BruteNormalAb := function(G)
  local best, H;
  best := 1;
  for H in NormalSubgroups(G) do
    if IsAbelian(H) and Size(H) > best then best := Size(H); fi;
  od;
  return best;
end;

# brute force: max order of abelian B with B normal in <B^G>; and elementary abelian analogue
Brute2Sub := function(G, elem)
  local best, c, H;
  best := 1;
  for c in ConjugacyClassesSubgroups(G) do
    H := Representative(c);
    if Size(H) > best and ((elem and IsElementaryAbelian(H)) or ((not elem) and IsAbelian(H))) then
      if Is2Subnormal(G, H) then best := Size(H); fi;
    fi;
  od;
  return best;
end;

BruteMaxElAb := function(G)
  local best, c, H;
  best := 1;
  for c in ConjugacyClassesSubgroups(G) do
    H := Representative(c);
    if IsElementaryAbelian(H) and Size(H) > best then best := Size(H); fi;
  od;
  return best;
end;

# ---------- all NORMAL abelian subgroups of order target = a(G) ----------
# same DFS as HasNormalAb, but collecting every leaf (deduplicated).
AllNormalMaxAb := function(G, target)
  local seen, leaves, dfs;
  seen := [];
  leaves := [];
  dfs := function(N)
    local C, hom, Q, U, u, x, N2;
    C := Centralizer(G, N);
    if Size(C) < target then return; fi;
    N := Centre(C);
    if N in seen then return; fi;
    Add(seen, N);
    if IsAbelian(C) then
      if Size(C) = target then Add(leaves, C); fi;
      return;
    fi;
    if MaxAbLB(C, target - 1) < target then return; fi;
    hom := NaturalHomomorphismByNormalSubgroup(G, N);
    Q := Image(hom);
    U := Intersection(Centre(Q), Image(hom, C));
    U := Omega(U, PrimePGroup(G), 1);
    for u in U do
      if not IsOne(u) then
        x := PreImagesRepresentative(hom, u);
        N2 := ClosureGroup(N, x);
        dfs(N2);
      fi;
    od;
  end;
  dfs(Centre(G));
  return leaves;
end;
