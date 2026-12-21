# Fourth-root T: odd-prime endpoint denominators away from the surface denominator

16 December 2026. **Auxiliary bound; not an exclusion of the remaining case.** This note uses the notation of **adaptive-T-four-denominators** and **pointwise-T-four-at-three**. In particular the difficult base is supported at 2 and 3, the 3-adic pole case gives \(3\nmid C\), and \(g(1)=\alpha(1)+\beta(1)\) is integral at all odd primes. We study the prime-to-\(6L\) part of the common reduced denominator of \(\alpha(1),\beta(1)\); these have the same negative valuations since their sum is integral. This is not a statement about an arbitrarily enlarged template parameter A.

Use
\[
 C L^4=15(a^2-C)Z,\quad Z=(a^2+b^2-4C)^2-4Cb^2,\quad
 E=\frac{a(a^2+b^2-6C)}{2C},\quad X_\pm=a\pm b,
\]
\[
 R_i=E+X_i,\quad S_i=4C+EX_i,\quad
 T_i=R_i(R_i^2-2S_i),\quad J_i=R_i^4-3R_i^2S_i+S_i^2,
 \quad M_i=(L-E)(L-X_i)+4C .
\]
Then \(J_i-E T_i=-L^4/15\), and
\[
 \alpha(1)=-L^4 M_+/(120 b C T_-),\qquad
 \beta(1)=L^4 M_-/(120 b C T_+).
\]
The indexing may be exchanged together with the sign of b. Write
\[
 \Delta=\frac{M_+T_+-M_-T_-}{2b}.
\]
In particular \(g(1)=-L^4\Delta/(60 C T_+T_-)>0\).

## Classification

For a prime \(q\nmid 6L\), write \(v=v_q,\ A=v(a), B=v(b), m=v(C), \epsilon=v(15)\), and \(h=\max(0,-v(\alpha(1)))\). The following are necessary conditions, not assertions that any exceptional class occurs on a global solution.

1. If \(m=0\), then \(h\le A+B\). When \(B=0,\ h>0\), in fact \(h=A,\ b^2\equiv8C,\ L^4\equiv240C^2\pmod{q^h}\).
2. If \(m>0\), then \(h\le B\) except possibly when \(q\ne5,\ B=0,\ A\in\{0,m\}\) and E is integral. In that case one of the following holds:
   * \(E\equiv L\bmod q,\ h\le m/2\);
   * \(A=m,\ E^2\equiv-b^2\bmod q^m,\ h=2m\);
   * \(A=0,\ q^m\mid a^2+b^2,\ E\equiv-X_i\bmod q^m\) for one sign i, \(h=2m\).

In either \(h=2m\) case we have \(v(T_+)=v(T_-)=m\) and \(q\equiv1\bmod4\).

### Proof when \(m=0\)

Here \(q\ne5\) by the surface relation. All the scaled coefficients are integral. Suppose \(B=0,\ h>0\). Then each \(T_i\) vanishes modulo \(q^h\), so each monic quadratic \(X^2-R_iX+S_i\) divides \(X^4+L^4/15\) modulo \(q^h\) by the identities for \(J_i,T_i\). The two quadratics are comaximal there: their difference is a unit times \(X-E\), and their value at E is the unit \(4C\). Their product equals the quartic. Its cubic and linear terms give \(R_++R_-=0,\ R_+(S_- -S_+)=0\) modulo \(q^h\). Since \(R_+-R_-=2b\) is a unit, \(E\equiv a\equiv0\). The quadratic term gives \(b^2\equiv8C\), and the constant term gives \(L^4\equiv240C^2\), modulo \(q^h\).

Each \(M_i\) is a unit, since its quadratic divides a polynomial taking the unit value \(16L^4/15\) at L. Thus \(v(T_i)=h\). If \(A>h\), then \(E\) also vanishes modulo \(q^{h+1}\). Hence \(T_+\equiv -T_-\bmod q^{h+1}\) and integrality of g forces \(M_++M_-\equiv0\bmod q\). This says \(L^2\equiv-4C\), inconsistent with \(L^4\equiv240C^2\) except possibly at 7, where \(b^2/L^2\equiv-2\) is nonsquare.

Now let \(B>0\). If the two \(T_i\) are units we are done. Otherwise they both vanish modulo q, and again \(M_i\) are units. Write \(R=E+a,\ S=4C+Ea\) in the residue field. Integrality of g implies \(\Delta\equiv0\); this divided difference reduces to the derivative of \(M T\) with respect to \(X_i\), at \(X_i=a\), keeping E fixed. As \(M\ne0,\ T=0\), this gives
\(3R^2-2S-2ER=0\).
If \(R=0\) then \(S=0\), contradicting \(J=-L^4/15\). Otherwise \(R^2=2S\), so \(2Ra=0\) and \(a=E=0\), again impossible.

### Proof when \(m>0\): poles of E

If \(2A\ge m\), the surface forces \(B=\epsilon=0,\ v(a^2-C)=m\), and \(v(E)=A-m\). When this is negative, \(v(R_i)=v(E),\ v(T_i)=3v(E),\ v(M_i)\ge v(E)\), so \(v(\alpha(1)),v(\beta(1))\ge m-2A\). If \(2A=m\) this suffices. If \(2A>m\), integrality of g is impossible: the two \(T_i/E^3\) reduce to 1 and the difference \((M_+-M_-)/E\) reduces to \(2b\ne0\), making \(v(g)=m-2A<0\).

If \(2A<m\), put \(H=v(a^2+b^2)\). Then \(m=2A+\epsilon+v(Z)\). When \(2H<m+2A\), we have \(v(Z)=2H,\ v(E)=A+H-m<0\). Consequently \(v(M_i)\ge v(E),\ v(T_i)=3v(E)\), and
\[
 v(\alpha(1)),v(\beta(1))\ \ge -B-\epsilon-m-2v(E)=-B .
\]
When \(2H\ge m+2A\), \(v(Z)\ge m+2A\) forces \(A=\epsilon=0\), hence also \(B=0\). If \(H<m\), then \(v(E)=H-m<0\) and the same leading-difference argument gives \(v(g)=m-2H\). This is only possible when \(2H=m\), in which case both values are integral. Otherwise E is integral and \(q^m\mid a^2+b^2\).

### Proof when \(m>0\): integral E

Only \(B=\epsilon=0\) with \(A\ge m\) or \(A=0,\ q^m\mid a^2+b^2\) remains. If \(A\ge m\), the surface gives \(L^4\equiv-15b^4\bmod q^m\); if \(A=0\), it gives \(L^4\equiv60a^4\bmod q^m\). Reduce the divided difference modulo \(q^m\) by setting \(C=0\) in \(S_i,M_i\). Direct multiplication gives
\[
 \Delta\equiv (E-L)^2
 \begin{cases}
   E^2+b^2 & A\ge m,\\
   (E+X_+)(E+X_-) & A=0 .
 \end{cases} \pmod{q^m}.
\]
Its valuation is at least \(m+v(T_+)+v(T_-)\). If \(E\equiv L\bmod q\), both \(T_i\) and the factor multiplying \((E-L)^2\) are units: in the first case \(L^4\ne b^4\bmod q\), and in the second \(X_i^4\equiv-4a^4\ne L^4\bmod q\). Therefore \(v(E-L)\ge m/2\), and \(v(M_i)\ge m/2\), as required.

Otherwise, if \(A\ge m\), one has \(q^m\mid E^2+b^2\), hence \(A=m\). Both \(R_i\) and \(M_i\) are units. Each \(T_i\) vanishes modulo \(q^m\), but
\((R_+^2-2S_+)-(R_-^2-2S_-)=4ab\)
has valuation exactly m. Thus the smaller of their valuations is m. Since g is integral and the two fractions have unit numerators up to common units, both valuations must equal m.

If \(A=0\), one sign i has \(E+X_i\equiv0\bmod q^m\); the other sign j does not vanish even modulo q. Both \(M_i,M_j\) are units. Now \(E^2+X_i^2-8C\) is a unit and
\[
 E^2+X_j^2-8C=(E+X_i)(E-X_i)+4C(E/a+1).
\]
Here \(E/a+1\) is a unit since \(E\equiv-X_i\). Hence both \(T_i,T_j\) vanish modulo \(q^m\) but not both modulo \(q^{m+1}\), so again both valuations are m. This proves the classification.

## A product saving

Let P and D be the products of \(q^m\) over the \(h=2m\) exceptional primes with \(A=m\) and \(A=0\), respectively. **D here is not the surface D.** Put \(R=P D\). The local classification yields
\[
       R\mid C,\qquad P\mid a,\qquad D\mid a^2+b^2 .
\]
In fact \(D\) divides the reduced numerator of \(((a^2+b^2)/C-4)^2+4\) by \(E\equiv-X_i\bmod q^m\). Also \(v_q(\Delta)\ge3m\) at every prime of R.

The positive denominator d of E in lowest terms satisfies \(d^2\mid 5C/R\): the preceding negative-valuation cases give \(2v(E)\ge-m-\epsilon\), the primes of R have integral E, the exceptional 3-case has integral E, and \(v_2(E)\ge3\) by the frontier. For \(q\mid L,\ q\ne3\) we have \(q\nmid C\) by the ordinary denominator lemma at those q. As \(\Delta\) is a degree-four integer polynomial in \(L,E,a,b,C\) with C of weight two (the odd divided difference cancels \(2b\)), \(d^4\Delta\) is a nonzero integer divisible by \(R^3\).

For the real bound, **pointwise-T-four-real** gives \(|a|,|b|<4\sqrt C,\ L<12\sqrt C,\ |E|<10\sqrt C\). In the divided difference vary \(X_i\) between \(a-b\) and \(a+b\), holding E fixed. Then
\[
 |R_i|\le18\sqrt C,\quad |S_i|\le84C,\quad
 |T_i|\le9000 C^{3/2},\quad |M_i|\le444 C,\quad
 |M_i'|\le22\sqrt C,\quad |T_i'|\le1500 C .
\]
These follow by direct substitution, differentiating \(T_i\) as in the proof. Consequently \(|\Delta|<10^6 C^2\) by the mean value theorem. This yields
\[
 R^3\le |d^4\Delta|<25\cdot 10^6 C^4/R^2,\qquad
 \boxed{R<31 C^{4/5}} .
\]
The product estimate is only a necessary restriction. It is not enough here to finish the case with an exceptional pole at 3.

## Stronger constant-term consequence

For every \(q\nmid 6L\) there is also the bound
\[
                 \boxed{v_q(\gamma(0))\ \ge\ B+h .}
\]
Here \(\gamma(0)\) denotes the constant term, even at primes for which the integrality convention applies at the other endpoint. The pointwise lane suggested this useful consequence.

Indeed from \(\gamma=P(1/\alpha+1/\beta)+1/(\alpha\beta)\), take the constant term in the Laurent expansion at infinity. For \(B_i(T)=T^2-r_iT+s_i\), the coefficient at \(T^{-4}\) of \(1/B_i(T)\) is \(r_i^2-s_i\). Therefore
\[
 L^8\gamma(0)=3600 b^2 V,\qquad
 V=C\,\frac{T_+(R_-^2-S_-)-T_-(R_+^2-S_+)}{2b}.
\]
Substitute E and the surface equation to get the polynomial expression
\[
 4V=(3a^2+b^2)L^4/15+128C^3-(208a^2+32b^2)C^2
 +(80a^4+56a^2 b^2-8b^4)C-9a^6-5a^4 b^2-3a^2 b^4+b^6.
\]
For an easy direct check, before imposing the surface the term \(L^4/15\) is \((a^2-C)Z/C\). Thus \(v_q(\gamma(0))\ge 2B+\epsilon\). If \(h>B\), the classification above gives \(B=0\), integral E and \(m+v(T_i)\ge h\) for both signs, directly from the two endpoint fractions and integrality of their numerators. The original difference formula for V therefore gives \(v_q(\gamma(0))\ge h\) as required.

## A uniform real endpoint ratio

In the same all-quadratic T row, independently of all odd-prime assumptions,
\[
 \gamma(0)< (4+2\sqrt 2)\gamma(1),\qquad
 \gamma(0)\le2\gamma(1)\quad\text{if } z=|a|/\sqrt C<1 .
\]
Use the real variables in **pointwise-T-four-real**, normalizing by reflection there if necessary. Preserve both possible endpoint signs. Take positive weights proportional to the reciprocals of the leading coefficients of \(\alpha,\beta\), denoting weighted means by a bar. Put \(R=\bar r,\ S=\overline{r^2-s}\). The Laurent formula yields \(\gamma(X)=c_*(X^2+R X+S)\) for \(c_*=15(1/\lambda+1/\mu)>0\).

If \(z<1\), the real lemma gives \(r_i^2-2s_i>0\) for both i. Hence \(1\pm r_i+r_i^2-s_i\ge (r_i^2-s_i)/2\) by completing a square. Now assume \(z>1\), so after reflection \(r_1>r_2>0\). Write \(T=\overline{r^2}/R^2,\ x=r_1/r_2\). We claim \(T\le2\).

If \(1<x\le4\), use \(\overline{r^2}\le(r_1+r_2)R-r_1r_2\) to obtain \(T\le(1+x)^2/(4x)<2\). If \(x\ge4\), the real lemma gives
\(z<(x+1)/(x-1)<2,\ y>1+\sqrt{5-z^2}\)
where \(y=b/\sqrt C\). Thus \(\xi_1=(z+y)/2>2,\ h>z\sqrt{5-z^2}/2\ge1\) in its notation. Indeed \(z+\sqrt{5-z^2}\ge3\) for \(1\le z\le2\). Consequently
\[
 \frac{r_1^2-2s_1}{r_1^2}
 =\frac{\xi_1^2+h^2-2}{(\xi_1+h)^2}\ge 1/2-2/9=5/18 .
\]
Also \(J_2+1/15=\eta H_2<0\) forces \(s_2/r_2^2<(3+\sqrt5)/2\). Write
\(\tau=((2s_2-r_2^2)/r_2^2)/((r_1^2-2s_1)/r_1^2)<16\).
Since the ratio of the two weights is \(-H_2/H_1=\tau/x^3\),
\[
 T=1+\frac{\tau x(x-1)^2}{(x^2+\tau)^2}
 \le1+\frac{16x(x-1)^2}{(x^2+16)^2}<2 .
\]
For the last inequality use \((x^2+16)^2-16x(x-1)^2=x^2(x-8)^2+16(16-x)>0\), treating \(x\ge16\) separately.

Finally Jensen's inequality on the positive monic quadratic values \(B_i(X)\), applied to \(\gamma(X)=P(X)(1/\alpha(X)+1/\beta(X))+1/(\alpha(X)\beta(X))\), gives
\[
 (X^2+RX+S)(X^2-RX+TR^2-S)> X^4+1/15
 \quad\text{for all real }X.
\]
Cancel the fourth powers. The strictly positive quadratic remaining forces \(S(TR^2-S)>T R^4/4\) by its discriminant. Since \(1<T\le2\), we get \(S/R^2>(T-\sqrt{T(T-1)})/2\ge1-1/\sqrt2\). Thus for either sign,
\[
 \frac{\gamma(0)}{\gamma(\pm1)}\le \frac{S}{1-|R|+S}
 \le\frac1{1-R^2/(4S)}< 4+2\sqrt2 .
\]