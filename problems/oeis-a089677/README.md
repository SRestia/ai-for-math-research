# All columns of Helms's inverse power-sum matrix

Gottfried Helms identified the unsigned second inverse column with A089677 in 2007. His note displays the lower-triangular coefficient matrix in §1.7 on page 5. Page 6 contains references. Section 1.7 gives the initial matrices and does not derive the inverse-column formula. The sequence entry states the identification. The independent argument below gives every signed column for every finite leading block. [Helms, §1.7](https://go.helms-net.de/math/binomial_new/10_1_Erdoes.pdf#page=5) · [OEIS A089677](https://oeis.org/A089677)

Use row and column indices starting at zero. Let $M$ have leading row the coefficients of $1$ and row $m+1$ the coefficients of the polynomial

$$
D_m(x)=\sum_{j=1}^x j^m-(x+1)^m.
$$

The sum here denotes the power-sum polynomial, characterized by agreement at every natural $x$. Its Bernoulli expression is exactly the unscaled one in the platform statement. Write $F_n=n![t^n](2-e^t)^{-1}$ and $b_n=(F_n-(-1)^n)/2$. For any finite leading block with indices $0,\ldots,d$, its inverse matrix is given by

$$
(M^{-1})_{n,0}=F_n,\qquad
(M^{-1})_{n,k}=\binom n{k-1}\,b_{n-k+1}\quad (1\le k\le n+1).
$$

The entries with $k>n+1$ are zero. In particular, $k=n+1$ also gives zero because $b_0=0$.

To prove the formula, regard column $k$ as the moments $L_k(x^n)$ of a linear functional characterized by $L_k(1)=[k=0]$ and $L_k(D_m)=[m+1=k]$. These conditions determine the functional: $D_m$ has degree $m+1$ and leading coefficient $1/(m+1)$. For any $d$, the first $d+1$ row polynomials form a basis of the polynomials of degree at most $d$. Applying the functional to them computes exactly the inverse column in that finite block.

The following identity holds coefficientwise in $\mathbb Q[x][[t]]$:

$$
(1-e^{-t})\sum_{m\ge0}D_m(x)\frac{t^m}{m!}=(2-e^t)e^{xt}-1.
$$

At each natural $x$, sum the finite geometric series $\sum_{j=1}^x e^{jt}$ and subtract $e^{(x+1)t}$. Each coefficient is a polynomial in $x$, so equality on the naturals proves the identity. Apply $L_k$ coefficientwise and set $B_k(t)=\sum_{n\ge0}L_k(x^n)t^n/n!$. For column zero this gives $(2-e^t)B_0=1$. For every $k\ge1$ it gives

$$
(2-e^t) B_k(t)=(1-e^{-t})\,\frac{t^{k-1}}{(k-1)!}.
$$

The constant term of $2-e^t$ is one. Finally $(1-e^{-t})/(2-e^t)=\tfrac12((2-e^t)^{-1}-e^{-t})$. Reading coefficients gives the formulas. For $n>0$ the product $(2-e^t)\sum F_n t^n/n!=1$ gives $F_n=\sum_{j<n}\binom nj F_j\ge1$ by induction from $F_0=1$. Consequently $b_n\ge0$ and the platform's absolute value leaves the second column unchanged.

Claude's handoff supplied a separate proof of the second column by a translation identity and an exact rational check. The all-column derivation above uses the generating function of the rows. No claim of priority is made for the all-column formula.

The full second-column theorem passed the upstream Lean kernel checker. The finite verification uses exact interpolation from integer values and checks both matrix products. [Single-file Lean proof](A089677.lean) · [checks and source history](review.md) · [all-column verifier](verify_columns.py)
