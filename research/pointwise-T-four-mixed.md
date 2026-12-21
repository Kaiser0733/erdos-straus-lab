# Fourth-root T: the prime factors of L and a mixed-endpoint inequality

16 December 2026. **Necessary conditions only.** This supplements **adaptive-T-four-away.md**, **adaptive-T-four-denominators.md**, and **pointwise-T-four-at-three.md**. It applies to the exceptional 3-adic row with base \(2^u3^v,\ u,v>0\). The subcase \(n=0\) has a separate exclusion in **pointwise-T-four-at-three-zero.md**; no exclusion of all \(n\ge1\) is claimed here.

In the surface notation of those notes, use
\[
 N=2^t,\quad G=Ng(1),\quad W=G+N/16,\quad Q=3^k,\quad
 A_*=\prod_{q\nmid6} q^{\max(0,-v_q(\alpha(1)))}.
\]
So \(A_*\) is the prime-to-6 part of the **reduced** denominator, the same for \(\alpha(1)\) and \(\beta(1)\) since \(g(1)\) is integral at every odd prime. It divides the prime-to-6 part of the template integer A, not necessarily equal to it. Thus the following are still positive integers:
\[
 X=N A_*\alpha(1),\quad Y=3N A_*\beta(1)/Q^3,\quad
 U=\frac{Q^3\gamma(1)}{72N A_*^2},\quad
 3XYU=2W.
\]
Indeed the integrality assertions at 2 and 3 are unchanged from §5 of **pointwise-T-four-at-three.md**, and replacing the old odd part by \(A_*\) only helps in U.

## 1. Prime-by-prime factors

For \(q\ne2,3\) put \(l=v_q(L), e=v_q(b), h=v_q(D), \epsilon=v_q(15)\), with \(D=|a^2-C|/\gcd(a^2,C)\). Set
\[
 d_q=\max(2l-e,0),\qquad
 c_q=\begin{cases}
 e-4l+\epsilon & l>0,\ e>0,\ h>0,\\
 \max(e-2l,0) &\text{otherwise}.
 \end{cases}
\]
Write \(M=\prod q^{d_q}\), \(b_*=\prod q^{c_q}\), and \(P_5=\gcd(5,M)\). The first case in \(c_q\) is nonnegative by the ordinary local denominator lemma at that prime. Every q with \(d_q>0\) will be assigned to one factor of \(M=M_X M_Y\), with the factors coprime. Then
\[
 X\ge \frac{M_X^3}{\gcd(5,M_X)},\qquad
 Y\ge \frac{M_Y^3}{\gcd(5,M_Y)},\qquad
 \boxed{\ \gamma(0)\ \ge\ \frac{4NA_* b_* P_5^2}{M^3}\ }. \tag{1}
\]
In fact each inequality is integer divisibility after clearing the displayed denominator, not just an ordering. The easier auxiliary bounds are
\[
 v_q(A_*)\le c_q\quad(q\mid L,\ q\ne3),\qquad
 b_*=\frac{Q M|b|}{L^2 H},\qquad
 H=\prod_{\substack{q\mid L,\ q\ne3\\e>0,\ h>0}}q^{2l-\epsilon}.
\]
The last identity is termwise, using \(2v_3(L)-v_3(b)=k\).

### Proof

At \(q\nmid6L\), the final result of **adaptive-T-four-away.md** is \(v_q(\gamma(0))\ge v_q(A_*)+e\). At 3 we have integrality of \(\gamma(0)\), and the surviving frontier at 2 gives \(v_2(\gamma(0))=t+2\).

Now take \(q\mid L,\ q\ne3\) and use the ordinary local denominator lemma at this prime only. Write \(v=v_q,\ \nu\) for the Gauss valuation. The variables \(R_i,S_i,T_i,E,M_i\) in the rest of this section are those of the local denominator lemma (in particular \(E=L\eta\), not the integer M above). Put \(V_i=R_i^2-S_i\), so
\[
 L^8\gamma(0)=1800 b C(T_+V_- - T_-V_+).
 \tag{2}
\]

* If \(e<2l\), the case \(h>0,e>0\) is excluded by \(e\ge4l-\epsilon\) in that case. Thus either case 1 or 3 of the denominator lemma applies. One of \(\alpha,\beta\) has Gauss valuation \(r\ge6l-3e-\epsilon=3d_q-\epsilon>\epsilon\), and the other has Gauss valuation zero and is a unit at 1. For example if \(\alpha\) has positive valuation, assign q to \(M_X\); otherwise assign it to \(M_Y\). We have \(v(A_*)=0\) and \(v(X)\ge r\) or \(v(Y)\ge r\), respectively. Also \(\nu(\gamma)=\epsilon-r\), by the same lemma (one can use \(F=\gamma\beta-P\) when \(\alpha\) is small). For (1) we need a lower, not an upper, bound on this valuation, so we check exactness below.
  
  If \(e=0\), the unit \(T_j\) used in the proof of case 1 makes the leading coefficient valuation exactly \(6l-\epsilon\). If \(0<e<2l\), the \(T_j\) in case 3 has valuation exactly \(2e\), yielding leading coefficient valuation exactly \(6l-3e-\epsilon\). The lemma proved that the positive Gauss valuation equals the leading coefficient valuation. Hence \(r=3d_q-\epsilon\) and \(v(\gamma(0))\ge 2\epsilon-3d_q\).
* If \(e,h>0\), case 2 of that lemma gives \(v(A_*)=e-4l+\epsilon=c_q\). The two signs agree modulo \(q^e\) in (2), so \(v(\gamma(0))\ge2e+2\epsilon-8l=2c_q\).
* It remains to take \(h=0,\ e\ge2l\). Write \(D_0=a^2-4C\). Then \(v(Z)=4l-\epsilon\) and \(Z=(D_0+b^2)^2-4Cb^2\). The case \(\epsilon=1\) is impossible by parity since \(2e>4l-1\). Otherwise \(v(D_0)\ge2l\). Since \(E=-a+a(D_0+b^2)/(2C)\), both \(R_i,S_i\) are divisible by \(q^{2l}\). Thus \(v(T_i)\ge4l\) and \(v(M_i)\ge2l\).
  
  At least one \(T_i\) has valuation exactly \(4l\). Otherwise \(J_i-E T_i=-L^4/15\) forces \(v(S_i)=2l\) for both i, whence \(v(R_i)>2l\) for both i. Their difference forces \(e>2l\) and their average forces \(v(D_0)>2l\), contradicting \(v(Z)=4l\). This proves \(v(A_*)\le e-2l\) by the endpoint formulas, since one such bound suffices when g is integral. Finally \(v(T_+-T_-)\ge e+2l,\ v(V_+-V_-)\ge e\) by subtraction. The difference in (2) has valuation at least \(e+4l\), giving \(v(\gamma(0))\ge2e-4l=2c_q\).

This proves (1).

## 2. Real comparison

Again use \(z=|a|/\sqrt C\) and the normalized real variables \(y,p,h,\xi_i,R_i,S_i,F_i,\mathcal H_i\) from **pointwise-T-four-real.md**. These are different from the local variables above; the normalization includes the prescribed reflection when \(u<0\). All conclusions below respect either assignment of the two quadratics to the 3-adic labels.

If \(z<1\), one has \(r_i^2>2s_i\) for each monic quadratic by \(F_i>0\). Thus \(r_i^2-s_i>r_i^2/2\), and \(1+r_i\ge-r_i^2/4\) gives
\[
 \gamma(0)<2\gamma(1)
\]
by the Laurent formula
\(\gamma(T)=15\sum_i(T^2+r_i T+r_i^2-s_i)/\lambda_i\), with \(\lambda_i\) the respective positive leading coefficients. Hence by \(F(1)\ge8\), which gives \(\alpha(1)\le2\beta(1)+1/8\),
\[
 \alpha(1)\gamma(0)<96+6/\beta(1). \tag{3}
\]

If \(z>1\), I claim \(s_i>1/\sqrt{45}\). Indeed \(s_i=S_i/p^2\); we have \(R_1>R_2>0,\ F_1>0>F_2\), and
\[
 p^4/15=h R_i F_i-(R_i^4-3R_i^2 S_i+S_i^2).
\]
When \(hF_i\le0\), the right side is at most \(5S_i^2/4\) by completing a square. When \(h>0,\ i=1\), we have \(h<R_1\), so it is at most \(R_1^2 S_1-S_1^2<3S_1^2\) by \(R_1^2<4S_1\).

For \(h<0,\ i=2\), we need \(\xi_2<1\). Otherwise \(z>2,\ y\le z-2,\ z^2+y^2<6\). In this range \(F_1=(z+y)^2/4+z^2(z^2+y^2-6)^2/16-2\) is increasing in y: its derivative is \((z+y)/2+zyh\), positive since \(zy(6-z^2)\le z(z^2-4)(6-z^2)/4\le\sqrt6/4<2\). For \(2<z\le1+\sqrt2\), evaluation at \(y=z-2\) gives
\[
 F_1=(z-2)(z^2-2z-1)(z^3-z-2)/4\le0.
\]
For \(1+\sqrt2<z<\sqrt6\), evaluate at \(y=\sqrt{6-z^2}\); then \((z+y)^2\le8\) and again \(F_1\le0\). Both contradict \(F_1>0\). Thus \(0<-h<\xi_2<1\), so \(S_2=1-\xi_2^2+\xi_2R_2>|h|R_2\). Consequently
\[
 p^4/15\le S_2(2S_2-R_2^2)-(R_2^4-3R_2^2 S_2+S_2^2)
 \le2 S_2^2 .
\]
This proves the claim.

Write \(\rho_i=(1-r_i+s_i)/s_i\) using the original signed \(r_i\). The claimed bound and \(|r_i|<2\sqrt{s_i}\) imply \(\rho_i<1+2\sqrt[4]{45}+\sqrt{45}<13\). Evaluating \(\gamma(0)=(1+\alpha(0)+\beta(0))/(\alpha(0)\beta(0))\) now yields
\[
 \alpha(1)\gamma(0)=\rho_\alpha+\rho_\beta\,\alpha(1)/\beta(1)
                      +\rho_\alpha\rho_\beta/\beta(1)
 <39+171/\beta(1). \tag{4}
\]

## 3. Consequence

By (1), \(\alpha(1)\gamma(0)\ge4 b_* P_5^2/(\gcd(5,M_X)M_Y^3)\). In particular **if \(\beta(1)\ge1\)**, then
\[
 b_*<26M_Y^3\quad(z<1),\qquad b_*<53M_Y^3\quad(z>1).
\]
These particular constants require the indicated lower bound on \(\beta(1)\); for general positive \(\beta(1)\) use (3) or (4). There is no assumption that the smaller real quadratic is always the one divisible by 3.