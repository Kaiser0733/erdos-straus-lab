# A genuine 3-adic pole in the unresolved fourth-root T row

16 December 2026. **Local feasibility only.** This is a concrete obstruction to replacing the applicable 3-adic endpoint 0 by endpoint 1 when \(3\mid B\). It is not a rational or real-positive formula, not a simultaneous local-global lift, and not an Egyptian-fraction solution.

Let \(P(T)=1+15T^4\). We give quadratic polynomials \(\alpha,\beta,\gamma\) over \(\mathbb Q_3\) with
\[
 \alpha\beta\gamma=P(\alpha+\beta)+1,\qquad
 F=\gamma\beta-P,\qquad F'=\gamma\alpha-P .
\]
With the constant \(A=1\), every original parameter is 3-integral at the applicable endpoint \(T=0\); nevertheless both \(\gamma(1)\) and \(F'(1)\) have exact valuation \(-4\).

## A simple Hensel root

Use integers \(a=1,\ b=-25,\ L=12\) in the all-quadratic surface of the frontier. Let \(h\) be the unique 3-adic root reducing to 2 modulo 3 of
\[
 f(h)=256-642944h-112140h^2-2160h^3.
\]
It exists since \(f\equiv1+h\bmod3\). The root satisfies \(h\equiv21908\bmod3^{10}\), checked by substitution; in particular \(h\equiv38\bmod81\). Set \(C=1-9h\). Indeed with \(Z=(a^2+b^2-4C)^2-4Cb^2\),
\[
 Z/3=128128+22428h+432h^2,\qquad
 C L^4=15(a^2-C)Z
\]
is equivalent to \(f(h)=0\).

For explicit coefficients put
\[
 u=\frac{2a}L,\quad d=\frac{2b}L,\quad c=\frac{4C}{L^2},\quad
 \eta=\frac{u(u^2+d^2-6c)}{4c},\quad x_i=\frac{u\pm d}{2},\quad
 r_i=x_i+\eta,\quad s_i=c+\eta x_i,\quad H_i=r_i(r_i^2-2s_i).
\]
Use the plus sign for \(i=1\). Then
\[
 \lambda=-\frac1{15dcH_2},\quad \mu=\frac1{15dcH_1},\quad
 \alpha=\lambda(T^2-r_1T+s_1),\quad \beta=\mu(T^2-r_2T+s_2),
\]
\[
 \gamma=15\left[
 \left(\lambda^{-1}+\mu^{-1}\right)T^2+
 \left(r_1/\lambda+r_2/\mu\right)T+
 (r_1^2-s_1)/\lambda+(r_2^2-s_2)/\mu\right].
\]
The standalone checker verifies the entire polynomial identity by exact rational arithmetic modulo \(f(h)\); it does not assume that the frontier reconstruction was correct. The nonzero rational denominators follow from their fixed valuations on the Hensel residue class.

## Certified orders

Expand numerators and denominators of each displayed rational function at \(h=21908+3^{10}t\). For each one used below, every nonconstant coefficient has strictly larger 3-adic valuation than its constant term. Thus the values below are certified for **all** such 3-adic \(t\), not estimates from evaluating one approximate root:
\[
\begin{array}{c|rrr}
 &\alpha&\beta&\gamma\\\hline
 T=0&0&5&3\\
 T=1&0&5&-4
\end{array}
\]
The leading coefficients of \(\alpha,\beta\) have valuations 2 and 5; the constant, linear, and leading coefficients of \(\gamma\) have orders \(3,-4,-4\). At 0, \(F,F'\) are units since \(P(0)=1\). At 1, \(v_3(F)=0,\ v_3(F')=-4\), consistent with unramified choice \(A=1\) at 3 and the other conditions at 0. The primary at-three note calls this the row \(e=0,n=0,k=2,l=1\).

This closes the narrow question of whether a pole in that local classification is real: yes, over \(\mathbb Q_3\). It prevents an argument that uses only the 3-adic polynomial identities and integral endpoint 0 to claim endpoint 1 is integral. It does not supply a rational point meeting the real positivity, other-prime conditions, or infinite integer progression requirements. To replay, run the companion Python file with SymPy installed and assertions enabled.
