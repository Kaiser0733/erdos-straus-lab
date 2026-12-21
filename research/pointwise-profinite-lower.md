# A near-matching lower bound, and what the digit count measures

16 December 2026. Proof candidate; no priority claim. Read after **pointwise-profinite-powers**, **pointwise-profinite-average** and **pointwise-algebraic-menus**. These are results about finite formulas, not all algorithms.

## Exact quantifier

For an odd prime q and a nonsquare \(a\bmod q\), the following are equivalent.

1. Every q-adic lift u of a has a polynomial hit at the profinite point equal to u at q and 1 at all other primes.
2. **There exists** some positive integer L coprime to q and some finite rational-function menu providing a split for every sufficiently large prime \(p\equiv a\bmod q,\ p\equiv1\bmod L\).
3. As in 2, allowing a finite algebraic menu, and even allowing the restriction that q be the least positive quadratic nonresidue modulo p.

For 1 implies 2, each hit \(N=mT+n\) covers a cylinder of q-adic digits, of length \(v_q(m)\); take refinements to ensure this length is positive. These cover the full first-digit cylinder by assumption, so finitely many suffice by compactness (or finite branching and the infinite-path lemma). Let L be the lcm of the q-free parts of their moduli m. Every sufficiently large p in 2 belongs to at least one of those progressions: the q-part by the covering and the remaining part by \(p\equiv1\bmod L\). Substitute \(T=(p-n)/m\) in its three integral polynomials. This gives 2. The implication 2 to 3 is immediate; the contrapositive of 3 to 1 is proved in the companion notes by approximating an unhit lift using a reduced subprogression and discarding the sparse genuinely nonlinear branches of algebraic menus.

Consequently \(H(q)\) in **pointwise-profinite-average** is exactly the number of these digits with the *existential* L quantifier. It does not count the generally more restrictive case \(L=1\).

## Lower bound with no first-digit collisions

With \(H_1(q)\) the number of row-I or row-II hits at \(e=1\), we have
\[
      X(\log X)^2
       \ll \sum_{q\le X} H_1(q)
       \le \sum_{q\le X}H(q)
       \ll X(\log X)^2\log\log X .
\]
Only the first assertion needs proof. In fact the same lower bound holds using just row II. The upper bound for row II alone, at \(e=1\), is \(O(X(\log X)^2)\) by [Elsholtz–Tao, Theorem 1.1](https://arxiv.org/pdf/1107.1010), since an ordered Type II split determines its mark. Thus row II alone already gives the indicated order, and all the extra digits contributed by powers \(e>1\) together are lower order by **pointwise-profinite-average**.

Use [Alford–Granville–Pomerance, *There are infinitely many Carmichael numbers*, Theorem 2.1, p. 712](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=10), with their \(A=3,\delta=1/12,\epsilon=1/2,y=X\). Apart from multiples of \(O(1)\) exceptional integers each \(>\log X\), every modulus \(1<s<X^{1/4}\) and every reduced residue class modulo s contain at least \(X/(2\varphi(s)\log X)\) primes q up to X, by bounding the weights above by \(\log X\). We need this only for sufficiently large X. See also **adaptive-shared-rough** for a different use of this input.

Take
\[
    A,B\le X^{1/64},\quad (A,B)=1,\qquad
    X^{1/16}\le D\le X^{1/8},\qquad s=4ABD-1,
\]
all positive integers. Then \(X^{1/16}<s<X^{1/4}\) for large X. For each A,B omit the D making s divisible by any exceptional integer h. Each h removes at most one class of D modulo h (or none if \(4AB\) is noninvertible), costing
\[
      \ll (\log X)/h+ X^{-1/16}=O(1)
\]
in harmonic weight by partial summation. Thus the remaining D still have total harmonic weight \(\gg\log X\), uniformly.

Take all primes
\[
               \sqrt X<q\le X,\qquad q\equiv-B/A\bmod s.
\]
There are \(\gg X/(s\log X)\) for each retained tuple by the quoted theorem. Set \(C=(qA+B)/s\). Then A,B,C,D are positive and q-units (for C use \(q\nmid Bs\)); they satisfy row II at \(e=1\). Their mark is \(-B/C\equiv-s\bmod q\). This is a nonsquare: \(s\equiv3\bmod4\) gives \((-s/q)=(q/s)\), and \((q/s)=(-B/A\,/\,s)=-1\) because every prime factor of AB divides \((s+1)/4\), hence has Jacobi symbol +1 at s by reciprocity, including the possible prime 2.

These marks have **no collisions** at a fixed q among the generated tuples. Indeed equal marks give the same s since \(s<\sqrt X<q\). Therefore \(B/A\equiv B'/A'\bmod s\), and both cross-products are at most \(X^{1/32}<s\). They must be equal as integers. The coprimalities recover A,B, and then s recovers D. Summing the prime counts thus yields
\[
 \sum_{q\le X}H_1(q)\gg
 \frac X{\log X}\sum_{\substack{A,B\le X^{1/64}\\(A,B)=1}}
          \frac1{AB}\sum_{D\ \mathrm{retained}}\frac1D
       \gg X(\log X)^2.
\]
For the final step, noncoprime pairs remove at most the fraction \(\sum_{j\ge2}j^{-2}<1\) of the unrestricted harmonic double sum by a union bound over common divisors. This completes the lower bound. It is an aggregate over q; it is not a lower bound of order \((\log q)^3\) for every q or even a density-one assertion.
