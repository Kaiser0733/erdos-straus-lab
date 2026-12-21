# Simultaneous numerators on a density-one set of prime denominators

16 Dec 2026. **Corollary candidate; no priority claim.** Requires both **pointwise-profinite-concentration** and **pointwise-profinite-variance**. This is a positive theorem about actual splits, not the menu question.

Fix \(0<\delta<3/2\). For a set of primes q of relative density one, **simultaneously for all positive integers**
\[
                      m\le(\log q)^{3/2-\delta},
\]
there are \(\gg(\log q)^3/m\) distinct unordered representations of \(m/q\) by three distinct positive unit fractions, exactly two denominators divisible by q. The restriction to prime q and the exceptional set are essential to this statement. In particular this is not a proof of Erdős–Straus for every prime.

## Uniform version of the same box

Keep the box and harmonic law in **pointwise-profinite-concentration**. Write \(L=\log X\) and \(X<q\le2X\). For any fixed \(K>0\) and each integer \(1\le m\le L^K\), put
\[
  s=mABD-1,\quad
  Z_{m,X}(q)=\#\{(A,B,D)\in\mathcal T:s\mid qA+B\},\qquad
  \kappa_m=\frac{(1/50-1/100)^2(1/8-1/10)}{m\zeta(2)}
             \prod_{p\nmid m,\ p\ \text{prime}}\left(1+\frac1{p(p+1)}\right).
\]
The mean and variance of \(Z_{m,X}(q)\) are **each**
\[
                 \kappa_m L^3+O_{J,K}(L^{-J})\qquad(J>0)                  \tag{1}
\]
uniformly for m in this range. Here are all modifications to the two companion arguments.

1. At any hit \(C=(qA+B)/s\), we have \(mABCD=qA+B+C\), so the same triple \((BCD,qABD,qACD)\) splits \(m/q\). The inequalities for distinctness and injectivity hold unchanged since \(X^{0.04}<s\le L^K X^{0.165}<q\) for large X; recover \(s=my/q-1\) from the smaller q-divisible entry y. No Jacobi symbol or nonsquare mark is required or claimed for general m.
2. To avoid a notation conflict denote the progression modulus in the prime averaging step by n, not m. Any pair lcm is \(\le L^{2K}X^{0.33}\le X^{2/5}\) for large X. Replace \(R(n)\) by \(\sum_{s\mid n,\,m\mid s+1}d_3((s+1)/m)\). The shifted moment estimate in §2 of **pointwise-profinite-concentration** is uniform: substituting \(s=mu-1\ge1\) gives \(1/s\le2/u\), with \(u\le X+1\) when \(s\le X\). Thus all weighted Bombieri–Vinogradov errors still save arbitrary log powers.
3. The uniform finite-modulus approximation in **pointwise-profinite-variance** concerns only the harmonic box, independent of m. Now \(1/\varphi(s)=W(s)(1+O(X^{-0.12}))/(mABD)\) uniformly. At any prime dividing m it is impossible to divide s. At every other prime p, **including 2 if \(2\nmid m\)**, the same local probability \((p-1)/(p(p+1))\) applies: two units for A,B and one D residue. The ideal mean of W is therefore the displayed product. Truncating its expansion is uniform since the probability of \(k\mid s\) in the ideal law is still \(\le1/k\). The actual single-class bound is unchanged: if \(k\mid mABD-1\), then \(mAB\) is a unit modulo k. All divisor estimates are uniform since \(s<X\).
4. The compatibility condition remains \(g\mid BA'-B'A\). The small-gcd cancellation with \(H_d\) is unchanged: at each prime power where the prime divides s, \(mAB\) is a unit, so conditioning on s there leaves A,B uniformly distributed on unit pairs. The large-gcd and truncation bounds are identical: D and \(D'\) are in single progressions whenever the respective divisibility conditions are possible, and in the equal-ratio case \((g,mAB)=1\) still implies \(g\mid D'-D\). The diagonal still contributes exactly the first moment in the predicted sum. The prefactors \(1/m\) and \(1/m^2\) are bounded by 1.

These observations prove (1), without using a prime-distribution result that depends on the numerator.

## Simultaneous conclusion

The product in \(\kappa_m\) lies between 1 and an absolute finite constant. By (1) and Chebyshev the proportion with \(Z_{m,X}(q)<\kappa_m L^3/2\) is \(O(m/L^3)\), using \(K=2\) and large fixed J. Summing over \(1\le m\le(\log(2X))^{3/2-\delta}\) costs \(O_\delta(L^{-2\delta})\). Hence the number of failing primes in \((X,2X]\) is \(O_\delta(X/(\log X)^{1+2\delta})\). Dyadic summation proves the assertion. The same proof permits any numerator ceiling \(o((\log q)^{3/2})\), by taking the supremum of its ratio to \((\log q)^{3/2}\) on each dyadic interval.
