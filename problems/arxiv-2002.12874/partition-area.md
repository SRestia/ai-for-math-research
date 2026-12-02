# Partitions by area and the number of parts equal to their conjugates

For a partition $\lambda$ with conjugate $\lambda'$, let $d_s(\lambda)$ count the indices at which $\lambda_i=\lambda'_i>0$. Elizalde's Problem 8.1 asks for the generating function of this statistic with size measured by area. Below is an explicit multiple $q$-series. Its factors are Gaussian binomial coefficients and reciprocal finite $q$-products. It also gives a single sum for the first moment. [Definitions in §4.2 and Problem 8.1](https://arxiv.org/html/2002.12874#S8) · [Earlier statement of the question](https://www.mat.univie.ac.at/~slc/wpapers/FPSAC2020/33-Elizalde.pdf)

For integers $0\le a\le b$, set
$$
 K(a,b)=\sum_{h=0}^{b-a}q^{2ah+h^2}{b-a\brack h}_q^2,\qquad
 K(a,\infty)=\sum_{h\ge0}\frac{q^{2ah+h^2}}{(q;q)_h^2},
 \qquad L_i=1+q^{2i+1},
$$
where $(q;q)_h=\prod_{j=1}^h(1-q^j)$. Then
$$
\begin{split}
 \sum_\lambda q^{|\lambda|}s^{d_s(\lambda)}
 ={}&K(0,\infty)\\
 &+\sum_{r\ge1}(s-1)^r\!
 \sum_{0\le i_1<\cdots<i_r}
 K(0,i_1)
 \left(\prod_{j=1}^{r-1}L_{i_j}K(i_j+1,i_{j+1})\right)
 \left[L_{i_r}K(i_r+1,\infty)-1\right].
\end{split}                                                     \tag{1}
$$
The final bracket has $q$-valuation $2i_r+1$, so a coefficient through $q^N$ uses only marked levels $0\le i_r\le (N-1)/2$. The total number of matches over all partitions of every size is the coefficient of $s-1$, given by
$$
 \sum_{\lambda}d_s(\lambda)q^{|\lambda|}
    =\sum_{i\ge0}K(0,i)\big[(1+q^{2i+1})K(i+1,\infty)-1\big].
$$
At $s=1$ formula (1) specializes to the ordinary Durfee-square expansion of $\prod_{k\ge1}(1-q^k)^{-1}$.

## Proof

Let $d$ be the side of the Durfee square. Its Frobenius arm and leg sets are $A=\{\lambda_i-i:1\le i\le d\}$ and $B=\{\lambda'_i-i:1\le i\le d\}$. These are arbitrary equicardinal finite subsets of the nonnegative integers, with entries read in decreasing order. Each occurrence of level $k$ in either set has area weight $q^{k+1/2}$, since the diagonal hooks partition the diagram into sizes $1+a_i+b_i$.

Scan the levels $k=0,1,\ldots$, and write $D_k=|A\cap[0,k)|-|B\cap[0,k)|$. A marked equality arises in exactly one of the two cases below.

* Both $A,B$ contain $k$ and $D_k=0$. This is an equality in a row $i\le d$, as the two copies of $k$ have the same rank in their ordered sets.
* Neither set contains $k$, $D_k=0$, and a larger level is occupied. This is an equality in a row $i>d$.

For the second assertion consider the strictly decreasing sequence of shifted row lengths $\lambda_i-i$, with zero parts appended to $\lambda$. Its nonnegative terms form $A$, and it contains $-k-1$ exactly when $k\notin B$. Indeed for a column $j\le d$, with height $b=\lambda'_j$, the value $j-b-1$ lies strictly between the shifted row lengths at $b$ and $b+1$. These exclusions account for all $d$ missing negative integers, since the shifted sequence agrees with $-i$ in the tail. The analogous statement for $\lambda'$ exchanges $A,B$. A common negative value $-k-1$ has equal rank in the two sequences exactly when the two counts below $k$ agree. Its row index in $\lambda$ is $d+k+1-|B\cap[0,k]|$, so the unshifted row length is $|B\cap(k,\infty)|$. This is positive precisely under the stated last condition, since the remaining cardinalities on both sides agree.

Expand $s^{d_s}=(1+(s-1))^{d_s}$ by choosing distinct equalities to mark. On an unmarked interval of levels $[a,b)$ between consecutive marks, $D$ must start and finish at zero. The two sets select the same number $h$ of levels there, independently otherwise. One $h$-subset of that interval has weight sum $q^{ah+h^2/2}{b-a\brack h}_q$ by the finite $q$-binomial theorem. Squaring and summing gives $K(a,b)$. Sending $b$ to infinity gives the stated infinite-interval factor coefficientwise.

At a marked level $i$, the choices of two equal presences are $00,11$, with respective weights $1,q^{2i+1}$. At the last mark the choice $00$ with both suffixes empty must be excluded, producing $L_iK(i+1,\infty)-1$. All earlier marked absences then have an occupied level above them. Multiplication over the intervening intervals proves (1).
