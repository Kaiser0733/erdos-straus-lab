# How far must an adaptive root go? A sharp result in two restricted templates

16 December 2026. **Analytic proof candidate**, using the classifications and uniform division argument of **template-rigidity.md**. No novelty claim. The obstruction applies only to the specified menus, not to arbitrary Egyptian-fraction algorithms.

## 1. A single working formula

Fix any even positive base \(B\not\equiv0,\pm1\bmod7\), for example **2 or 30**. Let \(j\ge5\), and write
\[
     R=j!,\qquad \rho=3^{v_3(R)},\qquad n=1+15 B^R,
                \qquad Z\equiv B^{R/\rho}\pmod7.
\]
Here \(v_3(R)\) is the exponent of 3 in \(R\). Since \(R/\rho\) is even and prime to 3, \(Z\) is 2 or 4. Choose the root index
\[
 d_*=\begin{cases}
       \rho,&Z=4,\\
       5\rho,&Z=2.
      \end{cases}
 \qquad Y=B^{R/d_*}.
\]
Then \(Y\equiv4\bmod7\). In the second case \(Y^5\equiv2\bmod7\), and 4 is the unique fifth root of 2 modulo 7. In both cases \(Y\equiv0\bmod8\) since \(8\mid R/d_*\), and \(d_*\) is odd and greater than 1.

The single formula
\[
      F=15(Y+1),\qquad b=\frac{n+14}{F},\qquad m=\frac{n+F}{56}
\]
therefore gives positive integers. Indeed \(Y+1\mid Y^{d_*}+1\), and \((n,F)\) is \((1,7)\bmod8\) and \((2,5)\bmod7\). Here \(n\equiv2\bmod7\) follows from \(6\mid R\). The distinct triple
\[
                              (nbm,\ 14m,\ 14bm)
\]
has reciprocal sum \(4/n\) by \(n+14=bF,\ n+F=56m\), and \(14m<14bm<nbm\) since \(b>1,\ n>14\).

## 2. The lower bound, with all quantifiers

Allow **one** input root \(Y=B^{R/d}\) at a time, where \(d\) is **any positive divisor of \(R\)**, chosen adaptively. For \(B=2\) or \(30\), these are all exact positive integer roots of \(B^R\), including the first power, by prime valuations. No such exhaustiveness is assumed if \(B\) is itself a perfect power.

A menu is any finite list of triples of fixed rational functions over \(\mathbb Q\) of \(Y\) alone. Each entry fills either of the following sets of slots:

- **T:** positive integers \(A,C,F\) with \(F\mid Cn+A,\ 4AC\mid n+F\).
- **O:** positive integers \(A,D,C\) with \(C\mid A+D,\ 4AD\mid n+(A+D)/C\).

The other parameters may use the whole \(n\) as in Section 2 of **template-rigidity.md**. The chosen slots do not also take \(j,d,n\) or a second root as arguments.

**Claim.** For every fixed base as above and every such menu there exist constants \(J,D_0\) such that for all \(j\ge J\), **no**
\[
                     d\mid R,\qquad D_0\le d<d_*
\]
can succeed. Equivalently, every successful choice of indices tending to infinity must eventually be at least \(d_*\). The single formula in Section 1 shows that this lower bound is attained.

**What this leaves open:** the claim does **not** exclude fixed bounded indices in these wider T/O roles, nor different parameterizations, rational functions of several roots at once, or unrestricted adaptive methods. The smaller the index, the larger the integer \(Y\); the claim concerns the index, not running time.

## 3. Proof

Suppose otherwise. Along a subsequence take \(j\to\infty\) and successful \(d\to\infty\) with \(d<d_*\), using a single fixed menu entry by the pigeonhole principle. Since
\[
             v_3(j!)=\sum_{k\ge1}\lfloor j/3^k\rfloor<j/2,
             \qquad d^2\le25\cdot3^j=o(j!),
\]
we have \(\log Y/d=(R/d^2)\log B\to\infty\). We can pass further to distinct \(d\)'s. Thus the integral-value and uniform-division arguments in Section 6a of **template-rigidity.md** apply verbatim with exponent \(d\) in place of \(j\): \(Y\) dominates every fixed exponential in \(d\). They turn the successful choices into fixed polynomials with the required divisibilities over \(\mathbb Q[T]\) for infinitely many \(d\).

For any fixed modulus, \(n\) is eventually a unit square modulo it: at prime powers dividing a power of \(B\) it is eventually 1, and at every fixed prime power coprime to \(B\) it is eventually 16 by Euler's theorem, those primes being odd. The constant-template exclusion of Section 6b therefore applies. The classifications at \(L=15\), and parity of \(n\), leave \(A=14C\) with \(A,C\) constants, after exchanging \(A,D\) in O if necessary.

We record explicitly what this forces. For every fixed prime \(q\), \(q\nmid B^R+1\) eventually: the residue is 1 if \(q\mid B\), and otherwise is 2 with \(q\) odd. If \(H\) is a monic rational polynomial dividing \(T^d+1\) then \(H\) is integral, \(H(0)=1\), and \(H(Y)\mid B^R+1\). Therefore, if \(cH(Y)\) is an integer dividing \(15(B^R+1)\) along this subsequence for a fixed positive rational \(c\), then \(c\) is an integer divisor of 15. A reduced denominator would require a fixed prime of \(B^R+1\), and the same fixed-prime exclusion bounds the numerator by divisibility into 15.

- In T, \(F=cH\) by the classification. Eventually \(C\) is coprime to \(n\), hence to \(F(Y)\) by \(4AC\mid n+F(Y)\). Thus \(F(Y)\mid n+14\). Modulo 8, \(F(Y)\equiv7\) and \(H(Y)\equiv1\), so \(c=15\). Modulo 7, \(F(Y)\equiv-n\equiv5\), so \(H(Y)\equiv5\).
- In O, \(b=D(Y)/C=(A+D(Y))/C-14\) is integral and \(56C^2b\mid n+14+b\), so \(b\mid n+14\). Here \(D/C=cH\) by the classification. Modulo 8, \(b\equiv1\) and \(H(Y)\equiv1\), hence \(c=1\). Again \(H(Y)\equiv5\bmod7\).

We have thus forced a monic factor \(H\mid T^d+1\) with
\[
                                H(Y)\equiv5\bmod7. \tag{*}
\]

If \(3\mid R/d\), then \(Y\equiv\pm1\bmod7\). In the positive case \(H(1)=1\) or 2, since it and its complementary monic factor are positive at 1 and their product is 2. In the negative case \(d\) must be even, as \(6\mid R\) and \(Y^d\equiv1\bmod7\). Then \(T^d+1\) has no real root at all, so the same argument gives \(H(-1)=1\) or 2. Both cases contradict (*).

We must therefore have \(\rho\mid d\). Since \(d<d_*\), the only remaining possibility is \(Z=2\) and \(d=2^a\rho\) with \(a=0,1,2\): the multiplier is less than 5 and cannot be 3. Write \(\rho=3^k\). Over \(\mathbb Q\) the monic irreducible factors of \(T^d+1\) are
\[
  T^{2^a}+1,\qquad
  T^{2\cdot2^a3^i}-T^{2^a3^i}+1\quad(0\le i<k).
\]
Indeed they telescope by the sum-of-cubes identity and are the distinct cyclotomic polynomials with indices \(2^{a+1}\) and \(2^{a+1}3^{i+1}\), respectively, irreducible over \(\mathbb Q\) by the cyclotomic irreducibility theorem. At \(Y\), \(Y^{2^a}\equiv Z\equiv2\bmod7\). The displayed factors have residues \(3,3,1,1,\ldots\), since \(2^3\equiv1\bmod7\). Thus every monic factor has residue \(1,3\) or \(3^2\equiv2\bmod7\), never 5. This is the last contradiction.

## 4. A useful open direction

For even bases \(B\equiv\pm1\bmod7\), exactly the same proof through (*) excludes **every** successful sequence in these templates with \(d\to\infty\) and \(d=o(\sqrt{j!})\): no root has residue other than \(\pm1\). This includes \(B=120\), a natural hard direction \(n=1+15\cdot120^{j!}\). The proof gives no counterexample and no unrestricted nonexistence statement.

An optional exact arithmetic sample checker is supplied as **verify_root_index.py**. The proof above, not testing up to a bound, establishes the two unbounded claims.
