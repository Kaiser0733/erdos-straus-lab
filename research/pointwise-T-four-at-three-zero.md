# Global exclusion of the first exceptional 3-adic row (n=0)

16 December 2026. This note continues **pointwise-T-four-at-three.md**. It rules out its \(n=0\) case by rational arithmetic, positivity and a finite endpoint check. This is not a purely local exclusion: see the independent 3-adic example in **persistent-farey-T-split-three-pole.md**. It does not rule out the rows \(n\ge1\), or settle Erdős–Straus.

Use the all-quadratic T setup, surface, and notation of the previous note. In particular \(B=2^u3^v\) with \(u,v>0\). Suppress evaluation at 1 except when stated. Write
\[
 N=2^t,\quad t\ge4,\quad G=Ng(1),\quad W=G+N/16,\quad
 R=G/N,\quad w=W/N,\quad m_*=\min(\alpha,\beta),\quad
 \Delta=|1-C/a^2|.
\]
Here \(a,b,C,L,D\) are the integer surface coordinates and associated divisor from **pointwise-T-four-at-three.md**; \(b\) may have either sign since we orient by the 3-adic condition. The frontier and **adaptive-T-four-denominators.md** give \(G,W\) positive integers, G odd (the normalized polynomial for g reduces to \(T^2\) at 2), \(v_2(a)\ge t+2,\ v_2(C)=t-2\), and
\[
 \Delta=\frac{D}{a^2/\gcd(a^2,C)}\le\frac{D}{64N},\qquad
 \Delta>0
\]
by the surface equation. We have
\[
 m_*<K\frac{L^4}{a^2 b^2}\le K\frac{L^4}{16N^2 b^2},\qquad
 K=\tfrac45\ \text{always},\quad K=\Delta^2/25\ \text{if }\Delta<0.09
 \tag{1}
\]
by **pointwise-T-four-real.md**, exchanging the two quadratic labels to apply that estimate if needed.

## 1. Endpoint integers

The table for \(n=0\) gives \(k=2,\ l=1,\ e=0,\ v_3(D)=2\). By the 3-adic analysis, \(\alpha\equiv-1\bmod3,\ v_3(\beta)\ge5,\ v_3(\gamma)\ge-4\). Also \(v_3(G+N)=1\). Indeed, \(g(0)+1=\alpha(0)\beta(0)\gamma(0)\) is divisible by \(3^5\) by integrality of \(\gamma(0)\) and the Gauss bound on \(\beta\). The linear coefficient of g has valuation 1 since \(v_3(\lambda)=2,\ v_3(r_1)=-1\), and the quadratic coefficient has valuation 2. Thus \(3\mid W\) too.

If \(v_3(\gamma)\ge0\), then \(F,F',\gamma\) are integral at every odd prime and the ordinary exclusion applies, so assume \(v_3(\gamma)<0\). Since \(F=\gamma\beta-16\) is 3-integral, \(F'=\gamma\alpha-16\) has denominator at worst \(J=81\), and \(v_2(F),v_2(F')\ge3,\ v_2(\gamma)\ge t+3\), write
\[
 F=8f,\qquad F'=8j/J,\qquad \gamma=8NS/J
\]
with **positive integers** \(f,j,S\). The symbol \(j\) here is only an endpoint numerator. Positivity follows from \(F\alpha=1+16\beta\) and its companion. We obtain
\[
 NS=8(fj-4J),\qquad GS=Jf+j+4J,\qquad
 \alpha=\frac{j+2J}{NS},\qquad \beta=\frac{J(f+2)}{NS}.
 \tag{2}
\]
Indeed \(FF'=\gamma+256\); use the definitions of F and \(F'\) for the other formulas. Necessarily
\[
 v_3(S)<4,\quad v_3(j+2J)=v_3(S),\quad v_3(f+2)\ge 1+v_3(S).
 \tag{3}
\]

We also have
\[
 m_*\ge G/(4JNW).
 \tag{4}
\]
For instance if \(\alpha\le\beta\), then \(F'=(16\alpha+1)/\beta\le16+2/R\). In \(\alpha=(F'R-1)/(F'+16)\), the positive integer \(J(F'G-N)\) is divisible by 8, giving \(8/(JN(32+2/R))=G/(4JNW)\). If \(\beta\le\alpha\), use F instead.

## 2. Denominator bounds away from 3

Apply **adaptive-T-four-denominators.md** only at primes \(q\ne2,3\), where its endpoint assumptions hold. At each such q write \(l_q=v_q(L),\ e_q=v_q(b),\ h_q=v_q(D),\ \epsilon_q=v_q(15)\). Take \(D_2\) to have exponent \(h_q\) precisely when \(e_q,h_q>0\), zero in all other cases. In particular \(D_2\) is prime to 6. With \(W_0=W/3\) the bounds are
\[
 D_2\mid G,\qquad D\le 9 W_0^{2/3}D_2,\qquad
 L^4/b^2\le405 W_0^{2/3}/D_2.
 \tag{5}
\]
The constants are from \(v_3(D)=2,\ v_3(L^4/b^2)=4\), and the possible factor 5. A sharper, integral envelope for the final finite check is
\[
\begin{aligned}
 D_G&=\prod_{q\mid G} q^{\max(0,4\lfloor(v_qG+\epsilon_q)/4\rfloor-\epsilon_q)},\\
 D_W&=\prod_{q\mid W} q^{\max(0,4\lfloor(v_qW+\epsilon_q)/6\rfloor-\epsilon_q)},\\
 C_W&=\prod_{q\mid W} q^{2\lfloor(v_qW+\epsilon_q)/3\rfloor},
\end{aligned}
\qquad
 D_2\le D_G,\quad D\le 9D_WD_2,\quad
 L^4/b^2\le405 C_W/D_2 .
 \tag{6}
\]
All products omit 2 and 3. To check both displays, primes outside L contribute nothing to D and only nonpositive exponents to \(L^4/b^2\). For the remaining q, temporarily drop subscripts:

* \(e=0\) gives \(v_q(W)\ge6l-\epsilon,\ h\le4l-\epsilon\).
* \(e,h>0\) gives \(v_q(G)\ge h=4l-\epsilon,\ e\ge h\), hence \(4l-2e\le\epsilon-h\).
* \(e>0,h=0\) gives either \(4l-2e\le0\) or \(v_q(W)\ge6l-3e-\epsilon\).

These are exactly cases 1–3 of the denominator note at \(q\ne3\).

## 3. Uniform limits despite the pole

Combine (1), (4), (5), setting \(C_*=405J/4=8201.25\). Then
\[
 G D_2<C_* K w W_0^{2/3}.
\]
Using \(D_2\le G\) first and then using the last inequality directly gives respectively
\[
 \Delta<\frac{3\sqrt{C_*}}{64} w^{3/2}\sqrt K
       <4.25 w^{3/2}\sqrt K,\qquad
 \Delta<\frac{9 C_*}{64\cdot3^{4/3}}\frac{K w^{7/3}}{R N^{2/3}}
       <267\frac{K w^{7/3}}{R N^{2/3}}.
 \tag{7}
\]

If \(R\le1/52\), use \(w\le1/52+1/16\) in the first bound with \(K=4/5\). It gives \(\Delta<0.089\). Use \(K=\Delta^2/25\) in that same bound for a contradiction. Thus \(R>1/52\).

If \(N\ge2^{25}\), then \(\gamma\ge8N/J\). The relation \(FF'=\gamma+256\) gives
\[
 \alpha\le (1+256/\gamma)/8+16/\gamma,\qquad
 \beta\le J(1+256/\gamma)/8+16/\gamma.
\]
Hence \(R\le11\). For \(1/52\le R\le11\), \(w^{7/3}/R=(R+1/16)^{7/3}/R<26\) by checking the endpoints (the only interior stationary point is a minimum). The second bound of (7) now gives \(\Delta<0.054\), and using \(K=\Delta^2/25\) in that same bound gives a contradiction. Therefore \(4\le t\le24\).

Finally either \(f\le20\) or \(j\le20J\). Otherwise
\[
 R=\frac{Jf+j+4J}{8(fj-4J)}
 <\frac{1/20+1/20+1/100}{8(1-1/100)}
 <1/52.
\]

## 4. Exact finite check

The two branches enumerate divisors, not unbounded pairs. From (2),
\[
 S(fG-N/8)=J(f+2)^2,\qquad
 S(jG-JN/8)=(j+2J)^2.
\]
Given t and f in the first branch, each positive divisor \(fG-N/8\) determines \(G,S\) and then j; in the second branch use j instead, and keep only \(f>20\). Retain exactly positive integer data with G odd before applying the inequalities.

Set \(M=\min(j+2J,J(f+2)),\ X=405C_W S,\ Y=16NM\). Then (1), (2), (6) give \(D_2 Y<KX\), so
\[
 D_2\le U:=\min\big(D_G,\lfloor(4X-1)/(5Y)\rfloor\big).
\]
If \(U<1\) this is impossible. If \(9D_WU/(64N)<0.09\), then the cusp estimate applies. In this case \(D_2Y<\Delta^2X/25\) and \(\Delta\le9D_WD_2/(64N)\) require
\[
 X(9D_W)^2U>25Y(64N)^2.
\]

Run **verify_T_four_at_three_zero.py** using ordinary Python 3 (no libraries outside the standard library; do not use -O). The checker calls G and j by H and g respectively. It finds **3,330** positive candidates with odd G; the successive exclusions are 735 by the bound on R, 1,771 by \(v_3(G+N)=1,\ 3\mid W\), 479 by (3), 302 by \(U<1\), 43 by the cusp, leaving **zero**. Thus the first exceptional row is excluded globally. 