# Prime version: many fixed-shift splits versus every fixed algebraic menu

16 December 2026. **Unrefereed proof candidate. No priority claim.** This strengthens the moving-input result in **adaptive-algebraic-abundance** to **prime inputs** with a smaller multiplicity exponent. It says nothing about primes of a fixed-base exponential form. None of the fixed-base results depends on this note.

## Statement

Fix **any** positive integer \(s\equiv3\bmod4\) and \(0<\lambda<5/12\). There is an infinite set \(\mathcal P\) of primes, with at least \(x^{7/12}\) members in \((x/2,x]\) for arbitrarily large x, such that:

* Every \(p\in\mathcal P\) is \(1\bmod m\) for **every** integer \(1\le m\le c\log p\), with fixed \(c>0\). In particular these are eventually in the class \(1\bmod840\). The least positive quadratic nonresidue modulo p is between \(c'\log p\) and \(C'\log p\) for positive constants.
* Every such p has at least
\[
        \exp\!\left(\lambda\log 3\,\frac{\log p}{\log\log p}\right)
\]
distinct unordered decompositions of \(4/p\) into three **distinct positive** unit fractions, all with smallest denominator **exactly** \(K=(p+s)/4\).
* Every fixed finite algebraic menu of any degree, even allowing **all** denominators to vary, succeeds for at most finitely many members of \(\mathcal P\). A menu means finitely many nonzero complex polynomials in the input and a denominator, allowing any three positive integer roots of their specializations in any combination.

The constants may depend on s and \(\lambda\). Arbitrary algorithms, divisors from factorizations and unbounded formula lists are not excluded. The theorem produces a sparse set, not all primes. For comparison of scales, see [Elsholtz–Tao, Theorem 1.8](https://arxiv.org/pdf/1107.1010#page=7); the joint menu restriction and fixed smallest denominator are important here.

## 1. An infinite supply of usable scales

We spell out why the exceptional moduli can all be taken larger than a **fixed power** of x on a sequence of scales. Use [Alford, Granville and Pomerance, *There are infinitely many Carmichael numbers*, Theorem 2.1 and its proof, pp. 712–715](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=10), abbreviated AGP.

Choose \(\lambda<\alpha<5/12\), \(A>12/5\) and suitably small positive \(\delta\) with \(\alpha<1/A-\delta\), and their relative error \(\epsilon<1/4\). Their theorem allows these values of A. For large x the proof supplies a set \(\mathcal D(x)\) of at most a constant J exceptional integers. For any reduced class \(a\bmod M\) with \(1<M<x^{1/A-\delta}/2\), if no member of \(\mathcal D(x)\) divides M then
\[
          \#\{p\in(x/2,x]:p\equiv a\bmod M\}
                         \gg x/(\varphi(M)\log x).                \tag{1}
\]
Indeed their two weighted estimates at \(y=x\) and \(y=x/2\) use the **same** exceptional set. Subtraction leaves at least \((1-3\epsilon)x/(2\varphi(M))\) in prime weight; divide by \(\log x\).

On [p. 714, following (2.8)](https://math.dartmouth.edu/~carlp/PDF/paper95.pdf#page=12), each exception is a conductor of a primitive Dirichlet character with a zero satisfying
\[
       \Re z\ge1-\rho/\log x,\qquad |\Im z|\le\nu
\]
for fixed positive \(\rho,\nu\). On p. 715 they use the Landau–Page lemma: for all large T, at most one primitive character of conductor at most T can have a zero with \(\Re z\ge1-c_4/\log T,\ |\Im z|\le T\), with \(c_4>0\) absolute.

Put \(\eta=c_4/(4\rho)>0\). At arbitrarily large x there is **no** primitive character of conductor \(\le x^\eta\) having a zero in the displayed \((\rho,\nu)\)-region. For suppose such a character exists at a large x. Among all such zeros at this x choose one with greatest real part \(1-b\); \(0<b\le\rho/\log x\) by nonvanishing on the 1-line and finiteness in the fixed-height box. Put \(x'=\exp(2\rho/b)\ge x^2\) and \(T=(x')^\eta\). The original character qualifies for Landau–Page at T since \(c_4/\log T=2b\) and \(T>\nu\). Any character qualifying for the displayed region at \(x'\) with conductor at most T would therefore have to be the **same** character. But its zero would have real part at least \(1-b/2\) and height at most \(\nu\), contradicting maximality at x since that character already had conductor \(\le x^\eta\). Thus either x itself or this larger \(x'\) is a usable scale. This proves the assertion without assuming that exceptional zeros never exist.

Consequently along an unbounded sequence all members of \(\mathcal D(x)\) exceed \(x^\eta\). We only work at these scales. Choose a fixed
\[
                0<\gamma<\min(\eta/2,\ \alpha-\lambda)
\]
and put \(T=\lfloor\gamma\log x\rfloor\) from here on. The integer
\(D_T=\operatorname{lcm}(1,\ldots,T)\) satisfies \(\log D_T=(1+o(1))T\) by the prime number theorem. **No exception divides \(D_T\)**.

## 2. Build a reduced class, with redundancy

As in §1 of **adaptive-algebraic-abundance**, enumerate all \(G_j(N,Y)\in\mathbb Z[N,Y]\) of Y-degree at least two irreducible over \(\mathbb Q(N)\). Choose for each a **nonzero** rational \(a_j\) with \(G_j(a_j,Y)\) irreducible of the same degree by [ordinary Hilbert irreducibility](https://davidzywina.github.io/papers/Quantitative-HIT.pdf#page=1). A transitive action on at least two roots has a derangement, since the average fixed-point count is one and the identity fixes all. Thus [ordinary fixed-field Chebotarev](https://arxiv.org/pdf/1803.02823#page=1) gives arbitrarily many primes r in \((T,2T)\), for every sufficiently large T at this fixed j, where \(a_j\) is a unit and \(G_j(a_j,Y)\) has no root modulo r. Omit the finitely many primes of bad reduction. This is the ordinary Frobenius criterion for a linear factor.

At stage i take a usable x so large that, for every \(j\le i\), one can reserve **\(J+1\)** such primes \(r_{j,k}\), all distinct across j and k. Also require \(i\log(2T)\le T/i\), and \(x/2\) larger than all previous stage endpoints. This choice is possible for each i; no field estimates uniform in i are needed.

Take all primes q with
\[
        2T<q\le \left(2+\frac{(\alpha-\gamma)\varphi(8s)}{\gamma}\right)T,
        \qquad q\equiv1\bmod8,\qquad q\equiv-1\bmod s .
\]
This is one fixed reduced class. The prime number theorem in arithmetic progressions gives \((\alpha-\gamma+o(1))\log x/\log\log x\) such primes, with log-product \((\alpha-\gamma+o(1))\log x\).

Form the product of \(D_T\), all the q and all the reserved r. For each exception dividing this product, delete **one** q or r factor dividing that exception. This is possible since the extra primes do not divide \(D_T\), are distinct and have exponent one, and no exception divides \(D_T\). At most J factors are deleted in total, so for each \(j\le i\) at least one r survives. The remaining product M has
\[
        \log M=(\alpha+o(1))\log x;
\]
the reserved primes contribute only \(o(T)\). No exception divides M. Impose simultaneously
\[
           p\equiv1\bmod D_T,\qquad p\equiv-s\bmod q,\qquad
           p\equiv a_j\bmod r_{j,k}
\]
at the retained primes. These conditions give a reduced residue class by CRT since \(q\nmid s\) and each \(a_j\) is a unit at its own r. The size bound for (1) holds by \(\alpha<1/A-\delta\), and (1) gives at least \(x^{1-\alpha+o(1)}\ge x^{7/12}\) primes in this stage, for x sufficiently large. Include **all** of them in \(\mathcal P\).

## 3. The exact splits and the least nonresidue

Each retained q divides \(K=(p+s)/4\). Put each q in U, in V, or in neither, starting with \(U=V=1\). Keep odd support and orient by \(U>V\). Then \(s\mid U+V\) since the two products have opposite support parities, and \(UV\mid K\). Set \(H=K/(UV),\ t=(U+V)/s\). The triple is
\[
                        (K,\ pHVt,\ pHUt).
\]
The last reciprocals add to \(s/(pK)\) and \(p(U+V)>sU\) for large p ensures strict order. The ratio of the largest two recovers the coprime pair U,V, hence the assignment up to the chosen orientation. With L retained primes this gives \((3^L-(-1)^L)/4\) distinct triples. Since \(L=(\alpha-\gamma+o(1))\log p/\log\log p\) and \(\alpha-\gamma>\lambda\), this proves the bound.

For every odd prime \(\ell\le T\) one has \((\ell/p)=(p/\ell)=1\); also \((2/p)=1\). Thus every positive integer up to T is a square modulo p. Each retained q is a nonresidue, because
\[
                   (q/p)=(p/q)=(-s/q)=(q/s)=(-1/s)=-1.
\]
Here the symbol with composite denominator s is the Jacobi symbol. All q are \(O(T)\) and \(T\sim\gamma\log p\), giving both assertions about the least nonresidue.

## 4. Excluding fixed formulas

The proof of §4 of **adaptive-algebraic-abundance** applies verbatim after replacing X by \(p-1\) and W by 1 in that argument. Explicitly, for a nonzero complex menu polynomial, expand its coefficients in a basis for their rational span. At rational pairs every rational component vanishes; choose a nonzero component, clear denominators and factor in \(\mathbb Q(N)[Y]\). Aside from finitely many exceptional specializations, every factor of Y-degree at least two is excluded at every stage after its index by a retained r. Hence any infinitely successful finite menu would give three rational functions of p successful simultaneously infinitely often. Polynomial division shows they are polynomials in \(p-1\), since a proper part tends to zero and fractional parts of the polynomial part have bounded denominator. Write them \(Y_j(t)\), \(t=p-1\). Then \(4/(1+t)=\sum_j1/Y_j(t)\) holds identically. On the nonnegative axis all \(Y_j\) are positive: just above a largest nonnegative zero all are positive and at least \((1+t)/4\), a contradiction by continuity. Since every fixed integer divides \(p-1\) at all sufficiently late stages, integrality at successes makes the three \(Y_j(0)\) positive integers. At 0 this implies \(4\le3\), impossible.

### Independent simpler variant

If only a single prime per stage and a smaller multiplicity exponent are needed, omit the exceptional-scale selection and use [Xylouris, Acta Arith. 150 (2011), Theorem 1.1](https://www.impan.pl/shop/en/publication/transaction/download/product/83078#page=2) on the reduced progression. With \(T\to\infty\), q log-product \((A'+o(1))T\), and one r per index, the least prime in the class satisfies \(D_T<p\ll M^{5.18}\). Thus \(T\le(1+o(1))\log p\) and \(\log p\le(5.18(1+A')+o(1))T\). This proves the prime assertions apart from the population bound for any \(\lambda<1/5.18\), choosing \(A'\) sufficiently large. This variant does not use the AGP exceptional-set analysis.