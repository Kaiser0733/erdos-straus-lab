# A second local obstruction: the entire \(e=1\) exceptional row survives at 3

16 December 2026. This is only a \(\mathbb Q_3\) result complementary to the explicit \(e=0,n=0\) seed. It does not supply a rational or real-positive T template. Here we construct a genuine pole of \(\gamma(1)\) and \(F'(1)\) for **every** \(n\ge1\) in the \(e=1\) row of the exceptional 3-adic classification.

## Construction

Take \(a=1,\ S=3^{4n},\ C=1-S,\ b=3t\), and put
\[
 D_0=1-4C,\quad Z=(D_0+b^2)^2-4Cb^2,\quad
 Q=4C^2-8C+3+b^2,\quad
 J=ZQ-4CS(D_0^2-b^2).
\]
Treat \(t\) as a variable. The polynomial \(J/9\) is 3-integral coefficientwise and reduces to \(t^2-1\) modulo 3 (use \(D_0/3\equiv-1\), \(Q\equiv-1\)). Choose the unique Hensel root \(t\equiv1\bmod3\) of \(J/9\).

Put \(B=b^2-9,\ \Theta=B+12S\). The identities
\[
 D_0^2-b^2=Z-b^2\Theta,\qquad
 Z=\Theta(B+8)+16S^2-12S
\]
are direct expansions. Since \(J=0\), they give \(Z(Q-4CS)=-4CSb^2\Theta\), so \(v_3(Z)=4n+2+v_3(\Theta)\). In the second identity \(B+8\) is a unit and \(v_3(16S^2-12S)=4n+1\). Cancellation is necessary, giving
\[
 v_3(\Theta)=4n+1,\qquad
 \Theta/3^{4n+1}\equiv2\bmod3,\qquad
 v_3(Z)=8n+3,\qquad Z/3^{8n+3}\equiv-1\bmod3 .
\]
In particular \(\Theta,Z\) are nonzero. The 3-adic unit \(5Z/(C3^{8n+3})\equiv1\bmod3\) has a fourth root \(L_0\equiv1\) by Hensel. Set \(L=3^{3n+1}L_0\); this gives \(C L^4=15(1-C)Z\), the exact surface.

Use the same scaled definitions as the at-three note:
\[
 E=\frac{1+b^2-6C}{2C},\quad R_\pm=1\pm b+E,\quad
 S_\pm=4C+E(1\pm b),\quad T_\pm=R_\pm(R_\pm^2-2S_\pm),
\]
and \(r_\pm=R_\pm/L,\ s_\pm=S_\pm/L^2\). Set
\[
 \lambda=-\frac{L^6}{120 b C T_-},\qquad
 \mu=\frac{L^6}{120 b C T_+},\qquad
 \alpha=\lambda(T^2-r_+T+s_+),\qquad
 \beta=\mu(T^2-r_-T+s_-).
\]
Here the unadorned \(T\) is the polynomial variable. The frontier construction yields \(\alpha\beta\gamma=(1+15T^4)(\alpha+\beta)+1\) and the polynomial \(\gamma\) there. This use does **not** require real positivity or global integrality: the remainder identities are algebraic over \(\mathbb Q_3\); the quadratics are coprime since their difference is proportional to \(T-\eta\), where their common value would instead be \(c=4C/L^2\ne0\). The identity
\[
 (R_-^2-S_-)T_+-(R_+^2-S_+)T_-=\frac{bJ}{2C^2}
\]
follows by polynomial expansion (replay script). Therefore \(\gamma(0)=15((r_+^2-s_+)/\lambda+(r_-^2-s_-)/\mu)=0\).

## Exact valuations

Write \(v=v_3\). We have \(v(R_+)=v(S_+)=1\) from \(C\equiv1,\ b\equiv3\bmod9\). Since
\[
 R_+R_-=\frac{Z+4CS b^2}{4C^2},
\]
the strictly lower valuation in the numerator comes from \(4CS b^2\), yielding \(v(R_-)=4n+1\). In the displayed identity with \(J=0\), solve for \(S_-\):
\[
 S_-=
 R_-^2\frac{(R_+^2-S_+)R_--T_+}{2(R_+^2-S_+)R_--T_+}.
\]
Both numerator and denominator in the ratio have valuation 2, and their normalized leading units coincide, since \(v(T_+)=2< v((R_+^2-S_+)R_-)=4n+2\). Consequently \(v(S_-)=8n+2\) and \(S_-/R_-^2\equiv1\bmod3\). Thus \(v(T_-)=12n+3\); all stated denominators are nonzero.

The formulas now give
\[
 v(\lambda)=6n+1,\quad v(\mu)=18n+2,\quad
 v(r_+)=-3n,\quad v(r_-)=n,\quad v(s_+)=-6n-1,\quad v(s_-)=2n .
\]
At 0, \(\alpha,\beta\) have orders \(0,20n+2\) and \(\gamma(0)=0\); take \(A=1\), so all five original parameters are integral there. At 1, \(\alpha(1)\) is a unit and \(v(\beta(1))=18n+2\). In \(\gamma\), the leading coefficient has order \(1-v(\mu)=-18n-1\), and both terms of the linear coefficient have strictly higher order. Thus \(v(\gamma(1))=-18n-1\), \(v(F'(1))=-18n-1\) and \(v(F(1))=0\). In the earlier classification these are \(e=1,\ k=6n+1,\ l=3n+1,\ v(D)=4n\) exactly.

This demonstrates why the remaining global argument needs more than the 3-adic endpoint-0 conditions. Nothing here transfers integer-valuedness at other primes or gives a rational point.
