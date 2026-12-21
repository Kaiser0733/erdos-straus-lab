# Fixed cubic-root frontier: two rational charts

16 December 2026. **Exploratory; unresolved.** This is not an exclusion, an exhaustive case classification, or a proof of any failure of Erdős–Straus. It records two concrete systems to attack without repeating the derivation.

Take \(Y=B^{j!/3}\) with \(B>0\) even, \(P(T)=1+15T^3\), \(S=\{q:q\mid B,\ q\text{ prime}\}\). Write \(f_*\) for the positive rational formed by using the prime valuations of \(f(0)\) at S and those of \(f(1)\) elsewhere. A fixed rational polynomial f with positive leading term and positive endpoint values is integral at all sufficiently large Y iff \(f_*\) is an integer, by the endpoint convergence used throughout. In the following formulas the gcd of positive rationals means the rational with pointwise minimum valuation.

## O chart: A,C,E linear, D quadratic, m constant

Choose rationals \(15^{-1/3}<x<z\); put \(w=z-x,\ X=15x^3-1,\ Z=15z^3-1,\ y=Z/(15w^2)-x-z\). Require \(y>0\). Set
\[
 E=\frac{X(T+z)}w,\qquad
 A_0=\frac{T+x}w,\qquad C_0=\frac{15w^2(T+y)}{XZ},
 \qquad m_0=\frac Z4,\qquad D_0=C_0 E-A_0 .
\]
The last polynomial is
\[
 D_0=\frac{15wT^2-15xwT+15x^2z-1}{Z},
\]
and direct multiplication gives \(4A_0 D_0 m_0=P+E\). Scale \(A,C,D\) by a common positive rational v and m by \(1/v^2\), preserving both required identities. Feasibility is equivalent to
\[
 E_*\in\mathbb Z,\qquad m_0\gcd((A_0)_*,(C_0)_*)^2\in\mathbb Z.
\]
Indeed choose v equal to the reciprocal of this gcd. Then A and C are integral, D follows, and m is integral. Conversely every feasible scale has valuations at least those of this v, so cannot improve the m condition.

For a denominator attack write \(x=p/r,\ z=q/r,\ P_0=15p^3-r^3,\ Q=15q^3-r^3,\ H=q-p,\ U_s=Q+15H^2(sr-p-q)\). Test the following three fractions for integrality at the applicable endpoint \(s=0,1\) prime by prime:
\[
 \frac{P_0(q+sr)}{r^3 H},\qquad
 \frac{Q(p+sr)^2}{4r^3H^2},\qquad
 \frac{r^3 U_s^2}{4P_0^2 Q}.
\]
These are \(E(s),m_0 A_0(s)^2,m_0 C_0(s)^2\).

## T chart: A constant, C linear, b,F,m quadratic

Choose positive rationals s,d with \(d>15^{-1/3},\ y=s-d>15^{-1/3}\). Put
\[
 U=\frac{15s^2d-1}{15(s+d)},\quad V=\frac{15sd^2+1}{15(s+d)},\quad
 A_0=15UV-y=\frac{(15s^3+1)(15d^3-1)}{15(s+d)^2},\quad C_0=T+y .
\]
There is a polynomial identity
\[
 PC_0+A_0=15(T^2+sT+U)(T^2-dT+V).
\]
Choose either monic quadratic factor H, then set
\[
 F=(15y^3-1)H/H(-y),\qquad b_0=(PC_0+A_0)/F,\qquad
 m_0=(P+F)/(4A_0 C_0).
\]
Both denominators \(H(-y)\) are positive: they are respectively \((15d^3-1)/(15(s+d))\) and \((15s^3+1)/(15(s+d))\). The final quotient is polynomial since \(P(-y)+F(-y)=0\). Scale \(A,C,b\) by v and m by \(1/v^2\). As before, feasibility is equivalent to
\[
 F_*\in\mathbb Z,\qquad
 (m_0)_* \gcd(A_0,(C_0)_*,(b_0)_*)^2\in\mathbb Z.
\]
These tests avoid any denominator or integrality assumptions on the auxiliary coordinate choices themselves.

No positive or negative claim is made beyond these exact reductions. In particular, a failed bounded search in a chart does not settle even the corresponding degree row.
