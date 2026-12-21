# Even both squares of a Gaussian prime do not give a finite menu

December 16, 2026. **Candidate, not refereed. No novelty claim.** This note contains the short rational-function proof. The adjoining norm-menus note handles arbitrary algebraic functions and simultaneous representations. This is a formula obstruction on actual primes, not a disproof of Erdős–Straus: the primes produced explicitly admit decompositions.

**Theorem (rational case).** Suppose a menu consists of finitely many rational functions in p, x, y, with arbitrary complex coefficients. At any prime \(p=x^2+y^2\), allow any positive integer denominator equal to a defined value from that menu; each denominator may use any signs and ordering of any representation independently. For **every** fixed finite set of positive shifts \(s\equiv3\bmod4\) and fixed positive integer L, a positive lower proportion of primes \(p\equiv1\bmod840\):
* admit **no** three denominators from this menu giving \(4/p\), yet
* admit at least L distinct triples for each listed shift in each of the two channels, with a prescribed denominator \(K_s=(p+s)/4\) or \(pJ_s=p(ps+1)/4\), respectively.

This means \(\gg X/\log X\) such primes between \(X/2\) and X for all sufficiently large X. The menu is fixed before X varies. The shift list and L are finite and fixed; a prime is not claimed to have infinitely many splits.

## Rational expressions reduce to polynomials

A prime norm has exactly one Gaussian factorization up to exchanging coordinates and changing signs; this follows from unique factorization in \(\mathbb Z[i]\). Substitute \(p=x^2+y^2\) and include the eight signed permutations in advance. A denominator with identically vanishing formula denominator is not a defined rational value under that substitution. Express the numerator and denominator in a common rational basis of the vector space over \(\mathbb Q\) spanned by their finitely many complex coefficients. If their ratio at integers is an integer w, then the numerator components are w times the denominator components. At least one denominator component is nonzero. It therefore suffices to study the resulting finite menu over \(\mathbb Q\).

Take a reduced nonpolynomial ratio F/G with F,G integral polynomials, G nonconstant. Rename variables if necessary so G depends on y. Coprimality gives
\[
 A(x,y)F(x,y)+B(x,y)G(x,y)=R(x)
\]
for integer polynomials and nonzero R, by the polynomial Euclidean algorithm over \(\mathbb Q(x)\) followed by denominator clearing. Omit the finitely many x where R or the leading coefficient of G in y vanishes. If F/G is an integer at a remaining point, then \(G(x,y)\mid R(x)\). For fixed x there are at most \(2\deg_y(G)\tau(|R(x)|)\) such y, where \(\tau\) counts positive divisors. Using the elementary bound \(\tau(n)=O_\epsilon(n^\epsilon)\), this costs \(O_\epsilon(T^{1+\epsilon})\) points in \(|x|,|y|\le T\) for any \(\epsilon>0\), including the exceptional fibers. For the divisor bound, at every sufficiently large prime q the inequality \(a+1\le2^a\le q^{\epsilon a}\) holds; at each of the finitely many smaller primes a fixed multiplicative constant suffices.

Consider each remaining polynomial triple \(Y_1,Y_2,Y_3\) over \(\mathbb Q\), dropping identically zero outputs. Unless
\[
 4Y_1Y_2Y_3=(x^2+y^2)(Y_1Y_2+Y_2Y_3+Y_3Y_1)
\]
holds identically, there are only \(O(T)\) possible grid points by slicing in one variable. Thus outside \(O_\epsilon(T^{1+\epsilon})\) points only polynomial identities can succeed.

## A connectedness obstruction

Let M be a positive multiple of 840 and the coefficient denominators of every remaining polynomial. Restrict to \(x\equiv1,\ y\equiv0\bmod M\). Suppose one identity gave a positive integral triple at such a prime point. Join \((x,y)\) to \((1,0)\) by a continuous path in the real plane avoiding the origin. All three polynomial values stay positive. Indeed, approaching the first zero of any one of them from the all-positive side, each reciprocal is bounded above by \(4/(x^2+y^2)\). Hence each polynomial value is at least \((x^2+y^2)/4\), which has a strictly positive limit at that point, a contradiction. Finally each \(Y_i(1,0)\) is an integer: evaluating at the congruent integer point changes it by an integer, since M clears its coefficient denominators. At \((1,0)\) this would give \(4=\sum_i1/Y_i(1,0)\le3\). This rules out **every** point in the chosen class for the identities, not just generic lines or sectors.

## Actual primes and explicitly many splits

For each pair (s, channel) choose L distinct primes \(r\equiv-1\bmod s\) not dividing \(2M\), all distinct across pairs, by Dirichlet's theorem. Require
\[
 p\equiv-s\bmod r \quad\text{in the K channel},\qquad
 p\equiv-s^{-1}\bmod r \quad\text{in the pJ channel}.
\]
Each target is a nonzero residue since \(r\nmid s\). Modulo an odd prime r, the norm \(x^2+y^2\) on the units of \(\mathbb Z[i]/r\) is onto the nonzero residues. This follows from the norm on \(\mathbb F_{r^2}\) for inert r or the product map on \(\mathbb F_r\times\mathbb F_r\) for split r. The Chinese remainder theorem therefore combines these requirements with \(x+iy\equiv1\bmod M\) into a fixed invertible Gaussian residue class modulo \(M\prod r\).

By [Mitsui's prime number theorem, as stated by W. Kai, Theorem 1.2.1](https://arxiv.org/pdf/2209.11816), the number of Gaussian prime elements in any such fixed unit class and a fixed positive-area open rectangle scaled by \(T=\sqrt X\), with the rectangle chosen inside \(1/2<x^2+y^2<1\) in the first quadrant, is \(\gg X/\log X\). The theorem counts with logarithmic weight, which is \(O(\log X)\). The first quadrant excludes axial inert primes, and each rational prime norm occurs at most eight times. The exceptional points from the rational reductions are negligible. These norms are primes in the required class \(1\bmod840\).

For each chosen r write \(h=(r+1)/s\). The two triples are
\[
 (K_s,\ hpK_s/r,\ hpK_s), \qquad
 (pJ_s,\ hJ_s/r,\ hJ_s)
\]
in the respective channels. In the first \(r\mid K_s\); in the second \(r\mid J_s\). The last two reciprocals sum to \(s/(pK_s)\) and \(s/J_s\) respectively, exactly the required remainders. For sufficiently large p the first triple is strictly increasing, and the second has first term largest with the other two strictly increasing. The ratio of the paired denominators is r, so the resulting triples for different r are distinct even without an ordering. The first channel has just one denominator not divisible by p, namely \(K_s\); the second has just one divisible by p, namely \(pJ_s\). These distinguish channels and shifts for p larger than all the fixed constants.

One may alternatively request only \(s=23\), or any other fixed positive \(s\equiv3\bmod4\). The prime count relies on the prime-element theorem, not a conjecture about 1-variable quadratic polynomials taking prime values.
