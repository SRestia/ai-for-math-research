# Mirror symmetry of nonnegative Motzkin paths

In Elizalde's Problem 8.4, the ordinary Motzkin paths must stay nonnegative. Let $S_N$ count the complete steps in the left half that coincide with their reflected partners in a path of total length $N$. For $N=2n+e$, $e\in\{0,1\}$, the central unpaired step is excluded. We give a generating function as an explicit sum over marked steps and determine the limiting distribution and every fixed moment. [Original problem, §8](https://arxiv.org/html/2002.12874#S8) · [Grand Motzkin case](grand-motzkin.md)

## Exact series for both parities

Let $T_j(k)=[y^k](1+y+y^{-1})^j$, $C_j(a,b)=T_j(b-a)-T_j(b+a+2)$ for $a,b\ge0$. Reflection at $-1$ shows that $C_j(a,b)$ counts nonnegative paths from $a$ to $b$. Horizontal steps are preserved by reflection. For $h,k\ge0$, define the explicit series
$$
 K_{hk}(z)=\sum_{j\ge0}C_j(h,k)^2 z^j,\qquad
 Q^e_h(z)=\sum_{j\ge0} C_{2j+e}(h,h)z^j .
$$
For a list of $r$ marked edges write $b_0=0$. The generating function in the half-length parameter $z$ for parity $e$ is
$$
 G_e(s,z)= Q^e_0(z)+
 \sum_{r\ge1}[(s-1)z]^r
 \sum_{\substack{a_j,b_j\ge0,\ |a_j-b_j|\le1\\1\le j\le r}}
 \left(\prod_{j=1}^r K_{b_{j-1},a_j}(z)\right)Q^e_{b_r}(z).
 \tag{1}
$$
In total-length notation the answer is $G_0(s,x^2)+xG_1(s,x^2)$. Each coefficient of (1) requires only $r\le n$ and heights at most $n$. The kernels use only central and shifted trinomial coefficients. This expression is a marked-step expansion. A finite-order differential equation for the full ordinary Motzkin series has not been obtained here.

To prove (1), fold the two halves. Select $r$ of the symmetric steps, as prescribed by expanding $s^{S_N}$ in powers of $s-1$. Before a selected step from $a_j$ to $b_j$, the two paths independently cross an unmarked gap from their previous common height $b_{j-1}$ to $a_j$, which gives $K$. In the final gap of length $l$, reversing the second half and inserting the possible central step gives a path of length $2l+e$ back to $b_r$, counted by $C_{2l+e}(b_r,b_r)$. This argument allows additional common edges anywhere in a gap. Summing over the selections proves the formula.

## Limit law and nonalgebraicity

For a uniform Motzkin path, as $N$ tends to infinity through either parity,
$$
 \frac{S_N}{\sqrt N}\ \Longrightarrow\ \frac{\chi_3}{\sqrt{24}},
 \qquad
 \frac{\mathbb E S_N}{\sqrt N}\longrightarrow\frac1{\sqrt{3\pi}},
 \qquad
 \frac{\mathbb E S_N^2}{N}\longrightarrow\frac18 .
$$
Here $\chi_3$ is the norm of three independent standard normals. All fixed moments converge, and the total-length generating function is transcendental over $\mathbb Q(s,x)$.

We provide the details of the change in lattice and local-time constants from [the two-walk Brownian proof](distribution.md). Under the unconditioned law the folded coordinates are independent Motzkin walks with the three increments equiprobable. Let $P_j=3^{-j}C_j$ be the killed transition kernel, let $\sigma^2=2/3$ denote the variance of one walk, and set $D=H^1-H^2$. Write $V$ for the number of equal-height starting times $0,\ldots,n-1$. For either parity, the reference law on a fixed interior window $[i,j]$ starts the independent walks at heights with probability $P_i(0,h)/\sum_bP_i(0,b)$, then runs unrestricted steps. The density of the desired window law is
$$
 \frac{(\sum_b P_i(0,b))^2}{P_{2n+e}(0,0)}
 \mathbf1_{\{\text{both stay nonnegative}\}}\,
 P_{2(n-j)+e}(H^1_j,H^2_j).
$$
The additional factor of three from the possible middle step in odd length cancels between numerator and denominator.

Here are the estimates needed for this change of law. Uniformly in $m,h$,
$$
 P_m(0,h)\le C\frac{h+1}{(m+1)^{3/2}}e^{-c h^2/(m+1)},\quad
 P_m(h,h)\le\frac C{\sqrt{m+1}}\min\left(1,\frac{(h+1)^2}{m+1}\right).
$$
Conditioning on the binomial number of nonhorizontal steps reduces both to the reflected simple-walk bounds in [the marked-vertex estimate](symmetry.md). When fewer than $m/3$ steps move, their total probability is exponentially small in $m$, and $h\le m$ for the entrance kernel. On aperiodic diffusive scaling $h/(\sigma\sqrt n)$, reflection gives the same killed Brownian kernel and the same Rayleigh entrance density as for the simple walk. For the interior kernel use the lattice local central limit theorem on the difference of the free transition counts. For the entrance law, condition on the number of nonhorizontal steps: its ratio to $m$ converges exponentially fast outside fixed neighborhoods of $2/3$, and each parity has probability $1/2+o(1)$. The simple-walk ballot formula then yields the Gaussian entrance density with variance $\sigma^2$, uniformly on compact rescaled heights. The same conditioning gives $\sum_hP_m(0,h)\asymp(m+1)^{-1/2}$, $P_m(0,0)\asymp(m+1)^{-3/2}$, and their asymptotics with positive constants. The bounded window densities therefore converge to the two positive Brownian motions joined at a common endpoint, as in the cited proof.

The difference walk has span one, characteristic function $\phi(t)=(1+2\cos t)^2/9$, and variance $\tau^2=4/3$. Its potential kernel is
$$
 a(j)=\int_{-\pi}^{\pi}\frac{1-\cos(jt)}{1-\phi(t)}\frac{dt}{2\pi}
 =\frac34 |j|+\frac{\sqrt3}{4}\left(1-(\sqrt3-2)^{|j|}\right).
$$
This follows by decomposing $1/(1-\phi)=\tfrac34[(1-\cos t)^{-1}+(2+\cos t)^{-1}]$, or by direct substitution. If $P$ denotes the unrestricted difference transition then $Pa-a=\mathbf1_{\{0\}}$. Hence on a reference window the visit count is the increment of $a(D)$ minus the martingale with increments $a(D_{k+1})-Pa(D_k)$. Replacing each martingale increment by $\tfrac34\operatorname{sgn}(D_k)\Delta D_k$ incurs conditional second moment $O(\rho^{|D_k|})$ for some $\rho<1$, since the walk jumps by at most 2. The differences of increments are centered. Fourier inversion gives $\sup_d\Pr(D_m=d)\le C/\sqrt{m+1}$, so the squared $L^2$ error summed over a window of length $n$ is $O(\sqrt n)$. The endpoint difference between $a(D)$ and $\tfrac34|D|$ is bounded. Smoothing the sign in the remaining stochastic integral and applying the bounded-jump invariance principle gives Tanaka's formula, exactly as for the simple-walk reference law. Specifically, occupation of the scaled band $[-\eta,\eta]$ contributes $O(\eta+n^{-1/2})$ to the squared error after normalization. The conditional densities above carry this joint convergence, including the visit count, to every fixed interior window.

Consequently $V/\sqrt n$ converges on interior windows to $(3\tau/4)L^0(B)=(\sqrt3/2)L^0(B)$, where $B$ is the difference of the two variance-one limiting coordinates divided by $\sqrt2$. At an equality event the conditional reference probability of a common step is $1/3$. Therefore $S-V/3$ on a window is a martingale with second moment bounded by its expected number of equality events, $O(\sqrt n)$. Its contribution after division by $\sqrt n$ tends to zero on the same fixed windows.

For completeness the discarded ends admit the same bounds at every moment order. On a reference interval of length $m$ with arbitrary initial heights the $q$-th moment of the number of visits is $O_q(m^{q/2})$, by ordering visits and applying the difference heat-kernel bound to each gap. On an early window $[m,2m]$, $m\le n/4$, the conditioning density has bounded $L^2$ norm: symmetry and Cauchy–Schwarz bound the suffix kernel by $C(h+1)(k+1)n^{-3/2}$ using the displayed diagonal bound (for odd suffix length, split it into lengths differing by one). Each reference terminal height has fourth moment $O(m^2)$. On $[n-2m,n-m]$ the density is $O(\sqrt{n/m})$, while the initial difference has largest atom $O(n^{-1/2})$ by the entrance bound. For the first ordered visit sum this costs $O(m/\sqrt n)$ and each further gap costs $O(\sqrt m)$. Thus in either conditioned window $\|V_I\|_q=O_q(\sqrt m)$. Dyadic summation bounds the two discarded ends of length $\eta n$ by $O_q(\sqrt{\eta n}+1)$, and gives $\|V\|_q=O_q(\sqrt n)$. These bounds also apply to $S\le V$. They justify passing to the whole interval and to all moments.

The Brownian local time $L^0(B)$ under this folded positive bridge law has the $\chi_3$ distribution by the explicit antisymmetric Robin-kernel calculation in [the Brownian proof](distribution.md). Since $N/n\to2$, the resulting scale for $S/\sqrt N$ is $(\sqrt3/2)/(3\sqrt2)=1/\sqrt{24}$. Finally the number of length-$N$ Motzkin paths is asymptotic to $c\,3^N N^{-3/2}$ with $c>0$, by the same return asymptotic. The derivative in $s$ of the total-length series at $s=1$ therefore grows as a positive constant times $\log(1/(1-3x))$. This singularity excludes algebraicity by the derivative and specialization argument in [the Dyck proof](symmetry.md).
