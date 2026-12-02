# Exact distinguished multiplicities in the Stern recurrence matrices

On homogeneous polynomials of degree $d$ in $x,y$, the Stern operator is

$$
 (\Phi f)(x,y)=f(x+y,y)+f(x,x+y).
$$

Write $Jf(x,y)=f(y,x)$. The symmetric quotient used by Richard Stanley identifies with the $J=+1$ subspace over the reals. Stanley conjectured exact algebraic multiplicities at $0$ in odd degree and at $\pm1$ in even degree, together with additional simplicity assertions. Theorem 2 of David Speyer's paper proves diagonalizability and lower bounds, and records computational equality through degree 100. The formulas below establish equality for those distinguished multiplicities. Simplicity at the other eigenvalues and exact minimal recurrence orders are separate questions. [Stanley's original paper](https://arxiv.org/abs/1901.04647) · [Speyer's Theorem 2](https://cs.uwaterloo.ca/journals/JIS/VOL25/Speyer/speyer5.pdf)

## Even degree

Let $d=2s>0$, $X=\operatorname{Sym}^{2s}\mathbb R^2$, and $X_\delta=\ker(J-\delta I)$ for $\delta=\pm1$. The operator $\Phi$ has the spectrum of the restriction of the symmetrized Boolean zeta matrix to symmetric tensors, including the split by $J$. For example, identifying symmetric tensors with monomials gives the sum of the two shear substitutions, with the choice of transpose interchanging the two summands. Give this space the positive inner product induced from the tensor power. Use $S,R,P$ from the [Boolean eigenspace proof](README.md). The identities $JSJ=-S$, $JRJ=R^{-1}$ in dimension two imply that both $S$ and $P$ preserve $X_\delta$ in even degree.

The joint fixed space of $S,R$ on $X$ is zero. Indeed a homogeneous binary form fixed by both integer shears is fixed by their real one-parameter groups, since each substitution is polynomial in the parameter. The resulting equations $y\partial_x f=x\partial_y f=0$ force $f$ constant. There is likewise no nonzero $R$-fixed, $S$-anti-invariant vector, since $U=SR$ is unipotent. Thus the compression of $PS$ to $\operatorname{im}P$ in each $X_\delta$ has only eigenvalues $\kappa$ with $|\kappa|>1$, by the projection calculation in the linked proof.

Put $N_\delta=\dim X_\delta$, $r_\delta=\operatorname{tr}_{X_\delta}P$, and $T_\delta=\operatorname{tr}_{X_\delta}S$. Each eigenvalue $\kappa$ of the compression gives two eigenvalues of $\Phi$ whose sum is $3\kappa$. As $3\operatorname{tr}_{X_\delta}(PS)=\operatorname{tr}_{X_\delta}\Phi+T_\delta$, dimension and trace yield

$$
 m_{\delta,+1}=\frac{N_\delta-2r_\delta-T_\delta}{2},\qquad
 m_{\delta,-1}=\frac{N_\delta-2r_\delta+T_\delta}{2}.
$$

The elementary character evaluations are

$$
 N_\delta=(2s+1+\delta)/2,\qquad
 r_\delta=\lfloor s/3\rfloor+(1+\delta)/2,\qquad
 T_\delta=((-1)^s+\delta)/2 .
$$

For $N_\delta$ use the monomial basis and reversal. The two eigenvalues of the original $R$ are $\exp(\pm i\pi/3)$, so its fixed space in degree $2s$ has dimension $2\lfloor s/3\rfloor+1$. Each of $J,JR,JR^2$ is a real reflection on the original two-dimensional space, hence has trace 1 in even symmetric degree. This gives $\operatorname{tr}(JP)=1$. Finally $S$ has eigenvalues $\pm i$ and $JS$ is a reflection, giving $T_\delta$.

For $\delta=+1$ this gives Stanley's two periodic formulas. For example,

$$
 m_{+,+1}=\frac{s-1-2\lfloor s/3\rfloor-\mathbf1_{2\mid s}}{2},
 \qquad
 m_{+,-1}=\frac{s-1-2\lfloor s/3\rfloor+\mathbf1_{2\mid s}}{2}.
$$

Thus $m_{+,-1}$ in degree $2s$ equals $m_{+,+1}$ in degree $2s+6$. Adding the formulas for both signs of $\delta$ also makes the full-space bounds in Speyer's Theorem 2 equalities.

## Odd degree

Let $d=2s-1>0$. The operator $\Phi=-S(R+R^2)$ has kernel $\ker(R+I)$. Consequently the whole nullity counts the integers $0\le a\le 2s-1$ with $2s-1-2a\equiv3\pmod 6$. Reversal $J$ preserves this kernel, and

$$
 \operatorname{tr}\left(J\,\frac{I-R+R^2}{3}\right)=0
$$

since each of the three reflections has trace zero in odd symmetric degree. Each $J$ sector therefore contributes half the nullity. Explicitly this half equals $\lfloor(s+1)/3\rfloor$, as seen by counting $a\equiv s-2\pmod 3$ in the displayed range. This gives Stanley's formula in the symmetric quotient and the full-space and symmetric-quotient equalities in the odd part of Speyer's theorem.

## The eigenvalue one in odd degree

Stanley also conjectured that $1$ does not occur on the symmetric quotient in odd degree. In fact the entire $1$-eigenspace before quotienting is one-dimensional, spanned by $x^d-y^d$. The symmetric-sector exclusion is also verified in [Lean](Stern.lean), using central oddness and polynomiality in each horizontal slice.

Take an eigenform $f$ of eigenvalue $1$ with $f(y,x)=\delta f(x,y)$. Put $c=a+b$. The eigenvalue equation at $(a,b)$ and $(c,-b)$ gives

$$
 f(a,b)=f(c,b)+f(a,c),\qquad
 f(c,-b)=f(a,-b)+\delta f(a,c).
$$

Consequently $g(a,b)=f(a,-b)+\delta f(a,b)$ satisfies $g(a+b,b)=g(a,b)$. Setting $b=1$ gives a periodic polynomial, hence a constant. Homogeneity gives $g(a,b)=Cb^d$. For $\delta=+1$, $g$ contains just the even powers of $b$, whereas $d$ is odd. Thus $C=0$, so $f$ has only odd powers of $b$. Symmetry would then force only odd powers of $a$ as well, which is impossible in odd total degree. For $\delta=-1$, the same identity shows that all odd powers of $b$ except possibly the top monomial $b^d$ vanish. Antisymmetry removes all even powers except the $a^d$ term. Direct substitution verifies that $a^d-b^d$ is a $1$-eigenvector.

By the two-row Schur–Weyl decomposition, the multiplicity of the symmetric power of degree $n-2j$ inside $(\mathbb R^2)^{\otimes n}$ under determinant-one matrices is $\binom nj-\binom n{j-1}$. Thus for odd $n$ the algebraic multiplicity of $1$ in the full Boolean matrix is $\binom n{(n-1)/2}$ by summation. The other simple-root assertions in Stanley's conjecture remain open here.

The same argument excludes $-1$ in both reversal sectors of every odd symmetric degree and hence in the full odd tensor power. Indeed for a general eigenvalue $\lambda$ the two substitutions give

$$
 \lambda f(c,-b)+\delta f(c,b)=f(a,-b)+\delta\lambda f(a,b).
$$

At $\lambda=-1$ this makes $h(a,b)=f(a,-b)-\delta f(a,b)$ anti-periodic in $a$ with step $b$. The polynomial $h(a,1)$ must vanish, hence so does $h$ by homogeneity. Every surviving monomial of $f$ would have exponent of $b$ of a fixed parity, and by reversal so would its exponent of $a$. Odd total degree rules this out.

Bonanno, Graffi and Isola already identify the eigenform $x^d-y^d$ and discuss the period functions for the modular group in Remark 4.6. Their equation (4.4) gives the same symmetric-power matrix as the Stern operator. [Original paper, §4](https://arxiv.org/abs/0708.0686)

## The root one in the power-sum recurrence

Stanley observes separately in §3 that $x-1$ appears to be absent from the least recurrence polynomial for $u_{2s}(n)$ even when $+1$ is an eigenvalue. This follows for every $s>0$. For a symmetric eigenform with $\lambda=1$, the polynomial identity already proved reads $f(a,-b)+f(a,b)=Cb^{2s}$. The coefficient of $a^{2s}$ forces $f(1,0)=0$; symmetry gives $f(0,1)=0$ too.

To see why these evaluations govern the recurrence, extend the coefficients of $\prod_{j=0}^{n-1}(1+x^{2^j}+x^{2^{j+1}})$ by zero in both directions and write them in order as $c_k(n)$. Passing from row $n$ to $n+1$ inserts each adjacent sum between its two entries, up to a common shift of indices. Thus $L_n(f)=\sum_k f(c_k(n),c_{k+1}(n))$ satisfies $L_{n+1}(f)=L_n(\Phi f)$. The initial row has a single 1, giving $L_0(f)=f(1,0)+f(0,1)$. For the symmetric form $f_0=(x^{2s}+y^{2s})/2$, the row power sum is $u_{2s}(n)=L_0(\Phi^n f_0)$. Since $\Phi$ is diagonalizable and $L_0$ kills its entire symmetric $1$-eigenspace, the minimal recurrence polynomial of this sequence is prime to $x-1$. By [Stanley's equation (7)](https://arxiv.org/abs/1901.04647), the recurrence polynomial of his other power sum $v_{2s}$ is consequently $(x-1)$ times that of $u_{2s}$.
