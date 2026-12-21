# Nearly maximal fixed-shift multiplicity with no fixed algebraic menu

16 December 2026. **Unrefereed proof candidate. No priority claim.** This theorem is independent of the perfect-power/Siegel arguments, the finite grids and the AGP and uniform-Chebotarev notes. It uses ordinary Hilbert irreducibility and ordinary Chebotarev for **fixed** fields only, with an arbitrarily slow diagonal passage. Prime values of N are **not** asserted.

## Statement

Choose a nonempty finite list of positive integers W, each divisible by 4 or congruent to 7 modulo 8. Choose any fixed real \(0<\delta<1\). There is a **single** strictly increasing sequence \(X_i\) of positive integers such that simultaneously for each W, writing \(N=1+WX_i\):

1. N is nonsquare. There are thresholds \(T_i\sim\delta\log N\) such that \(N\equiv1\pmod m\) for **every** positive integer \(m\le T_i\). In particular every prime factor exceeds \(T_i\), and every prime up to \(T_i\) sees the square 1.
2. The number of distinct unordered splits of \(4/N\) into three **distinct** positive unit fractions is at least
\[
    \exp\!\left(\left((1-\delta)\log b_W+o(1)\right)
                          \frac{\log N}{\log\log N}\right),\qquad
       b_W=\begin{cases}3&4\mid W,\\ 2&W\equiv7\bmod8.\end{cases}
\]
For \(4\mid W\), **all** counted splits have the prescribed smallest denominator \((N+W-1)/4\).
3. Yet **every fixed finite algebraic menu of arbitrary degree** succeeds only finitely often on this sequence, even with no prescribed denominator and no distinctness requirement. A menu here is a finite list of nonzero \(G(N,Y)\in\mathbb C[N,Y]\). Each denominator Y may be any positive integer root at the given N of any equation on the list. Selections can vary arbitrarily from input to input. This does not bar algorithms using factorizations, varying moduli, or an unbounded family of formulas.

The trade-off is literal: \(\delta\) can be as small a positive constant as desired, so the coefficient for \(4\mid W\) approaches \(\log 3\). For comparison, [Elsholtz–Tao, Theorem 1.8](https://arxiv.org/pdf/1107.1010#page=7) give the coefficient \(\log 3\) for total ordered solution counts infinitely often. No improvement of their total count is claimed. The point here is the **simultaneous** roughness, local squares, fixed-shift count and algebraic-menu exclusion.

## 1. One congruence kills one nonlinear equation

Enumerate all polynomials \(G_j(N,Y)\in\mathbb Z[N,Y]\) of Y-degree at least two irreducible over \(\mathbb Q(N)\) as polynomials in Y. For each j choose a rational number \(a_j\) at which the leading coefficient does not vanish and \(G_j(a_j,Y)\) is irreducible of the same degree over \(\mathbb Q\). This is classical [Hilbert irreducibility, e.g. Zywina, §1.1, Theorem 1.1](https://davidzywina.github.io/papers/Quantitative-HIT.pdf#page=1): divide by the leading coefficient to work with a monic polynomial, and keep the generic transitive Galois group in its permutation action on the roots, excluding finitely many bad specializations.

A positive proportion of rational primes r have the property that \(G_j(a_j,Y)\) has **no** root modulo r. Indeed its Galois group acts transitively on at least two roots. The mean number of fixed points is one, by counting pairs consisting of an element and a fixed root. The identity fixes at least two roots, so some element has none. Its conjugacy class has positive Chebotarev density in the splitting field. Away from finitely many primes (including all coefficient denominators, the denominator of \(a_j\), the leading coefficient and discriminant after clearing denominators), Frobenius fixes a root if and only if there is a root modulo r. This uses the ordinary [Chebotarev prime-counting theorem, e.g. Thorner–Zaman, (1.1)](https://arxiv.org/pdf/1803.02823#page=1) in a fixed field, so for each fixed j the number of good r in \((T,2T)\) tends to infinity with T.

For each stage i we may therefore choose an arbitrarily large integer \(T=T_i\) and a different prime \(r_{W,j}\in(T,2T)\) for each pair of W and \(j\le i\), avoiding all primes dividing any W, with the no-root property for j. Take T so large also that \(i\log(2T)=o(T)\) along the stages (e.g. impose \(i\log(2T)\le T/i\)). This is a **diagonal** choice: no uniform estimates as j grows are needed.

## 2. One common Chinese remainder construction

Let \(s_W=W-1\), let \(h_W\) be its odd part, and put \(R=\operatorname{lcm}_W h_W\). Each \(h_W\equiv3\bmod4\). Set \(A=(1-\delta)/\delta\). Use all primes q in
\[
          2T<q\le(2+A\varphi(8R))T,\qquad
          q\equiv1\bmod8,\qquad q\equiv-1\bmod R.
\]
These are one fixed reduced class modulo \(8R\); the prime number theorem for arithmetic progressions gives their number
\(L=(A+o(1))T/\log T\) and the sum of their logarithms \((A+o(1))T\).

Write \(D_T=\operatorname{lcm}(1,\ldots,T)\). Impose
\[
 \begin{aligned}
    X&\equiv0\bmod D_T,\\
    X&\equiv-1\bmod q &&\text{for every listed q},\\
    X&\equiv(a_j-1)/W\bmod r_{W,j} &&\text{for each }W,\ j\le i .
 \end{aligned}
\]
All inverses in the last row exist. The moduli are pairwise coprime by their disjoint prime ranges. Let M be their product; take the unique solution \(M<X_i\le2M\). We can ensure strict increase by taking each T sufficiently large. The prime number theorem gives \(\log D_T=(1+o(1))T\), while the last row costs only \(o(T)\). Therefore
\[
                 \log N=(1+A+o(1))T,\qquad
           L=(1-\delta+o(1))\frac{\log N}{\log\log N}.
\]
The small-modulus assertion follows at once. For every listed q, \(N\equiv-s_W\bmod q\), and quadratic reciprocity yields
\[
       (N/q)=(-s_W/q)=(h_W/q)=(q/h_W)=(-1/h_W)=-1
\]
using \(q\equiv1\bmod8\). Thus each q independently proves nonsquareness for every W.

## 3. Many splits for the same shift

Write \(X=X_i,\ s=W-1\). The full product of all L sign primes divides \(X+1\).

**Case \(4\mid W\).** Let \(K=(N+s)/4=(W/4)(X+1)\). For each q make one of three choices: put q into U, put q into V, or leave it unused. Here U,V are products initially 1. Keep choices with odd total support and orient by \(U>V\). This is possible because \(U,V\) are coprime and not both 1. Then
\[
     UV\mid K,\qquad s\mid U+V,\qquad
     H=K/(UV),\quad t=(U+V)/s .
\]
The middle divisibility holds because each q is \(-1\bmod s\) and U,V have opposite support parities. The increasing triple is
\[
                           (K,\ NHVt,\ NHUt).
\]
Indeed the last reciprocals sum to \(s/(NK)\); \(N(U+V)>sU\) gives \(NHVt>K\). The ratio of the largest two recovers \(U/V\) in lowest terms, so unique factorization recovers every assignment up to the chosen orientation. Exactly
\[
                           (3^L-(-1)^L)/4
\]
triples result: odd support halves the signed binomial sum and orienting divides by two once more.

**Case \(W\equiv7\bmod8\).** Take any odd-cardinality subset of the sign primes and let Q be its product. Set \(f=W(X+1)/Q,\ d=(N+f)/(4s)\). Then \(d\) is an integer: \(Q(N+f)=(Q+1)N+s\) vanishes modulo \(s/2\) and modulo 8 by \(Q\equiv-1\bmod(s/2),\ Q\equiv1\bmod8,\ N\equiv1\bmod8,\ s\equiv6\bmod8\); also \((Q,4s)=1\). Use
\[
                            (sd,\ sQd,\ NQd).
\]
The reciprocal identity is precisely \(4sQd=(Q+1)N+s\). Ordering follows from \(Q>1,\ N>s\), and the ratio of the smallest two recovers Q. This gives \(2^{L-1}\) triples. Both cases prove the asserted lower bound.

## 4. Even unrelated algebraic branches do not suffice

For any single nonzero complex polynomial in the proposed menu, express its coefficients in a basis for their finite-dimensional rational span. Every rational input-output pair on the polynomial also vanishes on **each** rational-coefficient component polynomial, by linear independence. Choose any nonzero component and clear denominators. If it involves only N it has finitely many successful inputs. Otherwise factor over \(\mathbb Q(N)\), clearing denominators in the factors, dropping at most finitely many specializations where this fails. All factors of Y-degree at least two are excluded for every sufficiently late stage by §§1–2: each is on the list up to clearing denominators, and its reduction at N has no root at its own selected prime. Hence a fixed finite menu can give infinitely many splits only if three **rational functions** of N do so simultaneously infinitely often, by finite selection.

Fix W and compose those three functions with \(N=1+WX\). Each must actually be a rational-coefficient polynomial in X: its proper fraction part tends to zero at infinity while the polynomial part at integers has bounded fractional denominator. Nonzero proper parts cannot vanish infinitely often. Write these polynomials as \(Y_1,Y_2,Y_3\). On the positive successes they give an identity, so
\[
                4/(1+WX)=\sum_{j=1}^3 1/Y_j(X)
\]
holds as rational functions. All three are positive for large positive X and stay positive on the entire nonnegative axis: above the largest alleged nonnegative zero of any of them each \(Y_j\ge(1+WX)/4\ge1/4\), contradicting that zero by continuity. This treats zero itself too.

Every fixed integer eventually divides \(X_i\), in particular a common coefficient denominator for the three polynomials. Integrality at a sufficiently late success therefore implies that all \(Y_j(0)\) are **positive integers**. At 0 the identity gives \(4=\sum_j1/Y_j(0)\le3\), impossible. This proves the exclusion with no prescribed shift or denominator. The construction does not ban a growing table or the divisors used above.