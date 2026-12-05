# Kourovka 18.20 for finite metabelian groups

**Theorem.** Let \(G\) be finite and suppose \(G'\) is abelian. Any two semiproportional ordinary irreducible complex characters of \(G\) have equal degrees. The extension of the abelianization by \(G'\) may be nonsplit.

## Restrictions to the derived subgroup

Suppose \(L,S\) form a counterexample with \(a=L(1)/S(1)>1\). Put the identity in the first part of the defining partition. Orthogonality and unit norms give the two ratios \(a,-1/a\). Indeed, if the fraction of the squared norm of \(S\) in the first part is \(x\), then \(0<x<1\), and the second ratio \(b\) satisfies \(ax+b(1-x)=0\) and \(a^2x+|b|^2(1-x)=1\). In particular \(L,S\) have the same zeros, and pointwise
\[
 |L|^2-|S|^2=(a-1/a)L\overline S .
\]
On any subgroup on which the restrictions are orthogonal their squared norms are equal. These observations are also in Belonogov (2005), Proposition 1.1 and Lemma 5.1. [Primary paper](https://www.maths.tcd.ie/EMIS/journals/SMZ/2005/02/299.pdf)

Pass to the quotient by the common kernel. Metabelianity and all character hypotheses persist. Put \(A=G'\) in this quotient. By Clifford theory a row \(X\) restricts to \(A\) as \(e_X\) times the sum of one \(G\)-orbit of linear characters. Write \(t_X\) for its orbit length and \(T_X\) for the inertia group of any weight in the orbit. Thus
\[
 X(1)=e_Xt_X,\qquad \|X|_A\|^2=e_X^2t_X,\qquad t_X=[G:T_X].
\]
Since \(G/A\) is abelian, \(T_X\) is normal and fixes every weight of the orbit. An element of \(G\) fixes every weight exactly when its commutators with \(A\) lie in the intersection of their kernels, namely \(A\cap\ker X\). In particular, if \(X\) is faithful, \(T_X=C_G(A)\).

## Which cosets can support a row?

Fix a weight \(\lambda\) of \(X\), with inertia group \(T\). Its Clifford correspondent is an irreducible representation \(U\) of \(T\), of degree \(e_X\), on which \(A\) acts by \(\lambda\). Since \(T/A\) is abelian, commutators act on \(U\) by scalars. Their values give an alternating bicharacter on \(T/A\),
\[
 B_\lambda(xA,yA)=\lambda([x,y]),\qquad [x,y]=xyx^{-1}y^{-1}.
\]
Invariance of \(\lambda\) makes this well-defined and multiplicative in each variable. Write \(R_\lambda\) for the preimage of its radical. Outside \(R_\lambda\), conjugating \(U(x)\) by a suitable \(U(y)\) multiplies it by a scalar different from 1, so its trace is zero. Inside \(R_\lambda\), Schur's lemma says \(U(x)\) is scalar, so the trace has absolute value \(e_X\). Character orthogonality on \(T\) gives \(e_X^2=[T:R_\lambda]\). In particular this degree is fixed by the orbit of \(\lambda\).

Normality of \(T\) and \(R_\lambda\) follows because each contains \(A\) and \(G/A\) is abelian. Since \(X\) is induced from \(U\), it vanishes outside \(R_\lambda\). For \(x\in R_\lambda\), the function \(h\mapsto X(xh)\) on \(A\) is a sum over \(G/T\) of the distinct linear characters \(\lambda^g(h)\) with coefficients the traces of the conjugates of \(U\) at \(x\). Every coefficient has modulus \(e_X\). Linear independence prevents the whole function from vanishing. Consequently the cosets of \(A\) containing at least one nonzero value of \(X\) are exactly \(R_\lambda/A\). The common zeros of \(L,S\) force a common subgroup \(R\) for the two rows. Combining the trace norm with the degree of an induced representation yields
\[
 X(1)^2=[G:R]\,[G:T_X]\qquad (X=L,S).
\]

## The two kernel cases

If \(L,S\) are both faithful then both inertia groups are \(C_G(A)\), so the displayed formula gives equal degrees. In fact this case only uses the equality of the two zero sets.

Now suppose one kernel is nontrivial. Put \(d=S(1)\). If \(g\in\ker L\), the second ratio would give \(S(g)=-a^2d\), impossible by the character bound. Thus \(g\in\ker S\) and the trivial common kernel forces \(L\) to be faithful. Write \(N=\ker S\ne1\). On every nonidentity element of \(N\), \(L=-d/a\), because the first ratio would put that element in \(\ker L\). For every nontrivial \(G\)-normal subgroup \(K\le N\), the \(K\)-fixed subspace of the representation of \(L\) is zero by irreducibility and faithfulness. Averaging its character gives \(|K|=1+a^2\). Thus \(N\) is minimal normal, \(|N|=1+a^2\), and \(a=r\) is an integer (a rational whose square is integral is integral). As \(G\) is solvable, \(N\) is elementary abelian of order a power of some prime \(p\). These kernel constraints also follow from Belonogov (2005), Theorem 4.1 and its corollary.

On \(N\), the character \(L\) equals \((d/r)(\mathrm{Reg}_N-1_N)\). Clifford theory makes \(G\) transitive on the nontrivial characters of \(N\). In particular \(N\) is noncentral since \(|N|\ge5\); minimality now gives \(N=[G,N]\le A\). Set
\[
 I=T_L=C_G(A),\qquad J=T_S=\{g\in G:[g,A]\subseteq N\}.
\]
We have \(I\le J\). The same degree formula gives
\[
 [J:I]=t_L/t_S=(L(1)/S(1))^2=r^2.
\]

The abelian image of \(G\) on \(N\) is cyclic. Indeed \(N\) is simple as an \(\mathbf F_pG\)-module, and the commutative image algebra in \(\operatorname{End}_{\mathbf F_p}(N)\) is a finite field: each nonzero element has invariant kernel zero and its inverse is a positive power of itself. The image group embeds in the multiplicative group of this field. Moreover \(J/I\), acting faithfully on \(A\), embeds in this image on \(N\). To see this, an automorphism in \(J/I\) acting trivially on \(N\) already acts trivially on \(A/N\), hence has the form \(u\mapsto u+f(u+N)\) in additive notation with \(f\in\operatorname{Hom}(A/N,N)\). Composition adds these homomorphisms. This kernel is a \(p\)-group, whereas \(|J/I|=|N|-1\) is prime to \(p\). Thus \(J/I\) is cyclic.

Finally \(I/R\le J/R\) each admits a nondegenerate alternating bicharacter by construction. For completeness, in any finite abelian group with such a form the elementary divisors occur in pairs. In a primary component choose \(x\) of maximal order \(q\). Its pairing character has order \(q\), so some \(y\) pairs to a primitive \(q\)-th root. The span of \(x,y\) is a nondegenerate copy of \(C_q^2\). Splitting off its orthogonal complement and iterating proves the assertion.

If \(U\le V\) are two finite abelian groups of this paired type and \(V/U\) is cyclic, then \(U=V\). At each prime \(\ell\) and \(k\ge0\), the generator ranks of \(\ell^kU_\ell\) and \(\ell^kV_\ell\) are both even. The first is at most the second by inclusion on elements killed by \(\ell\); the second is at most the first plus one by the cyclic quotient. All ranks agree, hence so do the orders of every primary component. Applying this to \(I/R\le J/R\) gives \(I=J\), contradicting \([J:I]=r^2>1\). This proves the theorem.

## Scope and attribution

This argument rules out counterexamples of derived length at most two. The ordinary character orthogonality, Clifford theory, the kernel constraints and the previously treated groups are distinct inputs. The argument above supplies the coset-support characterization and compares the two inertia quotients. We make no priority claim. Passing to a group with nonabelian derived subgroup removes the abelian weight decomposition used in the proof; that case remains open here. Belonogov also settled the alternating groups in 2011. [Original alternating-group result](https://www.mathnet.ru/php/archive.phtml?jrnid=timm&option_lang=eng&paperid=667&wshow=paper)
