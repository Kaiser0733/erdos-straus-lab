# Effective global finiteness at each exceptional index

16 December 2026. **Joint Farey/Pointwise refinement of the fixed-index finiteness argument.** It supersedes the weaker Roth-based cutoff with elementary, explicit bounds. This is a partial method-limit theorem, conditional on the established frontier, real-estimate, exceptional local classification, and ordinary odd-prime denominator package. It does not give a uniform cutoff across \(n\) or exclude all remaining points. No Erdős–Straus claim.

Use the residual all-quadratic fourth-root T template, \(P=1+15T^4,\ B=2^u3^v,\ u,v>0\), and its positive endpoint data. Fix an exceptional index \(n\) and branch of **pointwise-T-four-at-three.md**, hence fixed \(k\) and \(h=v_3(D)\). Write \(Q=3^k,\ J=3^{3k-2},\ N=2^t,\ W=G+N/16\). The 3-part of \(L^4/b^2\) is \(Q^2\). As in the weak fixed-index note, if \(\gamma(1)\) is 3-integral the earlier ordinary proof applies; otherwise
\[
 F=8f,\quad F'=8j/J,\quad \gamma(1)=8NS/J,
 \qquad f,j,S\in\mathbb Z_{>0},\qquad
 m_*=\min(\alpha(1),\beta(1))\ge G/(4JNW).
\]
All other odd-prime assumptions of the ordinary package hold at 1, since only 2 and 3 divide the base. No assertion is made for \(5\mid B\).

## 1. Improve the \(D_W\) exponent from \(2/3\) to \(1/2\)

This is the key extra observation. Fix odd \(q\ne3\) with \(l=v_q(L)>0\) and \(e=v_q(b)=0\), and put \(\epsilon=v_q(15)\). Use the ordinary local notation with \(C\) a q-unit, \(E,R_i,S_i\) q-integral, and \(M_i(X)=L^2 X^2-LR_i X+S_i\). The ordinary case \(e=0\) finds one of the two polynomials \(\alpha,\beta\) of positive Gauss valuation. That polynomial retains normalized degree 2 and gives \(v_q(W)\ge6l-\epsilon\). The crucial extra consequence of normalized degree 2 is that its corresponding \(M_i\) has minimum coefficient valuation \(2l\), so
\[
 v_q(R_i)\ge l,\qquad v_q(S_i)\ge 2l.
\]
With \(K_0=4C\) and \(Q_i=(R_i-E)^2-K_0=R_i^2-ER_i-S_i\), we have \(v_q(Q_i)\ge l\), and \(R_{\text{other}},Q_{\text{other}},K_0\) are q-integral. The exact surface identity
\[
                  2Z=Q_1Q_2+K_0 R_1R_2-L^4/15
\]
therefore gives \(v_q(Z)\ge l\); the last term has order \(4l-\epsilon\ge l\), including \(q=5\). Since \(C\) is a q-unit, the surface equation yields
\[
                  v_q(D)=4l-\epsilon-v_q(Z)\le3l-\epsilon
                        \le \tfrac12 v_q(W).
\]
This does not require any splitting analysis at q. The earlier cases with \(e>0\) are unchanged.

Consequently with \(D_2\mid G\) the ordinary divisor from primes with \(e>0,v_q(D)>0\), we have
\[
 D\le 3^h W^{1/2}D_2,\qquad
 L^4/b^2\le 5Q^2 C_W/D_2,\qquad C_W\le(5W)^{2/3}.
\]
The last inequality uses exactly the old upper product on \(L^4/b^2\); no improvement in that product is assumed. The factor 5 accounts for \(q=5\) in the ordinary estimate.

## 2. Explicit bound on \(N\)

If \(N<8J\), that itself is a bound. Otherwise \( \gamma(1)\ge8N/J\ge64\), and \(FF'=\gamma(1)+256,\ F\ge8,\ F'\ge8/J\) give
\[
 R:=G/N \le \frac{(1+J)(1+256/\gamma(1))}{8}+\frac{32}{\gamma(1)}
 \le J+1,\qquad w=W/N<J+2.
\]
Put \(\Delta=|1-C/a^2|>0\), and use the real estimate with \(K=\Delta^2/25\) for \(\Delta<0.09\), and \(K=4/5\) otherwise. In either band \(\Delta/\sqrt K\ge1/10\). The real estimate \(m_*<K L^4/(a^2b^2)\), together with \(a^2\ge16N^2\) and the lower bound for \(m_*\), gives
\[
             GD_2<\frac{5 J Q^2}{4}\,K\,w\, C_W.
\]
Also \(D_2^2\le GD_2\) and \(\Delta\le D/(64N)\). Combining with the improved bound on D gives
\[
 \frac{1}{10}\le \frac{\Delta}{\sqrt K}
 <\frac{3^h Q\sqrt J\,5^{5/6}}{128}w^{4/3}N^{-1/6}.
\]
Thus
\[
 \boxed{\quad
 N\le\max\left(8J,\ \left\lceil
 \frac{10^6\,5^5\,3^{6h}Q^6 J^3(J+2)^8}{128^6}
 \right\rceil\right).\quad}
\]
Everything here is a rational or integer operation after taking the sixth power; no Diophantine approximation theorem enters.

## 3. Effective bounds for all surface coordinates, not just \(N\)

Call the boxed integer \(N_{\max}\). Even for \(N<8J\), the same FF' estimates and \(\gamma(1)\ge8N/J\ge128/J\) show \(w\le (J+2)^2\). Put \(W_{\max}=(J+2)^2 N_{\max}\), so \(G,W\le W_{\max}\). Then \(D\le3^h W_{\max}^2=:D_{\max}\) by \(D_2\le G\). The two-sided \(m_*\) bound gives
\[
 \frac1{4J N_{\max}W_{\max}}\le m_*<
 \frac{20 Q^2 W_{\max}}{a^2},
 \qquad a^2<80J Q^2 N_{\max} W_{\max}^2.
\]
Here we used \(K\le4/5\) and \((5W)^{2/3}\le5W\). Therefore \(C\le(1+D_{\max})a^2\) is bounded. The real inequalities \(b/\sqrt C<4\) (using \(|b|\)) and \(L/(2\sqrt C)<6\) bound \(b,L\) too.

These are full effective finite boxes for the integral surface coordinates at each fixed branch and \(n\). If the template parameter \(A\) itself is counted, each fixed reconstructed \(\gamma\) also bounds it: for each prime q use \(A^2\mid\gamma(e)/4\) in the q-adic valuation at its applicable endpoint \(e\). Both endpoint values are positive nonzero rationals. Thus \(A^2\) divides the product of the positive reduced numerators of \(\gamma(0)/4,\gamma(1)/4\). This finiteness is theoretical; the bound is enormous and no enumeration of the \(n\ge1\) boxes or uniform control of \(n\) is claimed.

The companion Python 3 helper evaluates the exact integer box without searching it. For example, the e≥2 branch at n=1 gives t≤211 and a bound on |a| with 367 bits; these sizes illustrate why the cutoff is not a practical exhaustive check yet.
