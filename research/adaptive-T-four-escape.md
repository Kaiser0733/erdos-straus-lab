# A real quartic rigidity bound and a smaller exponential escape condition

16 December 2026. **Partial method theorem.** This is a proposed elementary replacement for the two-logarithm step of **pointwise-T-four-escape.md**. It uses the arithmetic conclusions of §§1–2 of that note, **not** its §3 or a fixed-index cutoff. The exceptional fourth-root T row is still open in general. No priority claim.

## 1. A real inequality

Suppose \(P(T)=1+15T^4\) and \(\alpha,\beta,\gamma\) are quadratic real polynomials with positive leading coefficients, positive on the real line, satisfying
\[
                  \alpha\beta\gamma = P(\alpha+\beta)+1.
\]
Use \(\alpha_1=\alpha(1),\ \beta_1=\beta(1)\) and \(\tau=\alpha_1\gamma(0)>0\). If \(D_*\) is any positive integer with \(D_*\tau\in\mathbb Z\), then
\[
 \boxed{\qquad \beta_1 < 2^{25} D_*^4 (1+\alpha_1).\qquad}       \tag{1}
\]
If \(\tau\in4\mathbb Z\), we moreover have
\[
                       \beta_1<76100\alpha_1+834 .                \tag{2}
\]
The mechanism is that a quadratic overwhelmingly larger than the other at 1 forces the product of the other two near P, in turn forcing \(\tau\) near one of two explicit irrational numbers.

### Circular averages

Use capital letters \(A,B,C\) in this section only for the binary quadratic homogenizations of \(\alpha,\beta,\gamma\), respectively, with real coordinates X,Y and \(T=X/Y\). Put \(\mathcal P=15X^4+Y^4\) and
\[
             D=AC-\mathcal P,\qquad DB=\mathcal P A+Y^6 .
\]
In particular D is a positive quartic form away from the origin. Let \(I\) denote the average on the unit circle and put \(J=I(D)>0\). For a positive quadratic form H, write \(h\) for its trace, the sum of the \(X^2,Y^2\) coefficients. Write \(a,b,c\) for the traces of \(A,B,C\). Then \(H(1,1)\le2h\), and
\[
 I(AC)\ge ac/8,\quad I(\mathcal P)=6,\quad
 I(\mathcal P A)\le(19/4)a,\quad I(Y^6)=5/16.
\]
These follow by diagonalizing the first quadratic in the product bound, using
\(I(X^4)=3/8,\ I(X^2Y^2)=1/8,\ I(X^6)=5/16,\ I(X^4Y^2)=1/16\), and vanishing averages for odd powers.

We also have \(I(DB)\ge bJ/8\). Indeed D is a sum of two squares of quadratics, by grouping each conjugate pair of roots of \(D(T,1)\) and taking the squared complex modulus. It suffices after rotating to show \(I(Y^2 H^2)\ge I(H^2)/8\) for any \(H=uX^2+vXY+wY^2\). Expansion gives
\[
 8I(Y^2H^2)-I(H^2)=((u+3w)^2+8w^2+3v^2)/8\ge0 .
\]

Since \(\alpha_1\gamma(1)\ge16\), we have \(c\ge8/\alpha_1\). Hence \(a\le(6+J)\alpha_1\) from \(I(AC)=6+J\). Now use \(b\ge\beta_1/2\) in the average of \(DB=\mathcal P A+Y^6\):
\[
 \boxed{\quad \beta_1\le76(1+6/J)\alpha_1+5/J.\quad}             \tag{3}
\]

### The two irrational limits

Assume \(J\le1/40\). For the complex evaluation \(H(T,1)=uT^2+vT+w\), Cauchy–Schwarz in the positive form
\(I(H^2)=(3u^2+2uw+3w^2+v^2)/8\)
gives
\[
              |H(T,1)|^2\le(3+10|T|^2+3|T|^4) I(H^2).
\]
Indeed the inverse of the two-by-two block on u,w has diagonal entries 3 and off-diagonal entries \(-1\); the v contribution is \(8|T|^2\). Summing the squares representation of D gives the same inequality for \(|D(T,1)|\) with J on the right.

Take either nonreal root \(T_0\) of \(\alpha\) and put \(z=15^{1/4}T_0\). Then
\[
 |1+z^4|\le J \big(3+10|z|^2/\sqrt{15}+|z|^4/5\big).
\]
First \(|z|<1.1\): the opposite inequality \(|z|^4-1\le(3+10|z|^2/\sqrt{15}+|z|^4/5)/40\) fails at 1.1 and thereafter by division by \(|z|^4\). Thus \(|1+z^4|\le6.5J\), giving \(|z|>0.95\). Choose a fourth root \(\zeta\) of \(-1\) with \(|\arg(z/\zeta)|\le\pi/4\). Write \(w=z/\zeta\). Then
\[
 |w-1|=\frac{|w^4-1|}{|w+1||w^2+1|}
       \le\frac{6.5J}{1+0.95/\sqrt2}<0.1 .
\]
Expanding \(w^3+w^2+w+1\) in \(w-1\) gives modulus at least \(4-0.6-0.04-0.001>3.25\). Therefore \(|z-\zeta|<2J\).

Put \(u=15^{1/4}<2\). Since the two roots of \(\alpha\) are conjugate,
\[
 \tau=(1+D(0,1))|1-u/z|^2,\qquad
 \tau_\circ=|1-u/\zeta|^2=1+\sqrt{15}\ \pm\sqrt{2\sqrt{15}}.
\]
Here \(|u/z-u/\zeta|\le4J/0.95,\ |1-u/\zeta|<2.77\), and \(0<D(0,1)\le3J\). Hence
\[
 |\tau-\tau_\circ|
 \le (1+3J)\frac{4J}{0.95}\left(5.54+\frac{4J}{0.95}\right)+3J(2.77)^2
 <50 J .                                                        \tag{4}
\]

The two candidate limits are roots of
\[
 H(x)=(x^2-2x+16)^2-60x^2 .
\]
This polynomial has no positive rational zero, since \((x^2-2x+16)/(2x)\) would equal \(\sqrt{15}\). Thus \(|H(\tau)|\ge D_*^{-4}\). Under \(J\le1/40\), (4) gives \(0<\tau<9\). Its distance to the other real root is less than 7 (their separation is less than 5.6 and \(|\tau-\tau_\circ|<1.25\)); its distances to the two complex roots, of modulus 4, are less than 13. Consequently \(J>1/(60000D_*^4)\). This bound also holds for \(J>1/40\). Substitution into (3) proves (1). If \(\tau\in4\mathbb Z\), the two limiting numbers have distance greater than 0.30 to that lattice (the smaller lies in \((2,2.2)\), the larger in \((7.6,7.7)\)). Hence \(J>0.006\), giving (2).

## 2. Application to the exceptional index

Return to **pointwise-T-four-mixed.md** and **pointwise-T-four-escape.md**, with \(n\ge1,\ N=2^t,\ Q=3^k,\ k\ge2n+2\). Use their notation \(A_*,X,Y,M=M_XM_Y,P_5=\gcd(5,M),b_*,H\) and \(D_*=M_Y^3,\ V_* = D_*\max(1,\tau)\). The mixed-valuation note gives \(D_*\tau\in\mathbb Z\) and
\[
 \alpha_1=\frac{X}{NA_*},\quad
 \beta_1=\frac{Q^3Y}{3NA_*},\quad
 XY\ge M^3/P_5,\qquad
 \frac{L^4}{b^2}=\frac{Q^2 M^2}{H^2 b_*^2}.
\]
The last b is the surface integer, distinct from the trace above. Since \(|a|\ge4N\) for the surface integer a, the real bound of **pointwise-T-four-real.md** gives
\[
 \min(\alpha_1,\beta_1)
 \le\frac{4 L^4}{5 a^2 b^2}
 \le\frac{Q^2 M^2}{20N^2H^2 b_*^2}.
\]
Combining it with the product lower bound from \(XY\) yields
\[
 \frac{Q M H^2 b_*^2}{A_*^2}
       \le\frac{3P_5}{20}\max(\alpha_1,\beta_1)
       \le\frac34\max(\alpha_1,\beta_1).
\]
In particular \(Q\le A_*^2\max(\alpha_1,\beta_1)\). By (1) and the arithmetic bounds \(X<2^{96}V_*^{19},\ A_*<2^{234} V_*^{54}\) proved in §§1–2 of the escape note,
\[
 Q< 2^{25} V_*^4(A_*^2+X A_*/N)
   < 2^{494} V_*^{112}.
\]
This implies the convenient rounded condition
\[
 \boxed{\qquad n<157+51\log V_*.\qquad}                           \tag{5}
\]
Here the logarithm is natural; \(247\log2/\log3<157\) and \(56/\log3<51\).

**Limit of the result.** This sharpens the effective escape requirement, not an absolute bound. Large \(M_Y\), or a very small \(\beta_1\) allowing large \(\tau\), still leave room. It remains necessary to exclude those possibilities or find a valid template in them.