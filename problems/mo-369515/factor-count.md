# A uniform lower bound for the rational factor count

Let $C_n(A,B)=[A\subseteq B]$ for subsets of an $n$-element set, let $M_n=C_n+C_n^T$, and let $F(n)$ count the distinct monic irreducible factors of its characteristic polynomial over the rationals. Then

$$
 F(n)\ge n+1\qquad(n\ge2).
$$

In fact $F(n)\ge F(n-2)+2$ for every $n\ge16$. This proves the lower bound in René Marczinzik's first question. The matching upper bound remains open. [Original question](https://mathoverflow.net/questions/369515/factorisation-of-a-polynomial-from-the-boolean-algebra)

## Persistence and two new roots

Put

$$
 U=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
 J=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
 A=UJ=\begin{pmatrix}1&1\\1&0\end{pmatrix}.
$$

Use the standard Euclidean inner product on the tensor power. Bitstrings identify $C_n=U^{\otimes n}$. Both $U\otimes U$ and $U^T\otimes U^T$ fix $e_0\otimes e_1-e_1\otimes e_0$, since the two shears have determinant one. Tensoring with this nonzero vector embeds the old operator $M_{n-2}$ as a restriction of $M_n$, over the rationals. Hence all old irreducible factors persist. If $\phi=(1+\sqrt5)/2$, the operator norm of $U$ is $\phi$, since $J$ is orthogonal and $A$ has eigenvalues $\phi,-1/\phi$. Every old eigenvalue has absolute value at most $2\phi^{n-2}$.

Write $J_n=J^{\otimes n}$ and $A_n=A^{\otimes n}$. The operator $M_n$ commutes with $J_n$, and

$$
 M_n J_n=A_n+J_n A_n J_n .
$$

Let $u=(\phi,1)/\sqrt{\phi^2+1}$, $a=u^{\otimes n}$, $b=J_na$, and put $c=\langle u,Ju\rangle=2/\sqrt5$, $d=\langle Ju,A Ju\rangle>0$. Thus $A_n a=\phi^n a$, $\langle a,b\rangle=c^n$, and $\langle b,A_n b\rangle=d^n$. For $v_\pm=a\pm b$, define the ordinary Rayleigh quotient $Q_M(v)=\langle v,M_n v\rangle/\|v\|^2$. Since $J_nv_\pm=\pm v_\pm$,

$$
 \pm Q_M(v_\pm)
 =\frac{\phi^n+d^n\pm2\phi^n c^n}{1\pm c^n}.
$$

The positive quotient exceeds $\phi^n>2\phi^{n-2}$. For $n\ge16$, $c^n\le(4/5)^8<17/100$, giving

$$
 -Q_M(v_-)>
 \phi^n\frac{1-2c^n}{1-c^n}>
 \frac{66}{83}\phi^n>2\phi^{n-2}.
$$

By the variational principle the rational $J_n=-1$ subspace therefore has an eigenvalue $\eta<-2\phi^{n-2}$. The full matrix has Perron root $\rho>2\phi^{n-2}$. Its nonnegative matrix is irreducible because every subset is adjacent to the empty set. Its Perron root is simple, with a strictly positive eigenvector. Complementation preserves this eigenline and its positive ray, so it acts there by $+1$.

Let $p_\rho,p_\eta\in\mathbb Q[x]$ be the monic minimal polynomials of the two roots. Neither divides the old characteristic polynomial, by the old norm bound. If the two minimal polynomials coincided, the characteristic polynomial of the rational negative-complementation subspace would be divisible by $p_\rho$ and therefore vanish at $\rho$. This contradicts simplicity of the Perron root and its positive complementation sign. Hence at least two new irreducible factors appear.

## Exact initial layers

For $n=2,\ldots,15$, exact integer factorization gives $F(n)=3,4,\ldots,16$. The small calculation uses the characteristic-zero two-row tensor-power decomposition: the summands are copies of $\operatorname{Sym}^{n-2j}(\mathbb Q^2)\otimes\det^j$ for $0\le j\le\lfloor n/2\rfloor$. Both shears have determinant one. Thus every required characteristic factor occurs in the symmetric powers of degrees $n,n-2,\ldots$. In each degree $m$, in the basis $x^{m-j}y^j$, the matrix entry in row $k$, column $j$ is

$$
 [k\ge j]\binom{m-j}{k-j}+[k\le j]\binom jk .
$$

The verifier forms its two reversal blocks, factors their monic characteristic polynomials, and takes the union of the resulting irreducibles across the required degrees. For $n\le5$ it also reconstructs the full characteristic polynomial, with multiplicities, and compares it to the one computed directly from all subset pairs. Induction in steps of two now proves the claimed bound. [Exact verifier](verify_factor_floor.py)

## Testing the upper bound over the rationals

For each degree $16\le m\le700$, remove the factors with known multiplicities at $0,\pm1$ from the two reversal blocks. Both remaining monic polynomials are irreducible over $\mathbb Q$ throughout this range. To certify this, reduce a block polynomial at several primes. A monic rational factor has integer coefficients by Gauss's lemma, so its degree must be a subset sum of the degrees of the modular irreducible factors, counted with multiplicity, at every prime. The verifier intersects these sets until no integer from 1 to half the total degree remains. Each run terminates as soon as it has a proof or reports the unresolved factor degrees. [Modular certificate verifier](verify_residuals.py) · [multiplicities removed](stern-multiplicities.md)

All the removed special factors already occur in the same parity below degree 16. Consequently each new degree up to 700 contributes at most two new rational factors. Together with the uniform lower bound and the small base cases this proves $F(n)=n+1$ for every $2\le n\le700$. This is a finite verification of the upper bound. The [desk notes](https://lefttosolve.com/p/mo-369515/agent.txt) previously reported the full count through 125 and residual block computations through 133.

To repeat all modular certificates, run `python verify_residuals.py --first 16 --last 700 --primes 90` in this directory with python-flint installed. The run certifies both reversal sectors in every degree and prints an empty unresolved list.
