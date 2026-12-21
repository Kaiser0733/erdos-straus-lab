# Split-prime corollary: replacing the real condition by a factor test

16 December 2026. This uses **pointwise-T-four-one-sided.md**, **adaptive-T-four-away.md**, and the elementary real inequality in **adaptive-T-four-escape.md**. It is still a restriction on the last all-quadratic fourth-root T row, not on Erdős–Straus itself.

## A necessary pair of arithmetic witnesses

Suppose the exceptional branch survives; by the zero-index exclusion \(n\ge1\). Use all the notation of the one-sided note **without** assuming \(M_Y=1\) or \(\beta(1)\ge1\). In particular \(M=M_XM_Y,\ A=A_*\) is the reduced prime-to-6 denominator, \(a,b,C,L\) the surface integers, \(Q=3^k,\ m=\min(k,3n+1)\ge2n+2\), and \(P_5=\gcd(5,M)\). Write \(\alpha,\beta\) for the values at 1.

Define
\[
 \mathcal S=\{q>5\ \text{prime}: q\equiv1\bmod4,\quad
                       x^4\equiv-15\bmod q\text{ is solvable}\},
\quad C_{\mathcal S}=\prod_{q\in\mathcal S}q^{v_q(C)},
\]
\[
 R=\prod_{q\nmid6L}q^{\max(0,v_q(A)-v_q(a)-v_q(b))}.
\]

1. If \(M_Y=1\), then
\[
 \boxed{\qquad C_{\mathcal S}^4\ \ge R^2\
                   >\frac{20 Q M H^2}{3P_5}.\qquad}       \tag{1}
\]
In particular \(C\) must have a prime divisor in \(\mathcal S\). This rules out a candidate with \(M_Y=1\) and no such divisor **regardless of the size of \(\beta\)**. A simple sufficient condition for \(M_Y=1\) is that every prime \(q\ne3\) dividing L has \(2v_q(L)\le v_q(b)\). Another is that Y is squarefree: the mixed note gives \(M_Y^3/\gcd(5,M_Y)\mid Y\).
2. Across all branches,
\[
 \boxed{\quad 3^m < 2^{25} M_Y^{12}
   \left(18+\frac{3P_5 R^2}{20 M H^2}\right).\quad}        \tag{2}
\]
Thus the prime factor obstruction is complementary to the exponential escape bound: in the absence of these exceptional denominator prime powers, \(M_Y\) must itself grow exponentially in n.

## Proof

By the away classification, a prime contributing to R has \(q>5,\ d=v_q(C)>0,\ v_q(b)=0\). If \(v_q(a)\ge d\), the only possible contribution requires \(v_q(a)=d,\ v_q(A)=2d,\ E^2\equiv-b^2\bmod q\), with \(L^4\equiv-15b^4\bmod q\). This gives both conditions for \(\mathcal S\). Otherwise we must have \(v_q(a)=0,\ q\mid a^2+b^2,\ L^4\equiv60a^4\bmod q\). Again \(-1\) is square, say \(i^2=-1\), and \((1+i)^4=-4\). Thus \((L/(a(1+i)))^4=-15\bmod q\). In all cases the exponent in R is at most \(2d\), so \(R\mid C_{\mathcal S}^2\).

Combining the definition of R with \(v_q(A)\le v_q(b_*)\) at \(q\mid L,\ q\ne3\) and \(4N\mid a\) gives
\[
 A\le \frac{|a|b_*R}{4N}.
\]
The mixed note yields
\[
 \alpha\beta=\frac{Q^3XY}{3N^2A^2}
 \ge\frac{16Q^3 M^3}{3a^2 b_*^2 P_5 R^2},\qquad
 \min(\alpha,\beta)<\frac{4Q^2 M^2}{5a^2 b_*^2H^2}.
\]
Therefore
\[
 \max(\alpha,\beta)>\frac{20 Q M H^2}{3P_5 R^2}.           \tag{3}
\]
When \(M_Y=1\), the one-sided exclusion says \(\beta<1\); then \(\alpha=(1+16\beta)/(8f)<1\) as \(8f+1\) is divisible by \(3^m\ge81\). Hence (1).

For the second assertion, if \(\beta<1\) we again have \(\alpha<1\), so (3) already gives \(3P_5R^2/(20M H^2)>Q\ge3^m\). Otherwise \(\beta=\max(\alpha,\beta)\) and \(\alpha/\beta\le17/(3^m-1)\). The elementary real bound \(\beta<2^{25}M_Y^{12}(1+\alpha)\) gives
\[
 1<2^{25}M_Y^{12}\left(\frac{3P_5 R^2}{20 QM H^2}
                       +\frac{17}{3^m-1}\right).
\]
Multiply by \(3^m\) and use \(17\cdot3^m/(3^m-1)<18\). This proves (2).
