# One sequence for any finite sets of bases and shifts

16 Dec 2026. **Unrefereed proof candidate; no priority claim.** This strengthens the construction in **adaptive-shared-rough** and the abundance side of **adaptive-unbounded-signs**. It uses a deeper analytic input, stated below. The earlier elementary denominator identities and the separate AGP application do not depend on it.

## 1. The assertion

Fix any two nonempty finite sets:

* even integers \(B\ge2\), with **no** restriction on their prime support;
* positive integers \(W\equiv0\bmod4\) or \(W\equiv7\bmod8\).

There is a strictly increasing sequence of positive integers E, eventually divisible by every fixed positive integer, with the following properties. The **same E** works for every pair \((B,W)\). Write \(N=1+WB^E\).

* Every N is a nonsquare. It has at least
\[
           \exp\!\left(\exp\!\left(c\,\frac{\log\log N}
                                             {\log\log\log N}\right)\right)
\]
distinct unordered splits of \(4/N\) into three distinct positive unit fractions, for some \(c>0\) depending only on the two finite lists. They use the same shift \(W-1\).
* Every prime factor of N exceeds \(c'\log\log N\) **unless** that prime divides \(W+1\) but not B. The exceptional primes, if any, actually divide N eventually. No exceptions occur when \(\operatorname{rad}(W+1)\mid B\), where rad means the product of distinct prime factors.
* If moreover \(W+1\) is a square and \(\operatorname{rad}(W+1)\mid B\), the input is eventually a unit square modulo every fixed modulus. In this case any fixed finite menu of rational functions of N alone succeeds only finitely often.

As before, this is not an assertion about prime values, about **every** exponent, or about an impossibility for adaptive algorithms. The double-exponential expression is much smaller than N.

## 2. A sign prescription for each base

Set \(s_W=W-1\), let \(h_W\) be its odd part, and put \(R=\operatorname{lcm}_W h_W\). In both cases \(h_W\equiv3\bmod4\). For each base write \(B=b^{2^j}\) with b an even positive nonsquare and \(j\ge0\); strip maximal powers of two from the gcd of its prime exponents. The number j may depend on the base.

Choose a fixed odd T divisible by R and by every odd prime factor of every B, for example their lcm. Fix the unit class \(a\bmod T\) equal to \(-1\bmod R\) and \(1\) at every remaining prime factor of T. More explicitly take \(-1\) at all prime powers of T over R, and \(1\) at the others. For primes \(q\equiv1\bmod8,\ q\equiv a\bmod T\), the symbol \((b/q)\) is fixed, by quadratic reciprocity. Define \(u=1\) if the symbol is \(-1\), and \(u=2\) otherwise.

Let x tend to infinity and \(k=\lfloor\log_2\log x\rfloor\), so \(2^k\asymp\log x\). For each B prescribe a prime q by
\[
       v_2(q-1)=k+j+u,\qquad q\equiv a\bmod T,\qquad
       b^{(q-1)/2^u}\equiv-1\bmod q.                     \tag{1}
\]
When \(u=1\) the power condition already holds by Euler's criterion. When \(u=2\), a square but non-fourth-power condition is needed.

We next show that there are very many such primes sharing the odd part of \(q-1\) up to divisors of one smooth number.

## 3. Counting primes with a common field, including exceptional characters

The analytic ingredient is [J. Thorner and A. Zaman, *A unified and improved Chebotarev density theorem*, Theorem 1.4 and the paragraph above it](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-s.pdf#page=5). In their notation, for a Galois extension \(\mathcal L/\mathbb Q\), an abelian subgroup H with **fixed** fixed field K, and a central element g in H, set
\[
     \mathfrak Q=\max_{\chi\in\widehat H} N_{K/\mathbb Q}\mathfrak f_\chi,
             \qquad \Delta=D_K\mathfrak Q [K:\mathbb Q]^{[K:\mathbb Q]} .
\]
The norm is the absolute conductor norm. The theorem counts unramified rational primes up to x with Frobenius g by
\[
 \frac{\operatorname{Li}(x)-\theta(g)\operatorname{Li}(x^\beta)}
      {[\mathcal L:\mathbb Q]}
 \left(1+O\left(e^{-c_3\log x/\log\Delta}
                   +e^{-\sqrt{c_3\log x/[K:\mathbb Q]}}\right)\right)
                    \quad(x\ge\Delta^{c_2}),                       \tag{2}
\]
with absolute positive constants. The second main term is absent or arises from **one** real character \(\chi\in\widehat H\), with \(\theta(g)=\chi(g)\) and a real zero \(0<1-\beta<1/(8\log\Delta)\). The same field is used for every divisor below; this point matters for treating that character.

Take a sufficiently small fixed \(\eta>0\) and form
\[
 D=\prod_{\substack{p\le\eta\log x\\p\nmid 2T}}p,\qquad
 G=2^{k+j+u+1}T,\qquad m=GD .
\]
Here G, unlike D, depends on the chosen base. Thus \(G\asymp\log x\), and the prime number theorem gives \(\log D=(\eta+o(1))\log x\).

For \(u=1\) take the cyclotomic field \(\mathcal L=\mathbb Q(\zeta_m)\), \(H=\operatorname{Gal}(\mathcal L/\mathbb Q)\), \(K=\mathbb Q\). The required element on \(\mathbb Q(\zeta_G)\) is the reduced class specified by
\[
         a\bmod T,\qquad 1+2^{k+j+u}\bmod 2^{k+j+u+1}.
\]
For \(u=2\) take
\[
   K=\mathbb Q(i),\quad \alpha=\sqrt[4]b>0,\quad
   E_0=\mathbb Q(i,\alpha),\quad
   \mathcal L=E_0\,\mathbb Q(\zeta_m),\quad H=\operatorname{Gal}(\mathcal L/K).
\]
Indeed \(\alpha\) has degree four: if \(\alpha\in\mathbb Q(\sqrt b)\), then \(\sqrt b\) would be a square in that real quadratic field, impossible by its negative norm. The field generated by \(\alpha\) is real, so \(E_0\) has degree eight. Its nonabelian group has an order-four map \(\rho:\alpha\mapsto i\alpha\) fixing i, inverted by complex conjugation. The central involution \(\rho^2\) fixes exactly \(\mathbb Q(i,\sqrt b)\). This degree-four field is precisely \(E_0\cap\mathbb Q(\zeta_G)\) and also \(E_0\cap\mathbb Q(\zeta_m)\): it is contained in both cyclotomic fields by the quadratic conductor formula (the discriminant for the squarefree part of b divides \(8T\)), and the only larger possibility would make \(E_0\) abelian over \(\mathbb Q\).

The required element on \(E_0\mathbb Q(\zeta_G)\) is \(\rho^2\) on \(E_0\) combined with the displayed class modulo G. The latter acts trivially on i and \(\sqrt b\) by the chosen sign \(+1\), so the two actions are compatible. They define a central element; H is abelian by restriction into the product of \(\langle\rho\rangle\) and the cyclotomic group. An unramified prime q with this Frobenius satisfies \(\alpha^q\equiv-\alpha\) above q, giving exactly the last congruence in (1).

In either case there is a direct product
\[
            H=H_G\times(\mathbb Z/D\mathbb Z)^\times
\]
where \(H_G\) uses the corresponding field at G instead of m. This follows from CRT and, in the second case, the intersection just computed. Every lift of the prescribed element \(g_G\in H_G\) is central, since its restrictions to \(E_0\) when present and to the cyclotomic field are central. Moreover \([\mathcal L:\mathbb Q]\le 2\varphi(m)\).

We have \(\Delta\ll_{B,T} m^2\). In the cyclotomic case the character conductors divide m. In the second case take a fixed conductor modulus \(\mathfrak f_0\) for \(E_0/K\). The compositum over K has conductor dividing \(\mathfrak f_0\,m\mathcal O_K\): a ray generator congruent to 1 modulo this product acts trivially on \(E_0\), and its norm is 1 modulo m, hence its principal ideal acts trivially on the cyclotomic field by the cyclotomic Artin map. Taking norms proves the bound. In particular choose \(\eta\) so small that \(\log\Delta\le3\eta\log x\) for large x ensures both the range of (2) and relative error at most \(1/2\).

**Why an exceptional zero cannot spoil the count.** If the possible real character in (2) is nontrivial on the D component, remove **one** prime p of D on whose factor it is nontrivial, and put \(D'=D/p\). Do not change the field. In all other cases set \(D'=D\). If the character is trivial on the D component, it belongs to a fixed finite set of Hecke characters, independent of x. To see this, at the G level the kernel of reduction to the field at \(16T\) consists of squares in \(H_G\). Indeed its cyclotomic component is 1 at T and \(1\bmod16\), so has a square root \(1\bmod8\) with component 1 at T. This follows by lifting a square root from modulus 16 one bit at a time, replacing an odd root r by \(r+2^{n-1}\) as needed to pass from \(2^n\) to \(2^{n+1}\). In the quartic case take this root together with the identity on \(E_0\), compatible since it fixes \(\mathbb Q(i,\sqrt b)\). Thus every real character trivial on the D component factors through the fixed field at \(16T\). Inflation does not change its primitive Hecke L-function. These finitely many functions have no zeros sufficiently close to 1 (nonvanishing at 1 for a nontrivial finite-order character, a pole for the trivial one). Consequently for that case the numerator of (2) is \(\gg\operatorname{Li}(x)\) for all large x, even if the term is present.

For each \(d\mid D'\), take lifts of \(g_G\) with component \(1\bmod d\). There are \(\varphi(D)/\varphi(d)\) such lifts. In the removed-prime case **exactly half** have \(\chi(g)=-1\), by freely varying their p-component, so simply count that half. Otherwise count all lifts. Applying (2) to each retained singleton yields
\[
   \#\{q\le x:\ (1)\ \text{holds},\ q\equiv1\bmod d\}
                    \gg_{B,T} \frac{x}{Gd\log x}.                \tag{3}
\]
No unproved zero-free hypothesis enters this step.

## 4. Choose a common exponent

The number of divisors of \(D'\) is at least \(\exp(c_0\log x/\log\log x)\) for some \(c_0>0\), by the prime number theorem and loss of at most one prime. Some interval \([Y,2Y)\) contains \(\gg\tau(D')/\log x\) of them. Count pairs \((q,d)\) for these d by (3) and pigeonhole the at most \(x/Y\) possible integers \((q-1)/d\). One value \(2^{k+j+u}t_B\) with \(t_B\) odd gives
\[
              L_B\gg\frac{\tau(D')}{G(\log x)^2}
                   \ge \exp(c_1\log x/\log\log x)
\]
distinct primes, since q is determined injectively by d once that value is fixed. Do this separately for each base. The same original D is used throughout; the possibly different discarded primes only restrict d.

Let \(\Lambda\) be the odd part of \(\operatorname{lcm}(1,\ldots,2^k)\). Take
\[
                         E=2^k D\Lambda\prod_B t_B .
\]
For every selected prime in the block belonging to B,
\[
              \frac{2^j E}{(q-1)/2^u}=\frac Dd\,\Lambda
                                          \prod_{B'\ne B}t_{B'}
\]
is odd, so (1) implies \(B^E\equiv-1\bmod q\). Further, E is divisible by every integer up to \(2^k\). We have \(D\le E\le x^{O(1)}\): the list is fixed, every \(t_B\le x\), and \(\log\Lambda=O(2^k)\). Hence \(\log\log N=\log E+O_B(1)\asymp\log x\). Taking a subsequence gives strictly increasing E.

## 5. Denominators, nonsquareness and roughness

Fix B, put \(X=B^E\), and form Q from any odd-cardinality subset of its selected primes. Then \(Q>1,\ Q\mid X+1,\ Q\equiv-1\bmod R,\ Q\equiv1\bmod8\). For each W set \(s=W-1\).

* If \(4\mid W\), put \(K_1=(N+s)/4=(W/4)(X+1),\ H_1=K_1/Q,\ t=(Q+1)/s\). Use \((K_1,NH_1t,NH_1tQ)\). The last two reciprocals sum to \(s/(NK_1)\); \(N(Q+1)>sQ\) gives the strict order.
* If \(W\equiv7\bmod8\), put \(f=W(X+1)/Q,\ d_0=(N+f)/(4s)\). Here \(Q(N+f)=(Q+1)N+s\) vanishes modulo \(s/2\) and modulo 8 because \(Q\equiv1\bmod8,\ N\equiv1\bmod8,\ s\equiv6\bmod8\). Since \((Q,4s)=1\), the triple \((sd_0,sQd_0,NQd_0)\) is integral. Its reciprocal identity is precisely the displayed equality; the entries increase since \(N>s\).

Recover Q as the ratio of the largest two or the smallest two, respectively. Unique factorization gives \(2^{L_B-1}\) distinct unordered triples, implying the claimed bound after decreasing c.

In fact **each** selected q proves nonsquareness simultaneously for all the shifts. The Jacobi symbol computation is
\[
          (N/q)=(-s/q)=(h_W/q)=(q/h_W)=(-1/h_W)=-1
\]
by \(q\equiv1\bmod8,\ q\equiv-1\bmod h_W,\ h_W\equiv3\bmod4\).

For primes \(p\le2^k\), either \(p\mid B\) and \(N\equiv1\bmod p\), or \(p-1\mid E\) and \(N\equiv W+1\bmod p\). This proves the exact exceptions to roughness. At every fixed prime power the same limits hold eventually by divisibility of E by the totient or divisibility of \(B^E\) by the prime power. If \(W+1\) is a square with radical dividing B, the limits are unit squares everywhere. The rational-menu obstruction now follows exactly as in **adaptive-shared-rough**, §4: interpolate a successful formula to rational coefficients, divide to reduce to polynomials, then apply the primitive-linear polynomial classification of **pointwise-inert17**, §2, and the Jacobi contradiction at the unit-square limit. This last deduction is independent of the construction.

## 6. Uniformity over a three-generator semigroup

Here is one way a finite list yields **infinitely many bases at the same E**. Take the 56 representatives \(B=2^A3^{B'}5^C\) with \(1\le A\le4,\ 0\le B',C\le3\), not all exponents even (in this display the exponent of 3 is \(B'\)). They are nonsquares, so \(j=0\). Every even nonsquare supported on \(2,3,5\) is a representative times a fourth power of a \(2,3,5\)-smooth integer. The chosen primes avoid 2,3 and 5 if we also include 15 in T, and \(q-1\mid4E\). Therefore all the same sign witnesses continue to work for each such fourth-power multiple. The common lower bound \(2^{L_B-1}\) is uniform over them, i.e. at least \(\exp(\exp(c_2\log E/\log\log E))\). One may replace \(\log E\) by \(\log\log N\) up to constants if the actual base satisfies \(\log(\text{base})\le E^J\) for a fixed J. Without such a bound no such replacement is claimed. The same argument works with any fixed finite set of odd primes in place of 3 and 5.