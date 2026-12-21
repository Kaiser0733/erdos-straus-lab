# All three exceptional rows have 3-adic poles

16 December 2026. **Local only:** not a rational or real-positive T template. Extend the uniform \(e=1\) companion to both other rows of the at-three classification. This shows that the remaining proof needs genuinely global information.

Throughout work over \(\mathbb Q_3\), write \(v=v_3\), and take \(a=1,\ C=1-S\). Use \(D_0=1-4C,\ Z=(D_0+b^2)^2-4Cb^2,\ Q=4C^2-8C+3+b^2,\ J=ZQ-4CS(D_0^2-b^2)\). The companion gives the checked identities \(R_+R_-=(Z+4CSb^2)/(4C^2)\) and
\((R_-^2-S_-)T_+-(R_+^2-S_+)T_-=bJ/(2C^2)\). In particular \(J=0\) gives \(\gamma(0)=0\) whenever the surface and definitions there hold. If \(v((R_+^2-S_+)R_-)>v(T_+)\), this same identity gives \(S_-/R_-^2\equiv1\bmod3\), so \(v(T_-)=3v(R_-)\).

## \(e=0\), every \(n\ge0\)

Take \(M=3^{4n+1}\), \(S=-M^2\), \(B=b^2-1=Mz\). Then
\[
 Z=B(B-8)+12S(B-1)+16S^2,\qquad Q=B+4S^2.
\]
The second formula is immediate; the first follows on substituting \(b^2=1+B,\ C=1-S\) in \(Z\). Since \(D_0^2-b^2\equiv-1\) and \(C\equiv1\), \(J/M^2\) is coefficientwise integral and reduces to \(z^2-1\). Choose its simple root \(z\equiv1\). Choose the square root \(b\equiv-1\) of \(1+B\). Then \(v(Z)=4n+1\), \(Z/M\equiv1\); the unit \(5 S Z/(C 3^{12n+3})\equiv1\) admits a fourth root \(L_0\). With \(L=3^{3n+1}L_0\) this is exactly \(C L^4=15 S Z\).

Here \(1+E\equiv-1,\ R_+\) and \(S_+\) are units, \(v(T_+)=0\), while the product identity gives \(v(R_-)=4n+1\) since \(v(Z)<v(4CSb^2)\). Thus \(v(S_-)=8n+2,\ v(T_-)=12n+3\). Substitution into the companion's reconstructions gives
\[
 v(\lambda,\mu)=(6n+2,18n+5),\
 v(r_+,r_-,s_+,s_-)=(-3n-1,n,-6n-2,2n).
\]
At 0, \(\alpha\) is a unit, \(v(\beta)=20n+5,\ \gamma=0\). At 1, \(\alpha\) is again a unit. If \(n=0\), choose the sign of \(L_0\) giving \(r_-\equiv1\bmod3\); then \(1-r_-+s_-\) and \(1+r_-\) are units. If \(n>0\) they are units automatically. Thus \(v(\beta(1))=18n+5\), and the \(\mu^{-1}(1+r_-)\) term uniquely controls \(\gamma(1)/15\). Hence \(v(\gamma(1))=v(F'(1))=-18n-4,\ v(F(1))=0\).

## \(e\ge2\), every \(n\ge1\)

Set \(e=4n,\ b=3^e,\ C=(1-bz)/4,\ S=(3+bz)/4\). Now \(D_0=bz\), and
\[
 Z=b^2 U,\qquad U=z^2-1+3bz+b^2,\qquad
 J/b^2=(z^2-1)(Q-4CS)+(3bz+b^2)Q .
\]
Its reduction modulo 3 is \(2(z^2-1)\); choose the simple root \(z\equiv-1\). Therefore \(v(z^2-1)=e+1\), \(U=(z^2-1)4CS/Q\), \(v(U)=e+2\), and \(U/3^{e+2}\equiv-1\). Consequently \(v(Z)=12n+2\) and the unit \(5(S/3) Z/(C3^{12n+2})\equiv1\). Choose its fourth root \(L_0\), then \(L=3^{3n+1}L_0\) proves the surface exactly.

The formulas \(R_\pm=b((z+b)/(2C)\pm1)\) and \(S_\pm=b(-z\mp1+(z+b)(1\pm b)/(2C))\) give \(v(R_+)=v(S_+)=e\), hence \(v(T_+)=2e\). The product relation now gives \(v(R_-)=e+1\) using \(v(4CSb^2)=2e+1<v(Z)\). Thus \(v(S_-)=2e+2,\ v(T_-)=3e+3\). The reconstructions give
\[
 v(\lambda,\mu)=(2n+2,6n+5),\
 v(r_+,r_-,s_+,s_-)=(n-1,n,-2n-2,2n).
\]
At 0, \(\alpha\) is a unit, \(v(\beta)=8n+5,\ \gamma=0\). At 1, \(\alpha\) is again a unit and \(v(\beta)=6n+5\). The \(\mu^{-1}(1+r_-)\) term uniquely controls \(\gamma(1)/15\), so \(v(\gamma(1))=v(F'(1))=-6n-4,\ v(F(1))=0\).

In both constructions \(A=1\) is permissible at the applicable local endpoint, all five original parameters are integral there, and \(\gamma\) really has degree 2 (its leading coefficient is \(15(\lambda^{-1}+\mu^{-1})\) with unequal valuations). There is no claim of rational realizability, real positivity, or compatibility with the other primes. Separate global exclusions may still rule out any of these rows.

The companion Python checker runs independent finite-precision sanity checks for all three constructions at the allowed indices through (n=4), using 100-digit lifts and exact rational arithmetic. The Hensel proof above, not those samples, establishes all indices.
