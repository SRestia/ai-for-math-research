# A counterexample to Sun’s proposed lower bound for the Pell representation liminf

Let \(P_0=0,\ P_1=1,\ P_{j+2}=2P_{j+1}+P_j\). In the final paragraph of *Mixed sums of primes and other terms*, Zhi-Wei Sun defines
\[
r(n)=\#\{(p,s,t):n=p+P_s+2P_t,\quad p\ \text{prime},\ s,t\ge0\}
\]
and conjectures \(0.6<\liminf_{n\to\infty}r(n)/\log n<1.2\). Here \(\log\) denotes the natural logarithm, and \(r(n)\) counts ordered triples. The separate prize in Remark 1.8 concerns Conjecture 1.7, which asks for an odd-prime representation for every \(n>5\). [Sun, arXiv:0901.3075v3, pp. 4, 9–10](https://arxiv.org/html/0901.3075v3#S3)

**Theorem.**
\[
 \liminf_{n\to\infty}\frac{r(n)}{\log n}<0.482.
\]
The proof gives a fixed arithmetic progression on which \(r(n)/\log n\) has limiting dyadic mean approximately \(0.481261\). The bound permits \(r(n)>0\) for every \(n>5\).

## An arithmetic progression formula

Let \(M\) be fixed, \(a\) any integer, and \(T\ge1\) a period of the Pell sequence modulo \(M\). Define
\[
 A=\#\{(s,t)\in\{0,\ldots,T-1\}^2:\gcd(a-P_s-2P_t,M)=1\},
 \qquad \lambda=1+\sqrt 2.
\]
Then
\[
 \lim_{X\to\infty}
 \frac{M}{X\log X}\sum_{\substack{X<n\le2X\\n\equiv a\bmod M}}r(n)
 =\frac{AM}{T^2\varphi(M)(\log\lambda)^2}.
\]

To see this, write \(L=\lfloor\log X/\log\lambda\rfloor\). From
\(P_j=(\lambda^j-(1-\sqrt 2)^j)/(2\sqrt 2)\), any contributing index is at most \(L+O(1)\). For \(0\le s,t\le L-4\) we have \(w=P_s+2P_t\le X/2\), using \(P_j\le\lambda^j\). If \(a-w\) is invertible modulo \(M\), the prime number theorem in arithmetic progressions counts
\[
 (1+o(1))\frac{X}{\varphi(M)\log X}
\]
primes \(p\equiv a-w\pmod M\) in \((X-w,2X-w]\). The error is uniform because the modulus is fixed, the set of reduced residue classes is finite, and both endpoints belong to \([X/2,2X]\). Explicitly, use \(\pi(y;M,b)=y/(\varphi(M)\log X)+o(X/\log X)\) uniformly throughout that interval. If \(a-w\) is not invertible, every admissible prime divides \(M\), giving \(O_M(1)\) choices per pair. This includes all contributions of \(p=2\) if it is among the modulus primes. [Fixed-modulus prime number theorem](https://link.springer.com/book/10.1007/978-1-4757-5927-3)

There are \(AL^2/T^2+O_{M,T}(L)\) invertible index pairs in the interior square by periodicity. The upper boundary strips have bounded width. They occupy \(O(1)\) rows or columns and contain \(O(L)\) index pairs in total. Each pair contributes at most \(\pi(2X)=O(X/\log X)\) primes. The boundary contribution is \(O(X)\) and the non-invertible pairs contribute \(O_M(L^2)\). Dividing by \(X\log X/M\) proves the limit. Since the number of integers in the progression in \((X,2X]\) is \(X/M+O(1)\) and \(\log n/\log X\to1\) uniformly there, the liminf of \(r(n)/\log n\) over all integers is at most the displayed constant.

## Integer certificate

Take \(T=720\). Each row gives a prime modulus and the residue of \(a\) modulo that prime. Their product is \(M\).

| \(q\) | \(a\bmod q\) | \(q\) | \(a\bmod q\) | \(q\) | \(a\bmod q\) |
|---:|---:|---:|---:|---:|---:|
|2|0|73|16|1153|29|
|3|1|179|12|2281|1142|
|5|0|197|168|2699|232|
|7|3|199|11|5521|29|
|11|3|241|222|6481|5834|
|17|5|269|177|24121|23111|
|19|13|601|188|57601|15332|
|29|28|1009|154|238321|63468|
|31|29| | |629819|602381|
|41|5| | |662401|0|
|59|53| | | | |

The recurrence modulo \(M\) returns \((P_{720},P_{721})\equiv(0,1)\). Among the \(720^2=518400\) ordered pairs exactly \(A=30850\) give a residue coprime to \(M\). The standard-library certificate independently reconstructs \(a\) by the Chinese remainder theorem, checks each prime by trial division, computes the full period, and takes the gcd of each difference with \(M\). [Exact certificate](verify_pell_liminf.py)

For a rational end check put \(u=41421/100000\). Then \((1+u)^2<2\). Since \(\log\lambda=2\operatorname{atanh}(\sqrt 2-1)\), its positive power series gives the strict lower bound
\[
 L_0=2\left(u+\frac{u^3}3+\frac{u^5}5+\frac{u^7}7+\frac{u^9}9\right)<\log\lambda .
\]
Substituting the certified \(M,\varphi(M),A,T\) gives \(AM/(T^2\varphi(M)L_0^2)<482/1000\) by integer arithmetic. This proves the theorem and contradicts the proposed lower endpoint \(3/5\). Computing the Pell numbers or testing primes for any particular large \(n\) is unnecessary.
