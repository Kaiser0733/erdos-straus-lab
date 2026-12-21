# Two rough, locally square families with many splits from one moving divisor

16 December 2026. **Proof candidate, no priority claim.** This uses a classical shifted-prime construction of Prachar/Alford–Granville–Pomerance. The new assertion here is the stated application to two specified inputs at the same exponents. It proves neither the unrestricted Erdős–Straus conjecture nor that either family contains infinitely many primes.

## Statement

There is an increasing sequence of positive integers E tending to infinity with all of the following properties **simultaneously** for
\[
                    N_{15}=1+15\cdot6^E,\qquad
                    N_{80}=1+80\cdot6^E .
\]

1. These are nonsquares in the classes \(121,361\bmod840\), respectively. Every prime factor of either N is at least \(c_1\log\log N\).
2. Each N has at least
\[
               \exp\!\left(\exp\!\left(
               c_2\,\frac{\log\log N}{\log\log\log N}\right)\right)
\]
**distinct unordered triples** of distinct positive integers \(x,y,z\) with \(4/N=1/x+1/y+1/z\). Here \(c_1,c_2>0\) are absolute constants, and logs are natural. All splits counted at 15 use the same shift 14; at 80 they use the same shift 79.
3. Yet for every fixed modulus, both sequences eventually lie in a **unit square** class modulo it. On either sequence, every fixed finite menu of rational functions of **N alone** succeeds at most finitely often. This is a method restriction. It does not apply to algorithms, moving divisors, variable-degree formulas, or formulas allowed auxiliary roots of \(N-1\).

The estimates are lower bounds on this constructed sequence, not typical counts. “Rough” refers only to the stated lower bound on prime factors.

## 1. Making many primes share the same exponent

We use the primary source [W. R. Alford, A. Granville, C. Pomerance, *There are infinitely many Carmichael numbers*, Annals of Mathematics 140 (1994), Theorem 2.1, p. 712](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=10). Take their \(A=3\) (the paragraph above the theorem allows \(A>12/5\)), \(\delta=1/12,\ \epsilon=1/2,\ y=x\). In particular, for every sufficiently large x there is a set of \(O(1)\) exceptional integers, **each exceeding \(\log x\)**, such that every modulus \(1<h<x^{1/4}\) divisible by none of them and every reduced class a modulo h satisfy
\[
              \#\{q\le x:\ q\text{ prime},\ q\equiv a\bmod h\}
              \ge {x\over 2\varphi(h)\log x}.
\]
This follows from their weighted estimate by bounding each prime weight above by \(\log x\). We also use the usual prime number theorem and its equivalent Chebyshev-sum form.

Put \(R=7\cdot79\),
\[
 k=\left\lfloor\log_2\!\left({\log x\over 8\cdot15R}\right)\right\rfloor,\qquad
 G=2^{k+2}\cdot15R .
\]
For large x we have \(k\ge2,\ G\le(\log x)/2,\ 2^k\asymp\log x\). Choose one reduced class a modulo G by
\[
 a\equiv1+2^{k+1}\pmod{2^{k+2}},\quad
 a\equiv2\pmod3,\quad a\equiv1\pmod5,\quad a\equiv-1\pmod R.
\]
Every prime q in this class has \(q\equiv1\bmod8,\ v_2(q-1)=k+1\), and
\[
                       \left(\frac6q\right)=-1
\]
by quadratic reciprocity.

Start with the product of primes up to \((\log x)/16\) excluding primes dividing G. From this product remove at most one prime for each exceptional integer that divides G times the product, choosing a prime factor outside G. This is possible because the product is squarefree, coprime to G, and no exception divides G itself. The resulting odd squarefree D satisfies
\[
 \gcd(G,D)=1,\quad
 \log D=(1/16+o(1))\log x,\qquad
 \tau(D)\ge \exp(c_3\log x/\log\log x)
\]
for some \(c_3>0\), by the prime number theorem. Indeed only a bounded number of primes were lost, and every retained prime doubles the number of divisors. Every \(Gd\), for \(d\mid D\), is below \(x^{1/4}\) and avoids every exception.

By a dyadic subdivision, some interval \([H,2H)\) contains at least \(\tau(D)/O(\log x)\) divisors d of D. For each such d, the congruences
\[
                      q\equiv a\bmod G,\quad q\equiv1\bmod d
\]
give a reduced class modulo \(Gd\). The theorem thus gives at least \(x/(4GH\log x)\) such primes \(q\le x\) for each d. Count **pairs** \((q,d)\). The integer \(t=(q-1)/d\) has at most \(x/H\) possible values. Some single t therefore has
\[
                 L\gg \frac{\tau(D)}{G(\log x)^2}
                    \ \ge\ \exp(c_4\log x/\log\log x)
\]
associated pairs for sufficiently large x and some \(c_4>0\). At fixed t, these have distinct q since \(q=1+td\). Write \(t=2^{k+1}t_0\), with \(t_0\) odd as all d are odd.

Let \(\Lambda\) be the odd part of \(\operatorname{lcm}(1,\ldots,2^k)\), and take
\[
                          E=2^k t_0 D\Lambda .
\]
Then \(D\le E\le x^{O(1)}\), since \(t\le x\) and \(\log\Lambda=O(2^k)\) by the Chebyshev bound for prime powers. Also E is a multiple of every integer up to \(2^k\). For each of the L distinct primes just produced,
\[
                \frac{E}{(q-1)/2}=(D/d)\Lambda
\]
is odd. Euler's criterion gives \(q\mid6^E+1\). This last property is simultaneous for all L primes.

## 2. Turning subsets into distinct triples

Write \(X=6^E\). For each odd-cardinality subset of the L primes, let Q be its product. Then
\[
                   Q>1,\quad Q\mid X+1,\quad Q\equiv1\bmod8,
                   \quad Q\equiv-1\bmod 7\cdot79.
\]
There are \(2^{L-1}\) different Q by unique factorization.

**At \(N=1+15X\).** Put \(f=15(X+1)/Q,\ h=(N+f)/56\). We have \(fQ=N+14\), and
\[
                    Q(N+f)=(Q+1)N+14.
\]
The right side vanishes modulo 7 and modulo 8, as \(Q\equiv1\bmod8\) and \(N\equiv1\bmod8\). Since \((Q,56)=1\), h is a positive integer. The **increasing** triple is
\[
                          (14h,\ 14Qh,\ NQh).
\]
Indeed \(56Qh=(Q+1)N+14\), and \(N>14\). Recover Q as the second denominator divided by the first.

**At \(N=1+80X\).** Put \(K=(N+79)/4=20(X+1),\ H_0=K/Q,\ u=(Q+1)/79\). These are positive integers. The increasing triple is
\[
                         (K,\ NH_0u,\ NH_0uQ).
\]
The latter two reciprocals sum to \(79/(NK)\); and \(NH_0u>K\) since \(N(Q+1)>79Q\). Recover Q as the third denominator divided by the second.

This injects the odd subsets into unordered triples in **both** families. Since
\(\log\log N=\log E+O(1)\asymp\log x\), the lower bound \(2^{L-1}\) implies the stated double-exponential bound with a suitably small absolute \(c_2\). As \(E\ge D\to\infty\), one may take a strictly increasing subsequence of exponents.

## 3. The inputs are rough nonsquares

For \(p=2,3\) the inputs are \(1\bmod p\). Every prime \(5\le p\le2^k\) satisfies \(p-1\mid E\), so \(6^E\equiv1\bmod p\). Hence our inputs are \(16,81\bmod p\), respectively, nonzero squares. Thus every prime factor exceeds \(2^k\gg\log\log N\).

The same argument works at every **fixed prime power**: the powers of 2 and 3 eventually divide \(6^E\), and the totient of each other fixed prime power eventually divides E. The Chinese remainder theorem proves the assertion on unit squares and immediately gives the claimed residues modulo 840.

Neither input is itself a square once \(E\ge10\). If it were \(y^2\), the consecutive coprime integers \((y-1)/2,(y+1)/2\) would have product
\[
  5\cdot2^{E-2}3^{E+1}\quad\text{or}\quad 5\cdot2^{E+2}3^E.
\]
One would contain the full power of 3, hence be at least \(3^E\); the other would be at most \(20\cdot2^E\). But \(3^E>20\cdot2^E+1\).

## 4. Why fixed rational menus do not explain these splits

For clarity, here is the precise deduction using the integral-polynomial classification proved in **pointwise-inert17.md**, §2, following [Salez, §§2.1–2.3](https://arxiv.org/pdf/1406.6307). The positive construction and multiplicity bound above do not use this section.

If a finite menu of rational functions in N works infinitely often, fix one successful triple on an infinite subsequence. Its coefficients may be taken rational even if arbitrary complex coefficients were initially allowed: interpolate each reduced quotient of given numerator and denominator degrees at sufficiently many rational input-output pairs. Uniqueness up to scale follows by cross-multiplication. Polynomial division now makes each quotient polynomial; a proper part tends to zero, whereas fractional parts of the polynomial part have a bounded common denominator at integers. The reciprocal identity holds identically by the infinite successes. Let m clear their coefficients and be a positive multiple of 8. For any sufficiently late successful input n, \(P(T)=n+mT\) is primitive with \(n\equiv1\bmod4\), and substitution gives a triple of **integer-coefficient** polynomials in T with positive leading terms.

The classification necessarily supplies an \(s>0,\ s\equiv3\bmod4\), and either D or one of the K1, K2 and J2 tests. Use the compatible unit-square limit \(\xi\) of the chosen sequence, equal to 1 at 2 and 3 and equal to 16 or 81 at all other primes. All polynomial congruences can be evaluated there: \(\xi\equiv n\bmod m\), so \(T=(\xi-n)/m\) is integral at every prime. Equivalently first fix the finitely many required congruences, then take a still later success in the same progression.

* In D, a divisor \(d\mid((s+1)/4)^2\) must have \(4\xi d\equiv-1\bmod s\).
* Otherwise \(H=(\xi+s)/4\) or \((s\xi+1)/4\), and \(t\mid H^2\) at every prime, with \(4t\equiv-1\) or \(-\xi\bmod s\). More precisely the polynomial divisor is \(t=d(H/F)^j\), where F is the positive fixed content of the linear polynomial H, \(d\mid F^2,\ 0\le j\le2\).

Both are impossible. For any odd prime p dividing \((s+1)/4\) in D or F otherwise, \(-s\) is a unit square modulo p, hence \((p/s)=(-s/p)=1\). A factor 2 forces \(s\equiv7\bmod8\), so \((2/s)=1\) as well. Therefore d and F have Jacobi symbol +1 modulo s. Also \(4H\equiv \xi\) or \(1\bmod s\), so H is a unit square modulo s and t has symbol +1. But \((-1/s)=(-\xi/s)=-1\). This proves the fixed-menu obstruction, independently of how a formula might be selected at each input.