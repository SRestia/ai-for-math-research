# A rational elliptic construction for the ten ordinary lines of order five

Let \(E/\mathbb Q\) be an elliptic curve in Weierstrass form and \(T\in E(\mathbb Q)\) a point of order five. For rational points \(P,Q\) at which the following expressions are finite, put
\[
 X_{ij}=x(P+(i+j)T)-x(Q+2(i-j)T),\qquad i,j\in\mathbb Z/5.
\]
Every row and every column has the same sum and the same product. When the two lists of five \(x\)-coordinates are strictly separated in this order and all differences are distinct, one obtains twenty-five distinct positive integers by clearing denominators.

Indeed each row and column uses both lists exactly once, giving the sum identity. To establish the products, first take a generic \(Q\). For \(a=2,-2\) set
\[
 F_h(P)=\prod_{s\in\mathbb Z/5}\big(x(P+sT)-x(Q+(as+h)T)\big).
\]
As a function of \(P\), its poles are double at the points of \(\langle T\rangle\). Its zeros, counted with multiplicity, are the translates of \(\langle T\rangle\) by \(Q\) and \(-Q\). Indeed \(x(A)=x(B)\) gives \(A=\pm B\), and both \(a-1\) and \(-a-1\) are nonzero modulo five. Thus these functions for both signs and all \(h\) have the same divisor. For fixed \(a\) the functions are constant multiples of each other, and translation \(P\mapsto P+T\) sends \(F_h\) to \(F_{h-a}\). The multiplier is independent of \(h\) since translation acts on their common one-dimensional span. Its fifth power is one and it is real for real generic \(Q\), hence it is one. This proves constant products within the five rows and within the five columns. Taking the product over all twenty-five cells makes the fifth powers of the row and column values equal. Their real fifth roots therefore agree. The rational identities extend to all specializations where the displayed values are defined.

For an explicit example, take
\[
 y^2-14xy-15y=x^3-15x^2,\quad T=(0,0),\quad Q=(-30,-180),\quad P=2Q=(315,-3675).
\]
The multiples \(T,2T,3T,4T\) on \(y^2+(1-b)xy-by=x^3-bx^2\) are \((0,0),(b,b^2),(b,0),(0,b)\) respectively, here \(b=15\). The discriminant is \(b^5(b^2-11b-1)\ne0\). After scaling to coprime integer entries:

| | | | | |
|--:|--:|--:|--:|--:|
|2434320|66640|275184|72765|114480|
|101920|465696|116865|29808|2249100|
|280476|152145|220320|2293200|17248|
|67473|35100|2328480|207760|324576|
|79200|2243808|22540|359856|257985|

The ten ordinary lines have sum \(2963389\) and product \(371867298844413491159040000\). Reordering the columns as \(0,2,4,1,3\) makes all twelve sums equal. In this ordering the two diagonal products are \(61977883140735581859840000\) and \(107785782374961707089920000\). Checking all 120 transversals gives zero with both prescribed values in this example. The two diagonal products required for the prize remain the obstacle. [Exact construction and verification](elliptic_five.py)

For any fixed nonsingular rational \(b\), the ordinary product equals \(b^4\) times the ordinary sum in the original rational coordinates. Write \(H(p)=\sum_{i=0}^4 x(P+iT)\), which depends only on \(p=x(P)\), and likewise \(H(q)\). The difference \(H(p)-H(q)\) as a function of \(P\) has the same ten poles and ten zeros counted with multiplicity as \(F_h\). Its poles are visibly double with leading coefficient one at each translate of the origin. Its invariance under negation and translation by \(T\) gives all ten zeros for generic \(Q\). The quotient is constant in \(P\) and likewise in \(Q\). Taking \(P\) to the origin and then \(Q\) to the origin gives four factors \(x(iT)-x(aiT)\), \(i\ne0\). Two are \(b\) and two are \(-b\).
