# Two simultaneous roughness upgrades by sieving the exponent

16 December 2026. **Unrefereed addendum, no priority claim.** Applies to the finite lists in **adaptive-shared-chebotarev**, including \(B=6\) with both \(W=15,80\). The latter pair also follows using only the shifted-prime input in **adaptive-shared-rough** as explained below. This is not a prime-value theorem.

Write \(L=\log\log N\). By a new choice of the common exponent sequence, one may keep all conclusions, in particular the double-exponential lower bound on distinct unordered splits, and strengthen them as follows.

* Every prime factor of \(N=1+WB^E\), other than the unavoidable primes dividing \(W+1\) but not B, exceeds
\[
                              c\,L^2\log L .
\]
* For every prime \(p\le c L\log L/\log\log L\), the input is \(1\bmod p\) if \(p\mid B\), and \(W+1\bmod p\) otherwise. In particular, if \(W+1\) is a square with radical dividing B, **every** such prime sees a nonzero square. This does not say N is a square: each sign witness of the companion sees a nonsquare.

Here \(c>0\) depends on the finite lists. These are existence statements on a constructed sequence, not estimates for typical exponents. The second conclusion uses the extra elementary sieve in §4; omitting that section still proves the first. The simultaneous estimates concern **fixed finite lists**, not an unrestricted collection of fourth-power multiples.

## 1. Allow a higher dyadic level

Retain the parameter x of the companion and put
\[
      y=\log x,\qquad U=\delta y^2\log y,\qquad
      V=y\log y/\log\log y,\qquad k=\lceil\log_2 U\rceil
\]
for a sufficiently small fixed \(\delta>0\) chosen below. Take x sufficiently large throughout. Use this k in **adaptive-shared-chebotarev**, §§2–4, up to and including the choice of the odd \(t_B\)'s, **not** the final choice of \(\Lambda\). The modulus factor G is now \(O(y^2\log y)\), still polylogarithmic in x. The conductor inequality \(\log\Delta\le3\eta\log x\), the treatment of real characters, and the bound \(\exp(c_1\log x/\log\log x)\) on the number of witnesses all hold unchanged, decreasing \(c_1\) if needed. Increasing G by this factor changes only a polynomial in y in the pigeonhole bound.

**Alternative for the pair \(B=6,\ W=15,80\) using AGP.** In **adaptive-shared-rough** §1 the old condition \(G<\log x\) was convenient, so just invoking the *statement* of AGP Theorem 2.1 with larger G would leave a gap. Instead use the [proof on pp. 714–715](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=12). In the last paragraph of p. 714 the exceptional integers are chosen as primitive character conductors with a zero in the stated region. On p. 715, any such conductor below \(x^{\eta_{\epsilon,\delta}}\) belongs to the unique possible exceptional primitive character of Landau–Page there. This character must be real: its conjugate otherwise gives another in the same region. A real primitive character with modulus dividing \(G=2^{k+2}\cdot15\cdot7\cdot79\) has conductor dividing \(8\cdot15\cdot7\cdot79\), since every unit \(1\bmod8\) is a square modulo every higher power of 2. Thus **no** exception can divide G for large x: such an exception would be polylogarithmic, hence below the indicated power of x, but would have bounded conductor, whereas all exceptions exceed \(\log x\). The proof of AGP uses sufficiently small fixed parameters; using smaller ones to obtain the looser numerical range in the companion makes no difference here. Remove primes of D as before. This proves the required sign blocks and bound without the general Kummer-field argument.

## 2. Preload the exponent

Define
\[
  P=\operatorname{lcm}\left(
       \prod_{\ell\le y,\ \ell\ {\rm prime}}\ell^{\lfloor\log U/\log\ell\rfloor},
       \quad \operatorname{lcm}_{p\le V,\ p\ {\rm prime}}(p-1)\right)
\]
and let \(\Lambda\) be the odd part of P. The first product has logarithm at most \(\pi(y)\log U=O(y)\); the second has logarithm \(O(y)\) by §4. The latter can be omitted if only the prime-factor bound is wanted. Since \(V<U\) and \(2^k\ge U\), set
\[
                         E_0=2^k D\Lambda\prod_B t_B .
\]
This is a multiple of P and of every integer up to y. The prime-power loading here is important: just including primes \(\le y\) would not suffice.

For any positive **odd** \(z\le \exp(C y)\), taking \(E=E_0 z\) leaves \(v_2(E)=k\) and preserves all prescribed congruences \(B^E\equiv-1\bmod q\) at every corresponding witness q, because the extra multiplier is odd. Thus all denominator formulas, nonsquareness and multiplicity survive. For fixed C the bounds \(D\le E\le \exp(O(y))\) give
\[
                          \log\log N=\log E+O_B(1)\asymp y.
\]
Already \(p-1\mid E\) for all primes \(p\le V\), giving the second assertion. We choose z next for the first assertion.

## 3. Avoiding all small prime factors simultaneously

Let h be the number of pairs \((B,W)\). Consider every prime \(p\le U\) and every pair. The cases \(p\mid WB\) are automatic. If \(p\nmid WB\) but \(p\mid W+1\), it is one of the explicit exceptions, so omit that case. Otherwise put \(a=B^{E_0}\bmod p\). If \(a=1\), it gives no bad z. If \(a\ne1\), its order r is \(>1\) and supported entirely on primes \(\ell>y\), since \(p-1\le U\) and all smaller prime powers up to U are in \(E_0\). If
\[
                                    a^z\equiv-1/W\bmod p
\]
has any solution, it forces a single residue modulo r and hence a single residue modulo a chosen prime \(\ell\mid r\). Forbid that one residue modulo this one \(\ell\). This is a **sufficient** exclusion, not necessarily an equivalent one. In particular \(\ell\mid p-1\); we never need to assume \(p-1\) has just one large factor.

Write \(\nu_\ell\) for the number of distinct residues forbidden modulo \(\ell\). Then
\[
                \nu_\ell\le h\,\#\{p\le U:\ p\equiv1\bmod\ell\}.
\]
For \(y<\ell\le y^{3/2}\), the [Brun–Titchmarsh inequality, e.g. Elsholtz–Tao (A.10)](https://arxiv.org/pdf/1107.1010#page=49) gives
\[
                   \nu_\ell/\ell \ll hU/(\ell^2\log y)
\]
since \(\log(U/\ell)\gg\log y\). For larger \(\ell\) count integers to get \(\nu_\ell/\ell\le hU/\ell^2\). Choosing \(\delta\) small depending only on h gives \(\nu_\ell/\ell\le1/2\) in both ranges for large y, and
\[
        S=\sum_{\ell>y}\nu_\ell/\ell \ll_h y/\log y .
\]
Indeed \(\sum_{\ell>y,\ \ell\ {\rm prime}}\ell^{-2}\ll1/(y\log y)\) by the ordinary prime upper bound, and even summing over **integers** above \(y^{3/2}\) costs \(O_h(y^{1/2}\log y)\). Without Brun–Titchmarsh, taking \(U=\delta y^2\) instead and counting integers for every \(\ell\) gives the corresponding slightly weaker conclusion.

For completeness, sieve the odd numbers \(z=2n-1,\ 1\le n\le Z\). All moduli \(\ell>y\) are odd, so the forbidden-set sizes are unchanged in n. Write \(Y=y/\log y\), choose an odd integer \(t=O_h(Y)\) with \(t\ge10(S+Y)\), and use inclusion-exclusion up to order t, a lower bound by Bonferroni. By CRT a subset I of the primes gives
\[
                 Z\prod_{\ell\in I}(\nu_\ell/\ell)
                     +O\!\left(\prod_{\ell\in I}\nu_\ell\right)
\]
integers lying in all its forbidden sets. The full main-term proportion is at least
\(\prod_\ell(1-\nu_\ell/\ell)\ge e^{-2S}\).
Truncating changes it by at most \(S^{t+1}/(t+1)!\le(eS/(t+1))^{t+1}<e^{-2S}/2\) for large y, using the next Bonferroni term for independent events. The sum of all rounding errors is bounded by
\[
             (1+\textstyle\sum_\ell \nu_\ell)^t
                    \le(1+h\pi(U))^t \le\exp(O_h(y)),
\]
since only one prohibition per prime and pair was made. Taking \(Z=\lfloor\exp(C_0 y)\rfloor\) with \(C_0\) large enough makes the lower bound positive. Thus a suitable odd z exists with \(z\le\exp((C_0+1)y)\). This excludes every nonexceptional prime \(p\le U\), proving the first assertion. Passing to a strictly increasing subsequence of E is harmless.

## 4. Optional elementary input: a small lcm for shifted primes

We prove
\[
                 \log\operatorname{lcm}_{p\le v,\ p\ {\rm prime}}(p-1)
                        \ll v\log\log v/\log v.                    \tag{4}
\]
At \(v=V\) this is \(O(y)\). Prime powers of exponent at least 2 contribute \(O(\sqrt v\log v)\) to the logarithm by counting their bases. Primes \(\ell\le v/\log v\) contribute \(O(v/\log v)\) by Chebyshev's bound. A larger prime divisor of some \(p-1\) gives \(p=m\ell+1\), with \(m<\log v\). We use
\[
    \#\{n\le X:n,mn+1\ {\rm both\ prime}\}
       \ll \left(\frac{m}{\varphi(m)}\right)^2
                         \frac{X}{(\log X)^2}.                    \tag{5}
\]
Using (5) at \(X=v/m\) and multiplying by \(\log v\), we obtain (4), since
\(\sum_{m\le M}(m/\varphi(m))^2/m\ll\log(2M)\).
The last estimate follows by expanding \(\prod_{p\mid m}(1+O(1/p))\) over squarefree divisors and using convergence of \(\prod_p(1+O(1/p^2))\).

Here is a short proof of (5) to fix uniformity. Set \(z=X^{1/20}\) and use squarefree indices \(d\le z\) coprime to \(2m\). Then \(d\mid n(mn+1)\) occupies \(2^{\omega(d)}\) residue classes. On squarefree integers coprime to \(2m\) write \(g(d)=\prod_{p\mid d}2/p\) and \(h(d)=\prod_{p\mid d}2/(p-2)\). Put \(H=\sum_{d\le z}h(d)\) on the stated indices. Choose real weights by
\[
                \sum_{d\le z:\ r\mid d}\lambda_d g(d)=\mu(r)h(r)/H
                  \qquad(r\text{ fixed}),
\]
with all sums on those indices. Möbius inversion gives \(\lambda_1=1\) and
\(|\lambda_d|\le h(d)/g(d)\le d\).
For prime pairs with \(n>z\) the square
\((\sum_{d\mid n(mn+1)}\lambda_d)^2\)
is 1; all other n give nonnegative values. Summing costs at most
\[
 X\sum_{d,e}\lambda_d\lambda_e g([d,e])+O(z^6)
    =X\sum_r \frac{1}{h(r)}
           \left(\sum_{d:\ r\mid d}\lambda_d g(d)\right)^2+O(z^6)
    =X/H+O(z^6)
\]
because \(1/g((d,e))=\sum_{r\mid(d,e)}1/h(r)\). The crude error uses \(|\lambda_d|\le z\) and \(2^{\omega([d,e])}\le z^2\). Here \([d,e]\) means lcm.

Finally \(H\gg(\varphi(m)/m)^2(\log z)^2\). Indeed take the full product of \(1+h(p)\) over \(p\le z^\alpha,\ p\nmid2m\), for sufficiently small absolute \(\alpha>0\). Under these weights the mean of \(\log d\) is \(\sum 2\log p/p\ll\alpha\log z\), so at least half the weight is on \(d\le z\). The product is \(\gg(\varphi(m)/m)^2(\log z)^2\) by \(1+h(p)=(1-2/p)^{-1}\ge(1-1/p)^{-2}\) and the ordinary harmonic sum or Mertens' product bound. This proves (5) after the harmless \(n\le z\) cases, and completes (4).