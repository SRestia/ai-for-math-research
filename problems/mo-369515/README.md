# The Catalan eigenspace of the symmetrized Boolean zeta matrix

Let $C_n(A,B)=[A\subseteq B]$ on subsets of an $n$-element set and put $M_n=C_n+C_n^T$. For $n=2k\ge2$, the algebraic multiplicity of $2$ in $M_n$ equals the Catalan number

$$
 C_k^\mathrm{Cat}=\binom{2k}{k}-\binom{2k}{k-1}.
$$

Its eigenspace has a basis indexed by noncrossing perfect matchings of the $2k$ tensor slots. This answers Question 2 of [Marczinzik's 2020 question](https://mathoverflow.net/questions/369515/factorisation-of-a-polynomial-from-the-boolean-algebra) and its even case in [his 2021 question](https://mathoverflow.net/questions/400865/kernel-of-a-matrix-and-the-catalan-numbers). Richard Stanley identified the symmetric-group decomposition in 2020 and proposed the rectangular Specht module in 2021, assuming the dimension conjecture. Roland Bacher suggested the Temperley–Lieb connection. The proof below supplies the converse that excludes all additional $2$-eigenvectors.

## An oblique projection

Use the bitstring orthonormal basis of $V=(\mathbb R^2)^{\otimes n}$. Write

$$
 U=\begin{pmatrix}1&1\\0&1\end{pmatrix},\quad L=U^T,\quad
 S=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\quad
 R=SU=\begin{pmatrix}0&-1\\1&1\end{pmatrix}.
$$

Write the same letters for their tensor powers from here on. The entries of $U$ are the subset indicators, so $M=U+L$. In even tensor degree, $S=S^*=S^{-1}$, $R^3=I$, $U=SR$ and $L=SR^2$. The idempotent $P=(I+R+R^2)/3$ projects onto the fixed space of $R$. Since $M=S(3P-I)$ is self-adjoint, $P^*=SPS$.

Suppose $Mv=2v$, and set $u=Pv$. The relation $(I+2S)v=3u$ gives $v=(2S-I)u$, hence $PSu=u$. In particular $PP^*u=(PS)^2u=u$. It follows that

$$
 \|P^*u\|^2=\langle PP^*u,u\rangle=\|u\|^2,
 \qquad \langle P^*u,u\rangle=\langle u,Pu\rangle=\|u\|^2.
$$

Thus $P^*u=u$. But $P^*u=SPSu=Su$, so $Su=u$, $v=u$, and $Rv=v$. Conversely any common fixed vector of $S,R$ is a $2$-eigenvector. This is also exactly the common fixed space of $U,L$: the forward direction follows from $U=SR,L=SR^2$, and the reverse from $M=U+L$.

## The dimension and a basis

In one slot put $e=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$, and let $E$ sum the $n$ single-slot copies of $e$; let $F=E^*$. Since the slot operators commute, $U=\exp E$ and $L=\exp F$. The kernel of $\exp E-I$ equals that of $E$: after factoring out $E$, the remaining polynomial in $E$ has constant coefficient 1 and is invertible by nilpotence. The same holds for $F$.

Let $V_j$ be the span of words with $j$ ones. Direct computation in one slot gives $[E,F]|_{V_j}=(n-2j)I$, since different slots commute. Any vector killed by both $E,F$ lies in $V_k$. For $v\in V_j$,

$$
 \|Fv\|^2-\|Ev\|^2=(n-2j)\|v\|^2.
$$

Thus on $V_k$ the two kernels coincide. On $V_{k-1}$, this identity shows that $F$ is injective, so its adjoint $E:V_k\to V_{k-1}$ is surjective. Rank–nullity gives the displayed Catalan number. Since $M$ is real symmetric, the geometric multiplicity equals the algebraic multiplicity of $x-2$ in its rational characteristic polynomial.

For each noncrossing perfect matching of $1,\dots,2k$, put the alternating tensor $e_0\otimes e_1-e_1\otimes e_0$ on each matched pair, with its slots in increasing order. Each determinant-one shear preserves each such tensor. The least word of its expansion in lexicographic order $0<1$ places a zero at every opening and a one at every closing. These are precisely the Dyck words; the stack pairing recovers the matching. The least words are distinct, proving linear independence. Their number is the dimension just computed.

## Multiplicities at both signs of one

For $n=2k\ge2$, write $N=2^n$, $t=C_k^\mathrm{Cat}$, and $r=(N+2)/3$. The algebraic multiplicities of $-1,+1$ are respectively

$$
 m_-=(N-4)/6,\qquad m_+=(N-4)/6+t .
$$

Every remaining eigenvalue after removing $2,+1,-1$ occurs in a pair $\lambda,2/\lambda$ of equal multiplicities, and $-2$ is absent.

To see this, compress $PS$ to $W=\operatorname{im}P$, and call the restriction $H$. In fact $PS$ is self-adjoint on all of $V$, since $P^*=SPS$, and its range is $W$. For $u\in W$, $H^2u=PP^*u$ and

$$
 \langle H^2u,u\rangle=\|P^*u\|^2\ge\|u\|^2,
$$

by $Pu=u$ and Cauchy–Schwarz. Equality forces $P^*u=u$. For $Hu=\kappa u$ with $\kappa=\pm1$, this yields $Su=\kappa u$. Since $Ru=u$, one would have $Uu=-u$ in the negative case, impossible for unipotent $U$. The positive case consists exactly of the joint fixed vectors already counted.

For $\lambda\ne\pm1$, $Mv=\lambda v$ is equivalent, with $u=Pv$, to

$$
 v=\frac{3(\lambda S-I)}{\lambda^2-1}u,\qquad
 3\lambda H u=(\lambda^2+2)u .
$$

Indeed $3u=(I+\lambda S)v$, and applying $P$ to the inverse expression gives the second identity. Conversely the second identity ensures $Pv=u$. Eigenvalue zero is impossible since $S$ and $3P-I$ are invertible. Each $\kappa$ with $|\kappa|>1$ produces two distinct real roots of $\lambda^2-3\kappa\lambda+2=0$, both different from $\pm1$. The eigenvalue $\kappa=1$ yields $\lambda=2$ among the permitted roots.

Finally $\operatorname{tr}P=(N+2)/3$ by tensor traces of $I,R,R^2$. Since $PS$ is self-adjoint with range $W$, $\operatorname{tr}H=\operatorname{tr}(PS)$. Now $3\operatorname{tr}H=\operatorname{tr}M+\operatorname{tr}S=\operatorname{tr}M$. Comparing dimensions and traces gives $m_++m_-=N-2r+t$ and $m_+-m_-=t$, as claimed.

## Odd degree and the formal platform question

For every layer the characteristic polynomial has at least the proposed number of distinct rational irreducible factors. The proof uses the extremal eigenvalues in the two complementation subspaces. The same tensor operators also give exact distinguished multiplicities in Stanley's Stern matrices. [Uniform lower bound](factor-count.md) · [Stern multiplicities](stern-multiplicities.md)

For odd $n$, $S^2=-I, R^3=-I$, and $M=-S(R+R^2)$. The kernel equals the $-1$-eigenspace of $R$. The projection $(I-R+R^2)/3$ therefore gives zero eigenvalue multiplicity $(2^n-2)/3$. Copies of the standard two-dimensional representation give the conjectured number of independent $3$-eigenvectors, but this leaves open exclusion of $3$ on higher odd symmetric powers.

The [Left to Solve entry](https://lefttosolve.com/p/mo-369515) formalizes the count of distinct irreducible factors over the rationals. That assertion and the odd $3$-eigenvalue conjecture are open in this note. The accompanying [Lean file](Projection.lean) verifies the equivalence $S(3P-I)v=2v$ if and only if $Pv=Sv=v$ under the three abstract projection identities. The dimension and factor calculations above are ordinary mathematical proofs. The [odd-degree restrictions](odd-three.md) exclude extra $3$-eigenvectors on every antisymmetric polynomial block and on every symmetric block of degree three modulo four.

The polynomial transfer operators studied by [Bonanno, Graffi and Isola](https://arxiv.org/abs/0708.0686) involve related Pascal matrices. The zero-divisor graph result in [John D. LaGrange](https://doi.org/10.1080/03081087.2023.2256938) investigates adjacency for disjoint sets of a Boolean ring. Its adjacency relation differs from the symmetrized containment matrix $M_n$.
