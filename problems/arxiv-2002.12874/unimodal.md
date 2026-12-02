# Symmetry of all unimodal compositions, by area and semiperimeter

For a nonempty positive unimodal composition $\alpha=(a_1,\ldots,a_k)$, set $H=\max_i a_i$, $A=\sum_i a_i$, and $D=\#\{i\le k/2:a_i=a_{k+1-i}\}$. The following nonrecursive Gaussian-binomial series gives
$$
 \mathcal U(x,y,q,s)=\sum_{\alpha}x^k y^H q^A s^D .
$$
Setting $x=y=1$ gives enumeration by area and symmetry. Setting $q=1$ gives enumeration by width, number of north steps and symmetry, since the total upward rise in the upper boundary of a unimodal bargraph is $H$. Then setting $x=y=z$ marks semiperimeter. Thus the formula answers the unimodal-composition part of Elizalde's Problem 8.1 and the all-unimodal alternative in Problem 8.3. The width variable also converts the formula to the asymmetry series asked for by Elizalde and Deutsch in Problem 7.1 below. [Elizalde, sections 5 and 8](https://arxiv.org/html/2002.12874#S8) · [Elizalde and Deutsch, section 7](https://arxiv.org/abs/2107.06188)

## Weakly increasing pairs up to the shorter arm

For $a\le b$, define
$$
 h_r(a,b)=q^{ar}{b-a+r\brack r}_q,\qquad
 G_{a;b,c}=\sum_{r\ge0}x^{2r} h_r(a,b)h_r(a,c).
$$
Here $h_r(a,b)$ is the area series of the weakly increasing length-$r$ lists with entries in $[a,b]$, including the empty list for $r=0$. Thus $G_{a;b,c}$ enumerates two such lists of common length, both with lower bound $a$ and with upper bounds $b,c$.

For $1\le v\le h$, define the $v$-by-$v$ upper-triangular matrix and column vector
$$
 K_{ab}=\mathbf1_{\{a\le b\}}(s-1)x^2q^{2b}G_{a;b,b},
 \qquad g_a=G_{a;h,v}\qquad(1\le a,b\le v).
$$
Set
$$
 F_h(0)=0,\qquad F_h(v)=e_1^{\mathsf T}(I-K)^{-1}g .
$$
This finite inverse is an explicit determinant quotient, or can be expanded as a sum over strictly increasing subsets of $\{1,\ldots,v\}$ with geometric diagonal factors. Its denominator $\det(I-K)$ equals $\prod_{b=1}^v(1-sx^2q^{2b})/(1-x^2q^{2b})$. The displayed $G$'s are given by one-index series, so no unknown function occurs in the formula.

Combinatorially $F_h(v)$ counts two weakly increasing lists of the same length $m$, with entries in $[1,h]$ and $[1,v]$, by width $2m$, area and number of equal positions. Expand $s^D$ by choosing any subset of equal positions and weighting each choice by $(s-1)$ per chosen position. The values at the chosen positions are weakly increasing. Between successive selected heights $a,b$, both lists have a common unmarked length with heights between $a,b$. This gives $G_{a;b,b}$, followed by the chosen pair of weight $(s-1)x^2q^{2b}$. After the last mark at $a$, the unmarked suffix contributes $G_{a;h,v}$. Starting the construction with lower bound one and summing all possible numbers of marks proves the matrix formula. The difference $F_h(v)-F_h(v-1)$ fixes the last entry of the second list to $v$. The convention at zero assigns the empty pair to $v=1$, its natural lower bound for continuing the second list.

## The unpaired central columns

For $r=2k+e$, $e\in\{0,1\}$, put
$$
 T_r(c,h)=h_r(c,h)+
  \sum_{j=1}^k(s^j-s^{j-1})\sum_{b=c}^h
   q^{(2j+e)b} h_{k-j}(c,b)h_{k-j}(b,h).
$$
This is the area and symmetry series of a weakly increasing list of length $r$ with entries in $[c,h]$. For such a list, an equal reflected pair forces all the entries between the pair to be equal. Having at least $j$ equal pairs is equivalent to having a constant block of length $2j+e$ at the center. Choosing its value $b$ leaves two monotone lists, each of length $k-j$, with the indicated bounds. Sum the identity $s^D=1+\sum_{j=1}^D(s^j-s^{j-1})$.

For an integer $w\ge1$ and $d\ge0$ define
$$
 R_{d,w}(v,h)=
 \begin{cases}
 h_d(v,h)s^{\lfloor(w-d)/2\rfloor}, & 0\le d\le w,\$$3pt]
 \displaystyle\sum_{c=v}^h q^c h_{w-1}(v,c)T_{d-w}(c,h), &d>w.
 \end{cases}
$$
The maximum of any nonempty unimodal composition occupies a unique contiguous plateau $H^w$. Let its two exterior arms have lengths $m,m+d$. View both arms from the outside inward, so their heights are weakly increasing. Both use only the heights $1,\ldots,h=H-1$. If $d>0$, either orientation for the longer arm is possible. In the first $m$ reflected comparisons, the two arms give precisely the paired lists just counted. Let $v$ mark the last visited long-arm height, or be one if $m=0$.

After these $m$ comparisons, the remaining $d$ long-arm heights form one increasing list bounded below by $v$. When $d\le w$, all $d$ compare unequally against the maximum and the remaining $w-d$ plateau columns contribute $\lfloor(w-d)/2\rfloor$ equal pairs. When $d>w$, the smallest $w$ entries of the residual list compare unequally against the plateau. If the last of these is $c$, this part of the list has area series $q^ch_{w-1}(v,c)$. Its remaining $d-w$ entries are compared to their own reversal, giving $T_{d-w}(c,h)$. These two alternatives prove the expression for $R_{d,w}$.

## The series and its specializations

Combining the independent widths, areas and heights yields
$$
\boxed{\displaystyle
 \mathcal U=y\frac{xq+sx^2q^2}{1-sx^2q^2}
 + \sum_{H\ge2} y^H \sum_{w\ge1}\sum_{d\ge0}
   (1+\mathbf1_{\{d>0\}})\,x^{w+d}q^{Hw}
   \sum_{v=1}^{H-1}\big[F_{H-1}(v)-F_{H-1}(v-1)\big]
                        R_{d,w}(v,H-1).}
$$
The first term handles a plateau of ones with no arms. All coefficient extractions are finite at fixed area or fixed semiperimeter. At fixed $H,w,d$, the contribution only involves a finite matrix and explicit Gaussian-binomial sums. Cutting the sum off at $d\le w$ counts precisely the centered-maximum compositions of Elizalde's Theorem 5.1.

Three checks give specializations independently of the matrix evaluation.

1. Without a symmetry weight, the left and right arms are independent partitions with parts less than $H$. The result reduces to
   $$
     \mathcal U(x,y,q,1)=\sum_{H\ge1} y^H\frac{xq^H}{1-xq^H}
                         \prod_{a=1}^{H-1}(1-xq^a)^{-2}.
   $$
   In particular $\mathcal U(x,y,1,1)=xy(1-x)/((1-x)^2-y)$.
2. For the degree of *asymmetry* $D'=\lfloor k/2\rfloor-D$, let $\mathcal U_0,\mathcal U_1$ be the even and odd parts in $x$, respectively. The answer to Elizalde and Deutsch's Problem 7.1 is
   $$
   U(t,q)=\mathcal U_0(\sqrt t,1,q,t^{-1})
          +t^{-1/2}\mathcal U_1(\sqrt t,1,q,t^{-1}).
   $$
   Each coefficient of $q^A$ is a polynomial in $t$. At $t=0$ the two arms must coincide, giving
   $\sum_{H\ge1}q^H(1-q^H)^{-1}\prod_{a=1}^{H-1}(1-q^{2a})^{-1}$.
   The two specializations $t=0,1$ are precisely the series given in the original question.
3. An exhaustive finite check compared the complete polynomials in area and symmetry, at every peak height $1\le H\le5$ and width $1\le k\le7$, with all words on $\{1,\ldots,H\}$ that attain $H$ and increase weakly to the first maximum then decrease weakly. It matched for both all unimodal words and the centered subfamily $d\le w$. The check expanded $F_h(v)$ by the number of selected marks and the compositions of the remaining prefix length into gaps, using the Gaussian-binomial formula for each gap. To compare the entire polynomials exactly it evaluated $q=2^{20}$ and $s=q^{36}$: area is at most 35 and every coefficient is bounded by $5^7<2^{20}$, so no monomials overlap and no carries occur.

Elizalde and Deutsch give a closed formula for arbitrary compositions and separately ask their Problem 7.1 for unimodal ones. The later work *Restricted bargraphs and unimodal compositions* also enumerates stack polyominoes by area and other shape parameters. The equality of mirror columns in this theorem is the statistic asked for in the two original papers. [Elizalde and Deutsch](https://arxiv.org/abs/2107.06188) · [Flórez, Ramírez and Villamizar, *Restricted bargraphs and unimodal compositions*](https://doi.org/10.1016/j.jcta.2024.105934)
