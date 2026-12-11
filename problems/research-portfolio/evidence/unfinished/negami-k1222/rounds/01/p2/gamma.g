# Gamma_p(I(K_{1,2,2,2}), delta_apex) -- code from rounds/01/plan/plan.md P2 step 1 (astra), run by director.
MakeGamma := function(p)
  local es, f, x, j, rels, v, inc, t, k, word;
  es := Filtered(Combinations([0..6],2), e -> not (e in [[1,2],[3,4],[5,6]]));
  f := FreeGroup(19); x := GeneratorsOfGroup(f); j := x[19];
  rels := List(x, a -> a^p);
  for k in [1..18] do Add(rels, Comm(x[k],j)); od;
  for v in [0..6] do
    inc := Filtered([1..18], k -> v in es[k]);
    for t in Combinations(inc,2) do Add(rels, Comm(x[t[1]],x[t[2]])); od;
    word := One(f);
    for k in inc do
      if v=es[k][1] then word := word*x[k]^-1; else word := word*x[k]; fi;
    od;
    if v=0 then word := word*j^-1; fi;
    Add(rels,word);
  od;
  return f/rels;
end;;
RunClass := function(p,c,w)
  local g, phi, q, j, t;
  t := Runtime();
  g := MakeGamma(p);
  phi := PqEpimorphism(g : Prime := p, ClassBound := c, PqWorkspace := w);
  q := Range(phi);
  j := Image(phi, GeneratorsOfGroup(g)[19]);
  Print("RESULT p=",p," class_bound=",c," order=",p,"^",Length(Pcgs(q))," pclass=",PClassPGroup(q),
        " J_order=",Order(j)," secs=",Int((Runtime()-t)/1000),"\n");
  return [phi,q];
end;;
# Prime-power modulus m = prime^k: Gamma_m with p-quotient for that prime.
RunMod := function(m,prime,c,w)
  local g, phi, q, j, t;
  t := Runtime();
  g := MakeGamma(m);
  phi := PqEpimorphism(g : Prime := prime, ClassBound := c, PqWorkspace := w);
  q := Range(phi);
  j := Image(phi, GeneratorsOfGroup(g)[19]);
  Print("RESULT m=",m," class_bound=",c," order=",prime,"^",Length(Pcgs(q))," pclass=",PClassPGroup(q),
        " J_order=",Order(j)," secs=",Int((Runtime()-t)/1000),"\n");
  return [phi,q];
end;;
