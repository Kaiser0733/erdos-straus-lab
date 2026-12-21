# T at index four: all-quadratic frontier and a genuine local survivor

16 December 2026. Candidate method reduction, not independently certified. Companion to the pointwise notes on T-four-reduction and T-local-sign and to the adaptive constant-F case. **The remaining rational surface is not excluded here.**

## What the calculation does

Suppose \(P(X)=1+15X^4,\ Y=B^{j!/4}\), with B even and supported on \(\{2,3,5\}\). A fixed rational menu in Y for template T has one particularly hard case: A a positive constant integer, b,C,m all quadratic, satisfying the identities and taking positive integer values along infinitely many j. We obtain necessary arithmetic constraints on a rational surface. The natural local-sign obstruction at 2 cannot exclude this final case alone: explicit coefficients below lift to a true 2-adic solution with the required sign. They need not be rational or real-positive.

Here and below the degree statement refers to rational polynomials. Indeed a rational function integral infinitely often on an unbounded integer sequence is polynomial, by long division and bounded fractional denominators. For T, write
\[
 F b=PC+A,\qquad 4ACm=P+F,\qquad 4AbCm=P(b+C)+A.
\]
Positivity on the entire real line follows by considering the largest real zero, where all parameters are nonnegative and the second, then the first identity, excludes a zero. Thus all three quadratic leading coefficients are positive. Endpoint integrality at each fixed prime q holds at 0 for \(q\mid B\), at 1 otherwise, by q-adic convergence of Y.

Put
\[
 \alpha=b/A,\qquad\beta=C/A,\qquad\gamma=4A^2m,\qquad
 g=\alpha+\beta,\qquad \alpha\beta\gamma=P g+1 .
\]
The elementary sign lemma in **pointwise-T-local-sign** applies with its \(U=\beta,\ V=\gamma,\ W=\alpha\). In particular
\[
 [-\alpha(1),-\beta(1)]_2=[-g(1),-\gamma(1)]_2=-1 .
\]
For the equality, use \([x,y]=[x+y,-xy]\), from the multiplicative and Steinberg sign rules applied to \(x/(x+y)\), and \([-g(1),1+16g(1)]=1\). All sign inputs are nonzero. At 2 specifically
\(g(0)=4b(0)C(0)m(0)-1\equiv-1\bmod4\).

## 1. A finite filter, despite unbounded valuations

Write \(\nu\) for the minimum 2-valuation of the coefficients of a nonzero polynomial. It adds under multiplication, by reducing primitive factors modulo 2. Arrange \(\nu(\alpha)\le\nu(\beta)\). Set
\[
 t=-\nu(g),\qquad r=\nu(g)-\nu(\alpha),\qquad
 d=\nu(\beta)-\nu(\alpha).
\]
These are nonnegative, since \(g(0)\) is a unit, and \(rd=0\). Primitive polynomials U,V,W,G over the 2-adic integers are given by
\[
 \alpha=2^{-t-r}U,\quad\beta=2^{-t-r+d}V,\quad
 \gamma=2^{t+2r-d}W,\quad g=2^{-t}G.
\]
For W, note that \(PG+2^t\) is primitive even at \(t=0\), since P has positive degree modulo 2. We have
\[
 U+2^d V=2^r G,\qquad UVW=PG+2^t,\qquad
 G_0\equiv-2^t\bmod2^{t+2}.
\]
Subscripts denote increasing powers of X. With \(h=v_2(A)\ge0\), integrality at 0 requires
\[
 h\ge t+r-v_2(U_0),\qquad h\ge t+r-d-v_2(V_0),\qquad
 v_2(W_0)\ge2+2h-t-2r+d .
\]
Substituting the three lower bounds on h gives a maximum of three lower bounds on \(v_2(W_0)\); their first and third also yield the average \(2-r-v_2(V_0)\).

The companion **T-four-frontier-code** checks the remaining possibilities modulo 128 by exact bit lifting.

1. Replace any of \(t,r,d\) that is at least 7 by 7 or 8 of the same parity. This preserves the polynomial identities modulo 128, and the parity of the extracted powers in the sign symbols. In the endpoint inequalities the code omits a test whenever an unknown larger parameter could decrease its bound. It also omits any term needing an exact valuation not yet visible. The average above is used when visible; for \(r\ge7\) it cannot enforce a positive bound.
2. When \(d>0\), choose G,V,W independently and set \(U=G-2^dV\); otherwise choose G,U,W and set \(V=2^rG-U\). Start with all nine bits modulo 2. At precision \(2^k\), a correction \(2^k E\) changes the residual modulo \(2^{k+1}\) by \(2^k\) times its formal differential modulo 2. The checker groups all 512 choices of E by this correction once per initial bit pattern, so no choice is missed.
3. Once the three low unit bits of both arguments of a sign are known, enforce sign −1. The function named sign returns the exponent of −1, so 1 is the desired answer.

The only surviving rows are as follows. Counts are residue lifts, not rational points. Each pattern lists U,V,W,G modulo 2.

* \(r=1,d=0,t=0\): \(X^2,X^2,1,1\) (8,192).
* \(r=1,d=0,t\ge4\): \(X^2+X,X^2+X,X^2+1,X^2\) (16,384 for 4, 8,192 for each of 5 and 6, 4,096 for each of the two tail classes).

### The row at zero cannot be rational and real-positive

Suppose some linear coefficient is nonzero, and let L be the least 2-valuation of \(U_1,V_1,G_1,W_1\). We have \(L\ge1\). The degree-one coefficient of \(UVW=PG+1\) makes \(G_1\) divisible by \(2^{L+1}\), since \(U_0,V_0\) are even. The degree-five coefficient then makes \(W_1\) divisible by \(2^{L+1}\), since \(W_2\) is even and \(U_2,V_2\) odd. Thus \(U_1,V_1\) have valuation L. The degree-three coefficient includes
\[
 W_0(U_1 V_2+U_2 V_1)=W_0\big((V_2-U_2)U_1+2U_2G_1\big).
\]
This has valuation exactly \(L+1\), since \(U_2+V_2=2G_2\) is divisible by 4 and \(U_2,V_2\) odd. Every other term has valuation at least \(L+2\), contrary to the coefficient being zero. Hence all the polynomials are even functions.

This too is impossible over the reals. In
\[
                  \gamma=P(1/\alpha+1/\beta)+1/(\alpha\beta)
\tag{1}
\]
each even quadratic \(\lambda(X^2+s)\) has \(\lambda,s>0\). Its contribution to the coefficient of \(X^{-2}\) from the P term at infinity is \((1+15s^2)/\lambda>0\); the final term starts only at \(X^{-4}\).

### The other row is not a finite-precision artifact

Take \(t=4,\ r=1,\ d=0,\ A=4\), and the seed modulo 32,768, coefficients in ascending order:
\[
 G=(24624,22064,5),\quad U=(8,5405,24221),\quad
 V=2G-U,\quad W=(18467,31616,27843).
\]
All seven residual coefficients are zero at this precision. The seven-variable Jacobian minor for \(G_0,G_1,G_2,U_0,U_1,W_0,W_1\) has determinant of valuation 4, verified in the code by exact central differences and integer determinant. Each individual variable occurs to degree at most two, so these differences are exact. Fix the remaining two coefficients and use Newton correction over the 2-adics. If the residuals have valuation at least \(k\ge15\), the adjugate gives a correction divisible by \(2^{k-4}\); the new residuals have valuation at least \(2(k-4)>k\), and the determinant valuation stays 4. Iteration converges to a genuine solution congruent to this seed modulo \(2^{11}\). This preserves the sign and \(v_2(U_0)=v_2(V_0)=3,\ v_2(W_0)=0\). Thus \(b(0)=U_0/8,\ C(0)=V_0/8,\ m(0)=W_0\) are integral units and \(F(0)\) is integral. This demonstrates local feasibility only.

## 2. Rational surface left for a global argument

Hereafter **d is reused for a root-sum difference**, not the valuation gap, which was zero in the surviving case. Write
\[
 \alpha=\lambda B_1,\quad\beta=\mu B_2,\quad
 B_i=X^2-r_iX+s_i,\quad
 H_i=r_i^3-2r_i s_i,\quad J_i=r_i^4-3r_i^2s_i+s_i^2 .
\]
A bar will mean a weighted average with weights \(1/\lambda,1/\mu\), divided by their sum. Comparing the \(X^{-1},X^{-2},X^{-3}\) coefficients in (1) gives
\[
       \overline H=0,\quad \overline J=-1/15,\qquad
       \overline{r(J+1/15)-sH}=0 .
\]
Indeed the reciprocal expansion uses the recurrence \(h_k=r h_{k-1}-s h_{k-2}\) starting at \(1,r\). In the surviving parity pattern, \(r_i\) are 2-units and \(s_i\) are divisible by 8 from the endpoint bound on \(W_0\), since it is odd. Also \(v_2(r_1-r_2)=1\): the numerator, up to sign, is \(2(G_1U_2-G_2U_1)\), with the bracket odd. Swap the two factors if needed to arrange \(d=r_1-r_2>0\).

Put
\[
 \eta=(s_1-s_2)/d,\qquad c=B_1(\eta)=B_2(\eta)>0,\qquad
 x_i=r_i-\eta,\quad u=x_1+x_2 .
\]
The three averages imply \(J_i+1/15=\eta H_i\) individually, by subtracting the second index times the first two zero-mean conditions in the last equation. Substitution gives
\[
 c r_i^2=(x_i^2-c)^2+1/15 .
\]
Subtract these two equations, then substitute back, to obtain
\[
 \boxed{\ \eta=\frac{u(u^2+d^2-6c)}{4c},\qquad
 \frac{16c}{15}=(u^2-c)\big[(u^2+d^2-4c)^2-4cd^2\big]\ .\ }
\tag{2}
\]

For reconstruction, \(P\bmod B_i=15H_i(X+\eta-r_i)\), and \(B_2-B_1=d(X-\eta)\). At a root of \(B_1\), one must have \(P\beta=-1\), and at a root of \(B_2\) one must have \(P\alpha=-1\). Thus
\[
 H_1>0>H_2,\quad
 \lambda=-1/(15dcH_2),\qquad \mu=1/(15dcH_1).
\]
Conversely these equalities and (2), with \(r_i=x_i+\eta,\ s_i=c+\eta x_i,\ x_i=(u\pm d)/2\) and both quadratics positive, make (1) a rational polynomial: the numerator \(Pg+1\) vanishes modulo both coprime monic quadratics. **Arithmetic endpoint integrality and a suitable positive integer A are still required** to get a formula in template T.

The useful valuation restrictions are
\[
 v_2(c)=t\ge4,\qquad v_2(d)=1,\qquad
 v_2(\eta)\ge3,\qquad u\ne0,\quad v_2(u)\ge t+3 .
\]
Indeed \(H_i\) are units, so the formulas for \(\lambda,\mu\) prove the first equality. For \(\eta\), the numerator of \(s_1-s_2\) up to sign is \(2(U_0G_2-G_0U_2)\), divisible by 16. If \(u=0\), then \(\eta=0\) and \(r=d/2\) obeys
\[
 (3r^2-2c)^2=5r^4-4/15 .
\]
At 3, an integral r gives odd valuation −1 on the right; a nonintegral r gives leading unit \(5\equiv2\bmod3\), also impossible for a square. Finally u is even at 2. If its valuation were 1, then \(u^2+d^2-6c\) would have valuation 3, contradicting the formula for \(\eta\). With valuation at least 2, this same bracket has valuation 2, giving \(v_2(u)\ge t+3\).

**Continuation point.** Solve or obstruct (2) with those inequalities and endpoint restrictions. One alternative form, with \(z=2\eta/u,\ U'=u/2,\ D'=d/2\), is
\[
 15\big((2z+5)U'^2-D'^2\big)
       \big((z+1)^2 U'^2+(z^2-5)D'^2\big)=(z+3)^2.
\]
It follows by eliminating \(c=(u^2+d^2)/(2(z+3))\). A solution of the local congruence filter alone does not settle this rational equation or establish an Egyptian triple.
