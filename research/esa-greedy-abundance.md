# Many deep short HJ witnesses at exactly the first possible denominator

**16 December 2026. Explicit prime construction and exact fixed-denominator count; no priority claim.** This strengthens the nonvacuity check in `short-hj-linnik-depth.md`, but only for deliberately selected infinitely many primes. It does not settle a new interval of all primes. The general divisor transform at a prescribed shift is classical; see [Dahan, arXiv:2608.24035v2, §2.3](https://arxiv.org/pdf/2608.24035v2). The \(c=3\) criterion is also noted in [Houze, aiXiv:2611.00365](https://aixiv.online/abs/2611.00365) and [Hexagon 2612.00589v2, §1](https://hexagonmath.org/pdf/2612.00589v2). For the related existing Linnik witness-depth proof, see [Borowiecki, arXiv:2611.08717, Theorems 2.4 and 9.7(a)](https://arxiv.org/pdf/2611.08717).

## Exact count at the greedy denominator

Let \(p\equiv1\bmod24\) be prime, and \(K=(p+3)/4\). This is the smallest possible positive integer denominator in any split, because \(K=\lceil p/4\rceil\). Let \(A_I(p)\) and \(A_{II}(p)\) count unordered triples containing \(K\) in the one- and two-\(p\)-divisible types. Put
\[
 D_-(K)=\#\{d\mid K^2 : d\equiv2\bmod3\}.
\]
Then
\[
 A_I=D_-(K),\qquad A_{II}=\tfrac12 D_-(K),\qquad
 D_-(K)=\frac{\tau(K^2)-\prod_{\ell^\nu\parallel K,\ \ell\equiv1(3)}(2\nu+1)}2.
\]
If \(K\) has at least one prime factor \(2\bmod3\), then \(A_I\ge\tau(K^2)/3\) and \(A_{II}\ge\tau(K^2)/6\).

Indeed the remaining fraction is \(3/(pK)\). For Type I let the \(p\)-free second denominator be \(Y\) and the \(p\)-divisible one \(pZ\). The factorization is
\[
 (3Y-pK)(3Z-K)=pK^2.
\]
The first factor is a \(p\)-unit, so it equals some \(d\mid K^2\). With \(d'=K^2/d\), the possible pair is
\[
 Y=(d+pK)/3,\qquad p Z=p(p d'+K)/3.
\]
Here \(p,K\equiv1\bmod3\), so the two integers exist exactly when \(d\equiv2\bmod3\), and \(d'\equiv2\bmod3\) then follows. Since \(p\nmid d\), the first is \(p\)-free. For Type II the two denominators are \(p(d+K)/3\) and \(p(d'+K)/3\); this follows by applying \((3U-K)(3V-K)=K^2\) to \(3/K=1/U+1/V\). The exchange \(d\leftrightarrow d'\) identifies exactly two choices because \(d=d'=K\equiv1\bmod3\) is excluded. Every denominator other than \(K\) is \(>K\) (each is \(>pK/3\)); within Type I the remaining two cannot coincide as just one is divisible by \(p\). Type II repeated denominators were excluded by \(d\ne d'\). The character-weighted divisor sum for \(\chi_3\) factors: \(\sum_{j=0}^{2\nu}(-1)^j=1\) for \(\ell\equiv2\bmod3\), and the factor is \(2\nu+1\) otherwise. This proves the count and lower bounds.

## Infinitely many primes with many completions, both types

Let \(H\to\infty\), \(M=\operatorname{lcm}(1,\ldots,H)\), and fix a real \(A>4\). Put \(W=\prod_{H<\ell\le AH,\ \ell\ {\rm prime}}\ell\). Use the least prime \(p\) satisfying
\[
 p\equiv1\bmod M,\qquad p\equiv-3\bmod 4W.
\]
For \(H\ge8\), the gcd of the two moduli is exactly 4, both classes are 1 mod4, and the class is a unit modulo their lcm \(MW\). The classical prime number theorem gives \(\log M=(1+o(1))H\), \(\log W=(A-1+o(1))H\) and \(k=\omega(W)\sim(A-1)H/\log H\). By Linnik with any admissible exponent \(L\), \(\log p\le(L A+o(1))H\). Also \(p\ge M+1\), so \(\log p\asymp_A H\). The fixed-modulus PNT modulo 3 supplies at least one prime \(2\bmod3\) in \(W\). Since \(W\mid K\), the counts above give
\[
 \min(A_I,A_{II})\ge 3^k/6.
\]
In particular, by choosing \(A\) sufficiently large, for every fixed \(\eta<(\log3)/L\) there are infinitely many primes \(p\equiv1\bmod840\) with at least \(\exp(\eta\log p/\log\log p)\) different triples of **each** type and all of them containing the very same \(K\). An absolute smaller positive exponent would suffice; no best numerical \(L\) is asserted here. The same construction ensures all primes \(\le H\) are quadratic residues mod \(p\), so the logarithmic witness-depth exclusions from the other two notes apply on these same primes.

## Explicit negative length-three words at the same primes

For each \(H\) choose one prime \(r\equiv2\bmod3\) in \((3H,4H]\), and let \(\mathcal S\) contain all primes \(\ell\equiv1\bmod3\) in \((H,2H]\) (both supplied by PNT modulo 3). For every subset set \(v=r\prod_{\ell\ {\rm chosen}}\ell\), \(u=K/v\). Both \(u,v\equiv2\bmod3\), and \(p\equiv-3\bmod v\) gives
\[
 \chi_p(v)=(-3/v)=(v/3)=-1,\qquad
 \chi_p(u)=\chi_p(K)\chi_p(v)=-1,
\]
since \(\chi_p(K)=\chi_p(3)=1\). In particular \(u>H\), and \(v>3H\) directly.

* The word \(p/(4v)=[u,(4v+1)/3,3]^-\) is canonical and negative. It gives the mixed Type I triple with \(b=(p+u)/3\):
  \((K,Kb,pvb)\).
* The word \(p/v=[4u,(v+1)/3,3]^-\) is canonical and negative. In reverse orientation it has a first endpoint divisible by 4 and gives the ordinary Type II triple with \(b=(v+1)/3\):
  \((K,pub,pKb)\).

Both identities follow from \(p=4uv-3\); the sign of each denominator is \(\chi_p(v)=-1\). The two nonfixed digits are \(>H\) in these witnesses. Different subset products give different HJ denominators, and different triples in each channel: in Type I the larger \(p\)-free denominator \(Kb\) determines \(u\), and in Type II the larger denominator \(pKb\) determines \(v\). The \(2^{|\mathcal S|}\) count is smaller than the general divisor-square count, but supplies actual short words, not only full solutions.

## An exact sample

For \(H=8\), \(A=4\), the CRT least prime is \(p=1\,745\,831\,314\,081\) and
\[
 K=436\,457\,828\,521=11\cdot13\cdot17\cdot19\cdot23\cdot29\cdot31\cdot457.
\]
Four primes are \(2\bmod3\) and four are \(1\bmod3\). Hence there are exactly **3,240 Type I and 1,620 Type II** triples containing \(K\). The companion script trial-divides the primality and factorization, reconstructs all 4,860 distinct unordered triples, checks each exact equality, and tests the two HJ words for four subset products with \(r=29\) and primes 13,19. This single numerical sample is not a search for a record.
