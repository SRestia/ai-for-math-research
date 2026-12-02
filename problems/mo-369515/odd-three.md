# Restrictions on extra eigenvalues at three in odd degree

Let $T_d$ be the Stern operator on homogeneous binary forms of odd degree $d$, defined by $T_df(x,y)=f(x+y,y)+f(x,x+y)$. Let $Jf(x,y)=f(y,x)$. Write $\delta=\pm1$ for the reversal sign. Then

1. Any odd integer eigenvalue $\lambda$ in the $\delta$ sector satisfies $\lambda\equiv-\delta\pmod4$.
2. The eigenvalue $3$ is absent on all degrees $d\equiv3\pmod4$.

The independent [finite-orbit congruences](odd-three-jets.md) restrict a possible extra degree to $1,6,19,24$ modulo $27$. Modulo $25$, they exclude $2,4,7,9,14,16,19,21,24$. Together with the restriction modulo $4$, the surviving degrees have natural density $16/675$ among all positive integers.

In degree one, $x+y$ has eigenvalue $3$. These conclusions leave only symmetric forms of degree $d\equiv1\pmod4$, $d\ge5$, as possible sources of additional $3$-eigenvectors in the Boolean matrix. [Marczinzik, Question 3](https://mathoverflow.net/questions/369515/factorisation-of-a-polynomial-from-the-boolean-algebra)

For an explicit Catalan-sized independent set in the tensor power $n=2k-1$, take a noncrossing perfect matching of $1,\ldots,2k$. Remove the last vertex and its arc, leaving one unmatched slot. Insert $e_0+e_1$ in that slot and the alternating two-tensor in each remaining pair. Each shear fixes the alternating tensors, and $(U+L)(e_0+e_1)=3(e_0+e_1)$ in the unmatched slot. The least bit word of each tensor is the Dyck word of its original matching with the last closing symbol deleted. These words are distinct, so the vectors are independent and give the predicted lower bound $C_k$ without a representation-theoretic dimension formula.

## Reversal and translation

Any odd integral eigenvalue with a real eigenvector in a given reversal sector has a primitive integral eigenform $f$ there: the defining matrices have rational entries. Write $f(t,1)=E(t)+O(t)$ for its even- and odd-degree monomials. The eigenvalue equation at $(a,b)$ and $(a+b,-b)$ implies, for $c=a+b$,

$$
 \lambda f(c,-b)+\delta f(c,b)=f(a,-b)+\delta\lambda f(a,b).
$$

Since $d$ is odd, $f(t,-1)=-f(-t,1)$. For $\delta=+1$ this gives

$$
 (\lambda-1)\bigl[E(t+1)+E(t)\bigr]
 =(\lambda+1)\bigl[O(t+1)-O(t)\bigr],
$$

and for $\delta=-1$ it gives

$$
 (\lambda+1)\bigl[E(t+1)-E(t)\bigr]
 =(\lambda-1)\bigl[O(t+1)+O(t)\bigr].
$$

If $\delta=+$ and $\lambda\equiv1\pmod4$, or $\delta=-$ and $\lambda\equiv3\pmod4$, divide the respective identity by 2 and reduce modulo 2. In either case $O(t+1)=O(t)$. Over $\mathbb F_2$ write $O(t)=t h(t)^2$. Differentiation shows that $h(t+1)^2=h(t)^2$. Substituting back then gives $h=0$. The odd coefficients of $f$ are all even, and reversal forces the even coefficients to be even as well, since $d$ is odd. This contradicts primitivity and proves the first claim.

## The remaining reversal sector when the degree is three modulo four

Suppose $\lambda=3,\delta=+1$ and write $d=2k+1$. The integral identity reduces to

$$
 E(t+1)+E(t)=2\bigl[O(t+1)-O(t)\bigr].
$$

Over $\mathbb F_2$ put $E(t)=g(t)^2$, $O(t)=t h(t)^2$. Reversal gives $h(t)=t^k g(1/t)$, and reduction of the integral equation gives $g(t+1)=g(t)$. Now differentiate the *integral* equation and divide by 2 before reducing. Since the reduction of $E'/2$ is $t g'(t)^2$, and $g'(t+1)=g'(t)$, the left side reduces to $g'(t)^2$. The right side becomes $h(t+1)^2+h(t)^2$. Therefore $h(t+1)+h(t)=g'(t)$.

Homogenize $g$ to degree $k$ in variables $x,y$ and retain its name. Write $Ug(x,y)=g(x+y,y)$. The last two identities become

$$
 Ug=g,\qquad (1+U)Jg=y\,\partial_xg .
$$

In characteristic two the substitutions obey $U^2=J^2=1$ and $UJU=JUJ$. For $k$ odd, each degree-$k$ form has a unique expression $g=xA^2+yB^2$, since the two exponents of each monomial have opposite parity. The first equation gives $UA=A$ and $UB=B+A$. Substituting $Jg=x(JB)^2+y(JA)^2$ in the second gives $UJB=JB$ and $(1+U)JA=A+JB$. In particular $JUJB=B$. Substitute $A=B+UB$ into the last relation. Using $UJB=JB$ and $UJUB=JUJB=B$ gives $JUB+JB=UB$. Applying $J$ gives $UB+B=JUB$, so $JB=B$. Thus $UB=B$, $A=0$, and the last relation forces $B=0$. This gives $g=h=0$, again contradicting primitivity. This covers both reversal sectors in every degree $d\equiv3\pmod4$.
