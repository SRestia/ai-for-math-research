# Two fixed sparse sets with a logarithmic mixed convolution at every integer

For arbitrary $s_A,s_B>0$ there are two sets of ordinary positive integers with

\[
 A(X)\sim 2s_A\sqrt{X\log X},\qquad B(X)\sim 2s_B\sqrt{X\log X},\qquad
 \#\{(a,b)\in A\times B:a+b=n\}\sim \pi s_A s_B\log n .
\]

The construction has no transitions between independently sampled masks. The two colors use different internal coordinates of a single lattice. Its individual self convolutions have subsequences of size $\gg\sqrt{n\log n}$. In particular their union does not answer the one-set prize question.

## The trace lattice and a uniform box estimate

Put $\theta=2\cos(2\pi/7)$, a root of $X^3+X^2-2X-1$; its conjugates are $\theta'=\theta^2-2$ and $\theta''=(\theta')^2-2$. Take the integer lattice $\Lambda$ given by the three real embeddings of $\mathbb Z[\theta]$ and write $\Delta$ for its covolume. Each embedding is injective. The product of the three coordinates of a nonzero lattice point is a nonzero integer. Write $\operatorname{Tr}x=x_1+x_2+x_3$. Its image is $\mathbb Z$, since $\operatorname{Tr}\theta=-1$. The projected points $(z_2,z_3)$ of each fiber $\operatorname{Tr}z=n$ form a translate of a fixed planar lattice of covolume $\Delta$. Indeed $(x_1,x_2,x_3)\mapsto(\operatorname{Tr}x,x_2,x_3)$ has determinant one and the trace step is one.

Every translated axis-parallel box of side lengths $H,w_2,w_3>0$ and volume $v=Hw_2w_3$ has

\[
 |\Lambda\cap\mathrm{box}|=\frac v\Delta+O(1+v^{2/3}). \tag{1}
\]

Here the constant is independent of its aspect ratios. The elements $\theta,\theta'$ are units in the ring. Their vectors of absolute logarithms in the three embeddings span the real zero-sum plane. They are nonzero cyclic permutations of each other, and a nonconstant real zero-sum vector cannot be a real eigenvector of the cyclic shift. Choose integer powers of the two units by rounding the coefficients of the logarithmic diagonal scaling that makes all three sides equal. The resulting lattice automorphism sends the box to one with all sides between constant multiples of $v^{1/3}$. Compare its volume with the union of bounded fundamental parallelepipeds whose lattice points it contains. The boundary layer has volume $O(1+v^{2/3})$. The same elementary boundary estimate on the planar trace fiber gives its number in a square of side $R$ as $R^2/\Delta+O(R+1)$, uniformly in its translate.

## The two windows

For $x$ sufficiently large put $R(x)=(\log\log x)^{1/8}$, $\rho_i(x)=\Delta s_i\sqrt{\log x/x}$ and $d_i(x)=\rho_i(x)/R(x)$ for $i=A,B$. The set $A$ contains $\operatorname{Tr}x=a$ when $x\in\Lambda$ satisfies

\[
 0\le x_2\le d_A(a),\qquad 0\le x_3\le R(a).
\]

For $B$ use $0\le y_3\le d_B(b)$ and $0\le y_2\le R(b)$. Discard all integers below a sufficiently large fixed starting value. Each trace has at most one representative of each color. Two representatives for $A$ would give a nonzero trace-zero lattice difference with product of absolute coordinates at most $(d_A+R)d_AR=o(1)$. The exchanged inequalities prove this for $B$ as well.

On a fixed proportional trace interval $[uX,vX]$, with $0<u<v$, partition the normalized variable into finitely many subintervals and sandwich the variable widths by their extrema on each. Replacing a trace cut by a cut on $x_1$ changes its two endpoints by at most $O(R(X))$ in these boxes. Use (1), divide by $\sqrt{X\log X}$, and refine the partition. This gives the integral of $s_A/\sqrt t$ or $s_B/\sqrt t$. The initial tail can be discarded uniformly by taking a dyadic decomposition: the number up to $Y$ is $O(\sqrt{Y\log Y})$ by (1) on the boxes for $a\in[U,2U]$ and a geometric sum. This proves the asserted counting laws.

## Mixed pairs in the central range

Fix $0<\alpha<\beta<1$ and take $\alpha n\le a\le\beta n$, with $b=n-a$. Write $z=x+y$ and first fix $z$ of trace $n$. Freeze the two thin widths and the two wide widths on a normalized subinterval by sandwiching them between their extrema. For constant widths $d_A,d_B,R_A,R_B$, all possible totals satisfy

\[
 0\le z_2\le R_B+d_A,\qquad 0\le z_3\le R_A+d_B .
\]

For $d_A\le z_2\le R_B$ and $d_B\le z_3\le R_A$, the two remaining constraints on $x_2,x_3$ give full independent intervals of widths $d_A,d_B$ respectively. For every other admissible total they give subintervals of these lengths. Both the full inner rectangle and admissible outer rectangle contain $(1+o(1))R(n)^2/\Delta$ totals by the planar estimate, since both wide widths are $(1+o(1))R(n)$. The trace restriction on $x$ again changes an $x_1$-interval's endpoints by only $O(R(n))$. On a normalized subinterval of fixed positive length and a fixed total the volume governing (1) is $\asymp\log n/R(n)^2\to\infty$. Thus both sandwiches up to the endpoint widths have uniform relative box-count error $o(1)$. Multiplying the two lattice factors and refining the normalized partition yields

\[
 r_{A,B}(n;\alpha n\le a\le\beta n)
 \sim s_A s_B\log n\int_\alpha^\beta\frac{dt}{\sqrt{t(1-t)}}. \tag{2}
\]

All contributions counted this way give distinct ordered pairs by the trace uniqueness of each color.

## The two end ranges

It suffices by exchange of colors and coordinates to bound $a\le\varepsilon n$, for $0<\varepsilon<1/2$. There are $O(R(n)^2)$ possible totals in the preceding outer rectangle, including at the smaller end where the fixed initial cutoff bounds $d_A$. Fix one total. In the range $a\le n/(\log n)^6$ consider two allowed traces $u<v$. For their two representatives $x,x'$ we have $|x_2-x_2'|\le d_A(u)$ by eventual monotonicity and $|x_3-x_3'|\ll d_B(n)$ from the two large $B$ partners sharing the same total. Also $|x_1-x_1'|\ll v$ by the trace equation. The norm bound hence forces

\[
 1\ll v\,d_A(u)d_B(n)\ll \frac{v\log n}{\sqrt{un}},
 \qquad v\gg\frac{\sqrt{un}}{\log n}.
\]

For $w=\log(n/u)\ge6\log\log n$ the next value $\log(n/v)$ is at most $w/2+\log\log n+O(1)\le 3w/4$ eventually. Thus there are $O(\log\log n)$ traces in this range for each total.

For $n/(\log n)^6<a\le\varepsilon n$ take $O(\log\log n)$ dyadic intervals $a\asymp U$. On each, uniformly for each total, the number of representatives is $O(1+U d_A(U)d_B(n))$ by (1), including the trace-to-coordinate boundary cost. The two wide widths are comparable with $R(n)$ throughout this range. Summing over the dyadic intervals and all totals gives

\[
 O\!\left(R(n)^2\log\log n+\log n\sum_{U\le\varepsilon n}\sqrt{U/n}\right)
 =o(\log n)+O(\sqrt\varepsilon\,\log n).
\]

This also absorbs the first end estimate and the reflected end with $a,b$ exchanged. Taking $\varepsilon\downarrow0$ in (2) gives the full convolution formula.

## Size of same-color peaks

For arbitrarily large $N$ choose a lattice point of color $A$ with $a=\operatorname{Tr}x\in[N,1.01N]$, $x_2$ between $0.4d_A(N)$ and $0.5d_A(N)$, and $x_3$ between $0.4R(N)$ and $0.5R(N)$. Its existence follows from (1) and the trace sandwich. At $n=2a$ and $z=2x$, all lattice points with trace within $0.01N$ of $a$ and internal coordinates within $0.05d_A(N),0.05R(N)$ of those of $x$ supply an $A+A$ pair, since their reflected partners satisfy the same inequalities. Their number is $\gg N d_A(N)R(N)\gg\sqrt{N\log N}$ by (1). The same argument applies to $B$.
