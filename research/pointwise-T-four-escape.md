# The exceptional fourth-root T row: an effective exponential escape condition

16 December 2026. **Partial method theorem, not a nonexistence proof.** This is an \(n\)-uniform restriction in the outstanding all-quadratic T case for \(B=2^u3^v,\ u,v>0\). The letters below continue **pointwise-T-four-mixed.md**. The proof uses **adaptive-T-four-away.md** and the effective fixed-index note **persistent-farey-T-three-effective-finiteness.md**, as well as one explicit two-logarithm theorem.

## Statement

Let \(n\ge1\) be the exceptional index from **pointwise-T-four-at-three.md**. Put
\[
 \tau=\alpha(1)\gamma(0)>0,\quad
 D_*=M_Y^3,\quad U_* =D_*\tau,\quad V_*=\max(D_*,U_*).
\]
Here \(M_Y\) is the part of the auxiliary integer M assigned to the 3-adically small quadratic \(\beta\), not a freely chosen bound. The mixed-endpoint inequalities, in their divisibility form, show \(U_*\) is a positive integer. We prove
\[
 \boxed{\quad n<50000(240\log2+54\log V_*) .\quad} \tag{1}
\]
Logs are natural. Thus, in any unbounded sequence of exceptional indices, these integers must eventually grow at least exponentially in n. In particular, fixing an upper bound on \(M_Y\) and a strictly positive lower bound on \(\beta(1)\) gives **effective finiteness across all n**. We do not establish either bound unconditionally; the constants are deliberately loose.

## 1. Bounding \(M_X\) using a polynomial in \(\tau\)

The mixed note gives, with \(P_5=\gcd(5,M_XM_Y)\),
\[
 U_*=\frac{X\gamma(0)M_Y^3}{NA_*}
      \ \ge\ \frac{4 b_* P_5^2 X}{M_X^3}\ \ge\ 4 b_*.
 \tag{2}
\]
These are also integer divisibilities, using \(M_X^3/\gcd(5,M_X)\mid X\). In particular \(b_*\le U_*\), \(X\le U_* M_X^3\).

Consider a prime \(q\mid M_X\), necessarily \(q\ne2,3\). Write \(l=v_q(L), e=v_q(b), d=2l-e>0,\ \delta=\min(l,d)\ge d/2,\ \epsilon=v_q(15)\). Recall that \(\alpha\) has Gauss valuation \(r=3d-\epsilon\) equal to its leading coefficient valuation and \(\beta\) has Gauss valuation zero. Use the scaled local notation \(R_\pm=E+a\pm b,\ S_\pm=4C+E(a\pm b),\ E=L\eta\); the plus sign denotes the monic quadratic underlying \(\alpha\).

Normalized degree gives \(v_q(R_+)\ge l,\ v_q(S_+)\ge2l\), so E is a unit by \(4C=E^2-E R_++S_+\). Hence \(v_q(S_-)=e,\ v_q(R_-)\ge\min(e,l)\). Since \(\beta\) is proportional to \(L^2T^2-LR_-T+S_-\), its coefficients of positive degree are divisible by \(q^\delta\). Moreover \(F(1)\alpha(1)=1+16\beta(1)\) and integrality of \(F(1)\) imply
\[
 \beta(T)\equiv-1/16\pmod{q^\delta}.
\]
As \(F'=\gamma\alpha-P\) is coefficientwise integral and \(F'\beta=1+P\alpha\), we get
\[
 \gamma(T)\alpha(T)\equiv15(T^4-1)\pmod{q^\delta}. \tag{3}
\]

Write \(B_1=\alpha/\lambda\) monic, and \(\Gamma=\gamma\lambda/q^\epsilon\). Both are integral at q, since \(\nu_q(\gamma)=\epsilon-r\). Also \(v_q(\Gamma(1))\ge r-\epsilon\) by endpoint integrality. If \(\delta>\epsilon\), divide (3) by \(q^\epsilon\) and work modulo \(q^{\delta-\epsilon}\). Then \(\Gamma B_1=c(T^4-1)\) with \(c=15/q^\epsilon\) a unit. Thus \(\Gamma=c(T-1)(T-s)\), and \(s\) solves \((s+1)(s^2+1)=0\). The factors cannot both vanish modulo q, so either \(s=-1\) or \(s^2=-1\) in this ring. In the first case \(B_1=T^2+1\); in the second \(B_1=(T+1)(T+s)\). Therefore
\(\tau=q^\epsilon\Gamma(0)B_1(1)\) is congruent to \(-30\) or \(30(s-1)\) modulo \(q^\delta\) respectively. In the second case one can lift s arbitrarily through \(\epsilon\) more digits for this expression, since \(q^\epsilon\mid30\). Consequently
\[
 v_q((\tau+30)((\tau+30)^2+900))\ge\delta.
\]
Indeed the second factor in the second case is divisible by \(q^\delta\) because \(s^2+1\equiv0\bmod q^{\delta-\epsilon}\). If \(\delta=\epsilon=1\), the same assertion follows from \(5\mid\tau\) at this prime, by the integral expression for \(\Gamma\).

As \(q\nmid D_*\), this proves
\[
 M_X\mid \left((U_*+30D_*)\big((U_*+30D_*)^2+900D_*^2\big)\right)^2.
\]
The integer in the outer square is positive and at most \(31\cdot1861 V_*^3<2^{16} V_*^3\), so
\[
 M_X<2^{32}V_*^6,\qquad X<2^{96}V_*^{19}. \tag{4}
\]

## 2. Bounding \(A_*\) by the same two integers

At \(q\mid L,\ q\ne3\), the part of \(A_*\) at this prime divides \(b_*\). Now take \(q\nmid6L\), and set \(h=v_q(A_*)>0,\ m=v_q(C)\). If \(h\le v_q(b)\), this part again divides \(b_*\). For the rest use **adaptive-T-four-away.md**. In all remaining cases \(q\ne5\), \(b\) is a unit and the root data \(r_i=R_i/L,\ s_i=S_i/L^2\) are q-integral.

Put \(B_i(T)=T^2-r_iT+s_i\). By the Laurent formula one has
\[
 \tau\equiv15\big[(r_1^2-s_1)B_1(1)-(r_2^2-s_2)B_2(1)\big]
       \pmod{q^h}. \tag{5}
\]
In fact the first summand is exact and in the second we replace \(\alpha(1)/\mu\) by \(-B_2(1)\): their difference is \(g(1)/\mu\), divisible by \(q^h\) since \(\beta(1)=\mu B_2(1)\) has valuation \(-h\).

* **\(m=0\).** The away classification gives \(r_1=-r_2=b/L=:r,\ s_1=s_2=r^2/2,\ 15r^4=4\) modulo \(q^h\). Thus \(\tau\equiv-15r^3\) and \(\tau^4\equiv960\bmod q^h\).
* **\(m>0,\ E\equiv L\bmod q\).** Then \(h\le m/2\); the original difference formula for \(\gamma(0)\) in the away note gives \(v_q(\gamma(0))\ge m\). Hence \(v_q(\tau)\ge h\).
* **\(m>0,\ v_q(a)=m,\ h=2m\).** Work modulo \(q^m\) and put \(\theta=E/L,\ i=b/E\). The away note gives \(i^2=-1,\ \theta^4=-1/15\). We have \(r_{1,2}=(1\pm i)\theta,\ s_{1,2}=\pm i\theta^2\); hence \(r_i^2=2s_i\) for each index. Formula (5) gives \(\tau=30i\theta^2(1-\theta)\), so \(\tau^2=60(1-\theta)^2\).
* **\(m>0,\ v_q(a)=0,\ h=2m\).** Again work modulo \(q^m\). Interchange the indices and the sign of b if necessary, only changing the sign of the right side of (5). Then \(E=-(a+b)\), and \(i=b/a,\ \theta=E/L\) satisfy \(i^2=-1,\ \theta^4=-1/15\). In particular
\[
 r_1=0,\ s_1=-\theta^2,\qquad r_2=(1+i)\theta,\ s_2=i\theta^2 .
\]
Thus \(\tau=\pm15(1-i)\theta^2(1-\theta)\), giving \(\tau^4=-900(1-\theta)^4\).

Define integer polynomials
\[
 \begin{aligned}
 H_1(Z)&=Z^4-960,\\
 H_2(Z)&=\operatorname{Res}_T(15T^4+1,\ Z^2-60(1-T)^2),\\
 H_3(Z)&=\operatorname{Res}_T(15T^4+1,\ Z^4+900(1-T)^4).
 \end{aligned}
\]
The resultant is the determinant of the Sylvester matrix. It is an integer-polynomial combination of its two input polynomials in T, so a common root modulo a prime power makes the resultant divisible by that prime power. The degrees are \(4,8,16\) respectively. None vanishes at positive rational \(\tau\): 960 is not a rational fourth power, and for a complex root \(\theta\) of \(15T^4+1\), \(1-\theta\) has positive real part strictly greater than its nonzero imaginary part in absolute value (both components of \(\theta\) have absolute value \(60^{-1/4}<1/2\)). Thus \((1-\theta)^2\) is not real, and \((1-\theta)^4\) is not negative real.

Write \(H_i^*=D_*^{\deg H_i}H_i(U_*/D_*)\). The four cases above imply
\[
 A_* \mid b_* U_* H_1^*(H_2^*)^2(H_3^*)^2 .
\]
Indeed \(q\nmid D_*\) at the primes in this section, and the two last cases supply a divisor \(q^m\) where \(h=2m\). From the product formula for the resultants, using \(|1-\theta|<2\),
\[
 |H_1^*|\le961 V_*^4,\quad
 |H_2^*|\le15^2\,241^4 V_*^8,\quad
 |H_3^*|\le15^4\,14401^4 V_*^{16}.
\]
Since those numerical coefficients are smaller than \(2^{10},2^{40},2^{72}\) respectively, we get
\[
                  A_*<2^{234} V_*^{54}. \tag{6}
\]

## 3. Two logarithms force exponential growth

For \(n\ge1\), the table of **pointwise-T-four-at-three.md** gives \(k\ge2n+2,\ l=v_3(L)=3n+1\). We have
\[
 v_3(X+2^t A_*)\ge2n+2
\]
because \(\alpha(0)+1\) is divisible by \(3^{3k-1}\) (use \(g(0)+1=\alpha(0)\beta(0)\gamma(0)\)), and the linear and quadratic coefficients of \(\alpha\) have valuations l and k. Both X and \(A_*\) are 3-units. The explicit cutoff in **persistent-farey-T-three-effective-finiteness.md** implies \(t\le1000n\), by \(k\le8n,\ v_3(D)\le10n,\ J=3^{3k-2}\), and \(\log_2 3<2\).

Use [Y. Bugeaud, *Linear Forms in Two m-adic Logarithms and Applications to Diophantine Problems*, Compositio Math. 132 (2002), Theorem 3, pp. 140–141](https://doi.org/10.1023/A:1015825809661). Apply it with \(m=3\), bases \(2,-X/A_*\), exponents \(t,1\), auxiliary \(g=2\), parameter \(\mu=4\), \(A_1=3,\ A_2=2^{240} V_*^{54}\). The rational bases are units at 3, their squares are 1 modulo 3, the first base is not \(\pm1\), and the difference is nonzero. No multiplicative independence assumption is necessary in this theorem. The height bounds follow from (4), (6). Put \(H=\log A_2\); the theorem gives
\[
 2n+2\le v_3(2^t+X/A_*)\le
 134 H\big(5+\log(1+t/H)\big)^2
\]
using \(134/(\log3)^3<134\) and \(4\log3<5\).

If \(y=H/n\le1/50000\), this would give
\(2<134y(5+\log(1+1000/y))^2\).
The right side is increasing in y (differentiate, noting the quantity inside the square exceeds 2), and at \(1/50000\) it is less than \(134\cdot23^2/50000<2\). This proves (1).

### What remains

The mixed note gives \(\tau<96+171/\beta(1)\) in both real regions. Thus bounded \(M_Y\) and a positive lower bound for \(\beta(1)\) force bounded \(V_*\), so (1) and the effective fixed-index boxes give the stated finiteness. More quantitatively,
\[
 V_* \le 96M_Y^3+2565 N A_*/Q^3
\]
by \(Y\ge M_Y^3/5\). This leaves a genuine escape route through sufficiently large \(M_Y\) or sufficiently small \(\beta(1)\). Neither the polynomial constraints above nor this bound eliminate that route.
