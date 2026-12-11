# Focused node: uniform mod-2 crossing obstruction for covers of K_{1,2,2,2} (Negami conjecture)

## Setting (all conventions)
- K = K_{1,2,2,2}: vertex 0 is the apex; vertices 1..6 form the octahedron, non-adjacent pairs {1,2}, {3,4}, {5,6}; the other 18 pairs are edges. The 12 octahedron edges are "ordinary edges"; the 6 edges 0v are "spokes".
- A cover π: H → K is a surjective graph homomorphism that maps the neighbourhood of every vertex bijectively onto the neighbourhood of its image. For a connected cover of fold n, label fibres v_s (s = 1..n) so that spokes are 0_s—v_s; each ordinary edge ab is then a permutation p_ab of {1..n}. H is determined by the 12 permutations.
- Known: Negami's conjecture ⇔ K has no finite planar cover (Hliněný). Planar covers of non-planar graphs have even fold (Archdeacon–Richter). K has a finite planar *emulator* (Rieck–Yamashita; neighbourhood maps only surjective), so any argument that also applies to emulators is wrong. K − e is projective-planar for every edge e, hence K − e has planar double covers, so any argument must use every edge of K.

## The criterion X_1 (strong Hanani–Tutte, restricted)
Place the vertices of H on a circle and draw edges as chords. For edges e = ab, f = cd of H with no common endpoint let q(e,f) ∈ F_2 be 1 iff the endpoints alternate. Variables x_{e,v} ∈ F_2 (edge e moved across vertex v). If H is planar, the system
  x_{e,c} + x_{e,d} + x_{f,a} + x_{f,b} = q(e,f)
is consistent over every set of independent edge pairs. Keep only two types of pairs:
- type A: π(e), π(f) have no common endpoint in K;
- type B: π(e), π(f) are distinct edges meeting at the apex 0, and e, f pass through different apex preimages 0_s ≠ 0_t.

**X_1: for every finite connected cover H of K, the A∪B system is inconsistent.** X_1 ⇒ Negami.

## What is already proved (you may use these)
1. X_1 holds for: all odd folds (a K_{3,3} A-certificate lifts with multiplicity d², odd); all connected 2-fold and all connected 4-fold covers (exhaustive); all regular covers with elementary abelian deck group; abelian regular covers with elementary abelian Sylow-2; odd-fold refinements of any of these.
2. **Three-partition certificate (fold-independent).** Fix a layer s and four distinct ordinary colours. For each of the three 2|2 partitions ab|cd (sides may be swapped) require: ab is an ordinary edge; let O be the cycle of p_ab containing s; after deleting all vertices of colours a, b and the apex vertices 0_t (t ∈ O), there is a path from c_s to d_s. If all three partitions pass, an explicit A∪B row dependency with right-hand side 1 exists (equivalently an element t ∈ H_1 of the restricted deleted product with 2t = 0 and swap-character 1), so the system is inconsistent. In the model with 12 independent uniform permutations, this test succeeds with probability ≥ 1 − 3/n − O(n⁻²).
3. **Descent theorem.** Let F be a set of ordinary base edges, pairwise sharing an endpoint (a star at an ordinary colour, or a triangle). If H is A∪B-consistent, every connected component of H − π⁻¹(F) can be completed (re-matching the F-edges within its own layer set) to a connected A∪B-consistent cover. Hence a minimal-fold consistent cover stays connected after deleting any such F; and if some such deletion leaves an orbit of odd size, of size 2, or of size 4, the cover is excluded.
4. **Completion criterion.** For a cover of K − F with a solution x, the F-edges can be added consistently iff for each ab ∈ F the multisets of classes σ_v ∈ C¹(S;F_2)/δC⁰(S;F_2) (S = skeleton after deleting colours a, b; σ_v from λ_v(f) = [i<v<j] + x_{f,v}) on the a-side and the b-side coincide with integer multiplicities.

## Known obstacles (a proof must get past these)
- Certificates cannot be uniformly local: for any L, N there are connected regular even-fold covers with odd certificates, girth > L and no intermediate quotient of fold 2..N; so no proof by "bounded-size certificate" or "small quotient".
- The family n = 2^k ≥ 8 with offsets (h_1..h_6) = (0,2,1,3,4,5), p_ab(s) = s + h_b − h_a mod n, identity spokes, evades both item 2 and item 3, yet is excluded by one fixed 127-row A-certificate on layers 0..4.
- Leak example: K minus the three ordinary edges {13, 14, 35} has a connected non-planar double cover whose A∪B system is consistent. So the full edge set must be used.

## The node to attack
Let H be a connected even-fold cover of K that is A∪B-consistent and of minimal fold among such. Then (P1) H − π⁻¹(F) is connected for every pairwise-intersecting F; (P2) no such deletion has an orbit of size odd, 2 or 4; (P3) the three-partition test fails at every layer and every choice of four colours. **Show no such H exists** (this proves X_1, hence Negami), or **construct one** (refuting X_1; note this does not by itself refute Negami unless H is planar).

## Questions
1. Prove the node (any approach: structure of the monodromy group under P1–P3, a new uniform certificate, an induction on the 2-part of the fold, Z/4 or integral lifts of the obstruction, …). State precisely where the bijective matching structure of a cover (not available for emulators) and every edge of K are used.
2. If a uniform proof is impossible, what is the mechanism? Give the family or structure on which it fails, and say whether it threatens the original conjecture.
3. List precise remaining gap lemmas (one sentence each) and any claims you consider refuted, with counterexamples.

Answer in Chinese if convenient, English is fine. Be explicit about what is proved versus conjectured.
