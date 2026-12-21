# Global finiteness at each fixed exceptional 3-adic index

16 December 2026. **Method-limit result, conditional on the earlier reduction/real/ordinary denominator package.** In the residual all-quadratic fourth-root T row of **pointwise-T-four-at-three.md**, for each fixed exceptional index \(n\) and choice of branch, only finitely many values of the 2-adic index \(t\) can occur. There is no effective bound here for those \(t\), no uniform bound across \(n\), and no claim that any particular remaining row is fully empty. No novelty claim or Erdős–Straus theorem is implied.

We require \(B=2^u3^v,\ u,v>0\), so the applicable endpoint is 1 at every odd prime other than 3. Use the notation and hypotheses of the previous notes: \(Q=3^k\), \(N=2^t,\ t\ge4\), \(G=N(\alpha(1)+\beta(1)), W=G+N/16\), \(R=G/N\); \(a,b,C,L,D,D_2\) are the integer surface quantities, and \(\Delta=|1-C/a^2|>0\). Fix an exceptional local row and its index \(n\), hence \(k,h=v_3(D)\) are fixed and \(v_3(L^4/b^2)=2k\). If \(\gamma(1)\) is 3-integral, the earlier ordinary proof applies, so consider the pole case. Its order is at most \(3k-2\); put \(J=3^{3k-2}\). As before
\[
 F=8f,\quad F'=8j/J,\quad \gamma(1)=8NS/J,\quad f,j,S\in\mathbb Z_{>0}.
\]
The identities and inequality
\[
 NS=8(fj-4J),\quad GS=Jf+j+4J,\quad
 m_*:=\min(\alpha(1),\beta(1))\ge \frac{G}{4JNW}
\]
are the same as in the \(n=0\) note; the latter follows from the positive integer \(J(F'G-N)\) or \(J(FG-N)\), a multiple of 8, after choosing the smaller entry. In particular \(\gamma(1)\ge8N/J\). The relation \(FF'=\gamma(1)+256\) and \(F\ge8,F'\ge 8/J\) imply \(R=O_n(1)\), so \(W=O_n(N)\). All constants in this note may depend on the fixed \(n\) and branch.

## Exact denominator floors have to be large

Over odd \(q\ne3\), the refined denominator inequalities of the \(n=0\) note are obtained without using \(k=2\): their derivation is prime-by-prime away from 3. Define
\[
 D_W=\prod_{q\mid W,\ q\ne2,3}
  q^{\max(0,4\lfloor(v_q(W)+\epsilon_q)/6\rfloor-\epsilon_q)},\qquad
 C_W=\prod_{q\mid W,\ q\ne2,3}q^{2\lfloor(v_q(W)+\epsilon_q)/3\rfloor},
 \quad \epsilon_q=\mathbf1_{q=5}.
\]
Restoring exactly the 3-parts gives
\[
 D_2\mid G,\qquad D\le3^h D_W D_2,\qquad
 L^4/b^2\le5Q^2 C_W/D_2.
\]
Here \(D_W,C_W\le(5W)^{2/3}\). The comparison \(a^2\ge16N^2\) and the real bound in **pointwise-T-four-real.md** give
\[
 GD_2 \le O_n(1)\, K C_W,\qquad
 \Delta\le \frac{3^h D_W D_2}{64N},
 \quad
 K=\begin{cases}\Delta^2/25& 0<\Delta<0.09,\\4/5&\Delta\ge0.09.\end{cases}
\]
Crucially, both \(\Delta/\sqrt K\) and \(\Delta/K\) are bounded below by fixed positive constants in **both** cases. Using \(D_2^2\le GD_2\) in the second bound gives
\[
 1\ll_n \frac{D_W \sqrt{C_W}}{N},
\]
so \(D_W\gg_n N^{2/3}\). Using \(D_2\ll_n K C_W/G\) instead gives
\[
 1\ll_n \frac{D_W C_W}{N G}\ll_n \frac{N^{1/3}}G,
\]
hence \(G=O_n(N^{1/3})\). These conclusions do not depend on which endpoint quadratic is smaller over the reals.

## A sixth power extremely close to a power of two

Let
\[
 d=\prod_{q\mid W,\ q\ne2,3} q^{\lfloor(v_q(W)+\epsilon_q)/6\rfloor}.
\]
Then \(D_W\le d^4,\ d^6\mid5W\), and the preceding lower bound yields \(d^6\gg_n N\). Thus \(c=5W/d^6\) is a bounded positive integer. For any hypothetical infinite sequence of increasing \(t\) in this fixed row, pass to a subsequence of fixed \(c\) and fixed \(r=(t-4)\bmod6\). Write \(t-4=6m+r\). Since \(W=2^{t-4}+G\),
\[
 \left(\frac d{2^m}\right)^6=\frac{5\cdot2^r}{c}
          +\frac{5G}{c\,2^{6m}},\qquad
 0<\frac d{2^m}-\left(\frac{5\cdot2^r}{c}\right)^{1/6}
      \ll_n 2^{-4m}.
\]
The last implication uses \(G=O_n(2^{2m})\) for fixed r and the derivative of \(x^6\) bounded below near its positive target. The denominator \(2^m\) is exact as d is odd. A rational target gives an immediate spacing contradiction. For an irrational algebraic target, choose exponent 3 in [Roth's theorem, *Mathematika* 2 (1955), 1–20](https://doi.org/10.1112/S0025579300000644): only finitely many reduced rational approximants to a fixed algebraic irrational have error \(<q^{-3}\). This contradicts an infinite sequence with the displayed stricter order.

There are also only finitely many **endpoint integer tuples** for a fixed \(n\): after finiteness of \(N\) and bounded \(G\), the equation \(G/N=(Jf+j+4J)/(8(fj-4J))\) bounds at least one of f and j (it tends to zero if both diverge). Use the exact divisor formulas \(S(fG-N/8)=J(f+2)^2\), \(S(jG-JN/8)=(j+2J)^2\) for the bounded coordinate. This is not an effective enumeration because Roth supplies no cutoff for \(t\), and no finiteness across all \(n\) or all polynomial coefficients is asserted.
