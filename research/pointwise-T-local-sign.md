# A local-sign filter for rational T templates

16 December 2026. This algebraic lemma underlies **T-four-quartic.md**. It is not a general obstruction to Egyptian triples.

## Elementary symbols

For nonzero rationals \(x=q^a u,\ y=q^b v\), with q a prime and \(u,v\) q-units, define
\[
 [x,y]_q=
 \begin{cases}
 (-1)^{ab(q-1)/2}(u/q)^b(v/q)^a,&q\text{ odd},\\[2mm]
 (-1)^{(u-1)(v-1)/4+a(v^2-1)/8+b(u^2-1)/8},&q=2.
 \end{cases}
\]
At 2 use any odd integer representatives modulo 8 for the unit parts, and at odd q use the usual quadratic character. These are explicit local Hilbert symbols, but all the facts needed here follow directly:

* They are symmetric and multiplicative in either entry. Units congruent to 1 modulo 8 at 2, or 1 modulo q at odd q, are invisible factors; so are all squares. In particular, "same square class at 2" below means valuations of the same parity and identical unit parts modulo 8.
* \([x,-x]_q=[x,1-x]_q=1\), omitting zero entries. For the second identity at odd q, either the arguments are units, one is small and the other is 1 modulo q, or \(1-x=-x(1-1/x)\) with \(1-1/x\equiv1\bmod q\). At 2, one may first reduce negative \(v_2(x)\) using this last factorization, then interchange x and \(1-x\) to make x even. If \(v_2(x)\ge3\) the other entry is 1 modulo 8; if \(v_2(x)=2\) it is 5 modulo 8 and the exponent is even; for \(v_2(x)=1\), substitute \(x=2u,\ 1-x=1-2u\) into the formula. The first identity follows by direct substitution. It follows also that \([D,a^2-D]_q=1\) for nonzero entries, by taking \(x=D/a^2\) if \(a\ne0\).
* The product of these signs over all finite primes is \(-1\) when both arguments are negative, and 1 otherwise. By multiplicativity it suffices to check pairs from \(-1,2\), and the odd primes: \((-1,-1)\) has just the negative sign at 2; \((-1,2)\) and \((2,2)\) give 1; \((-1,p),(2,p),(p,p)\) cancel by the two supplementary laws; at distinct odd primes cancellation is exactly quadratic reciprocity. This proves the product assertion without assuming any general local-global theorem.

## Filter

Suppose \(P\in\mathbb Q[T]\), \(P(0)=1,\ P(1)=16\), and positive-at-both-endpoints polynomials \(U,V,F,W\in\mathbb Q[T]\) satisfy
\[
 UV=P+F,\qquad FW=1+PU.
\]
Useful consequences are
\[
 (VW-P)U=PW+1,\qquad (VW-P)F=V+P^2 .
\]
At either endpoint \(e=0,1\), because \(P(e)\) is a square,
\[
 [-U(e),-F(e)]_q=[-V(e),-F(e)]_q=[-U(e),-W(e)]_q .
\]
Indeed \([-F,UV]_q=[-U,FW]_q=1\) there by the identities above and the elementary symbol rules.

Assume A is a fixed positive integer. At each applicable endpoint assume
\[
 A U,\quad V/(4A^2),\quad F,\quad A W
\]
are q-integral. Here the applicable endpoint is 0 for \(q\mid B\), 1 otherwise, for some fixed even B; suppose further that \(P\equiv1\) coefficientwise modulo each odd \(q\mid B\). We claim
\[
                           [-U(1),-F(1)]_2=-1.                    \tag{1}
\]

First, for odd q at its applicable endpoint, if \(v_q(U)<0\) then \(v_q(A)>0\) and \(v_q(UV)>0\); hence \(-F\equiv P\bmod q\), a unit square, giving sign 1. If \(v_q(U)>0\), the same conclusion follows. If \(v_q(U)=0\), the sign is trivial unless \(q\mid F\). In that case \(q\nmid A\) since \(UV=P+F\) is a unit, so W is integral. Then \(-U\equiv1/P\bmod q\), again a unit square.

It remains to transfer this sign from 0 to 1 at odd \(q\mid B\), even when polynomial values at the latter endpoint need not be integral. This step is essential. For a nonzero polynomial H let \(h\) denote the minimum q-adic valuation of its coefficients, and let \(\bar H\) denote the nonzero polynomial modulo q obtained after division by \(q^h\). These valuations add under multiplication and the normalized reductions multiply, since the polynomial ring modulo q has no zero divisors. A constant normalized reduction gives identical q-adic orders and identical leading-unit residues at 0 and 1.

Let \(u,v,f,w\) denote these polynomial valuations for \(U,V,F,W\). Here \(\bar P=1\) and the valuation of P is zero. The following cases exhaust the possibilities.

* If \(u,f\ge0\) and both vanish, V and W are also q-integral coefficientwise. At either endpoint the sign is 1: if either U or F vanishes modulo q, the other is \(-1\) there, and otherwise both are units. If \(u>0\), then \(FW=1+PU\) has constant unit reduction so \(\bar F,\bar W\) are constant. Either \(P+F\) has constant unit reduction, forcing \(\bar U\) constant too, or \(F\equiv-1\) coefficientwise modulo q. Both alternatives give equal signs. If \(f>0\) exchange the roles using \(UV=P+F\) first.
* If \(u<0,\ f\ge0\), then \(w=u-f<0\). The identity \(FW=1+PU\) gives \(\bar F\bar W=\bar U\), and \((VW-P)U=PW+1\) gives \(\overline{VW-P}\,\bar U=\bar W\). Thus \(\bar F\) is constant. Either \(F\equiv-1\) coefficientwise modulo q, or \(UV=P+F\) also forces \(\bar U\) constant. For \(f<0,\ u\ge0\), use \(v=f-u<0,\ \bar U\bar V=\bar F,\ \overline{VW-P}\,\bar F=\bar V\), forcing \(\bar U\) constant; then \(FW=1+PU\) concludes in the same way.
* If \(u,f<0\), then \(\bar U\bar V=\bar F,\ \bar F\bar W=\bar U\), so \(\bar V,\bar W\) are constants and \(v=-w=f-u\). In \((VW-P)U=PW+1\), the right side must have constant normalized reduction unless \(w=0\) and \(\bar W=-1\). Outside this exception both \(\bar U,\bar F\) are therefore constant. In the exception \(W\equiv-1\) coefficientwise modulo q, so the equivalent symbol \([-U,-W]_q\) is 1 at both endpoints.

This proves that all finite odd primes contribute sign \(+1\) at 1. Both arguments \(-U(1),-F(1)\) are negative, so the product assertion proves (1).

In particular the filter applies to the T template with \(U=C/A,\ W=b/A,\ V=4A^2m\) and **constant A**, when \(P=1+15T^4\) and all prime factors of B belong to \(\{2,3,5\}\). This last support restriction is used only at the odd-prime transfer step.
