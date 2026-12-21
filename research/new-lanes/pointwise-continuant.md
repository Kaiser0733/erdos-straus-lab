# A short continued-fraction test with a sharp parity filter

**Scope.** These elementary reductions, including the finite search below, are not a proof for all primes. The classical Erdős–Straus problem asks for positive unit fractions; it does not impose distinctness. Compare Andrés Ventas, [arXiv:2605.04551](https://arxiv.org/pdf/2605.04551), §2 for the negative continued-fraction construction (especially the two adjacent 3 mod 4 coefficients). No novelty claim.

Suppose \(n>1\) and \(n\equiv1\pmod8\). Primes are the intended case, but here Jacobi symbols work for composites too. For positive integers \(A,B,C\) with
\[
n=ABC-A-B,\qquad q=AC-1,\qquad q'=BC-1,
\]
we have \(q q'=Cn+1\) and \(n+A=Bq\), so \((q/n)=(q'/n)\) and both symbols are nonzero.

**Exact certificate.** This common Jacobi symbol is negative if and only if at least one of these holds:

1. One of \(A,B,C\) is divisible by 4.
2. \(C\equiv3\bmod4\) and at least one of \(A,B\) is \(3\bmod4\).

All such cases give genuine solutions, directly by multiplication:
- \(C=4m\): use \((mAB,nmA,nmB)\).
- \(B=4m\): use \((mq,nmC,nmCq)\); swap ends for \(4\mid A\).
- \(A\equiv C\equiv3\bmod4\): put \(m=(AC-1)/4\), \(b=BC-1\), and use \((mBb,mB,nmb)\); swap ends if needed.

**Proof of the sign filter.** By reciprocity and \((2/n)=1\), if \(q=2^s u\) with \(u\) odd then \((q/n)=(-A/u)\); the corresponding identity holds at the other end. If \(q\equiv3\bmod4\) and \(A\) is odd then \((-A/q)=-1\), by \(q\equiv-1\bmod A\) and reciprocity. This handles \(4\mid C\), since then one end is odd. For \(4\mid A\), write \(A=2^j v\), \(v\) odd. Then \(q\equiv3\bmod4\) and the same calculation gives \((-A/q)=-(2/q)^j=-1\), since odd \(j\ge3\) forces \(q\equiv7\bmod8\). For \(A,C\equiv3\bmod4\), \(s\ge2\), and
\[
(-A/u)=(u/A)=-(2/A)^s=-1.
\]
Indeed if \(A\equiv3\bmod8\), \(n+A=Bq\equiv4\bmod8\) forces \(s=2\); otherwise \(A\equiv7\bmod8\).

If neither condition holds, reducing the equation modulo 4 leaves precisely these possibilities, up to exchanging the ends.
- \(C\equiv1,\ A\equiv3,\ B\equiv2\). Write \(B=2v\) with \(v\) odd; \(q'\equiv2v-1\bmod8\) so \((-B/q')=(2/q')(-1/v)=+1\).
- \(C\equiv2,\ A\equiv1,\ B\equiv2\). Then \(q\equiv1\bmod4\) and \((-A/q)=(-1/A)=+1\).
- \(C\equiv3,\ A\equiv B\equiv1\). Now \(n\equiv1\bmod8\) forces \(C\equiv3\bmod8\); \(q=2u\) with \(u\) odd, and \((-A/u)=(-1/u)(2/A)=+1\) by \(A\equiv1\) or \(5\bmod8\). This proves the filter.

**A single sufficient question.** For prime \(p\equiv1\bmod8\), is some \(1<q<p\) a quadratic nonresidue such that \(p/q\) has a negative continued fraction of length at most three (counting all coefficients)? This says exactly that the displayed certificate exists. Indeed \(p/q=[B,C,A]^-\) if the three coefficients are at least two; here \([B,C,A]^-=B-1/(C-1/A)\). If \(A=1\), then \(p+1=B(C-1)\) and \(q=C-1\), so a negative sign supplies a nonresidue divisor of \(p+1\). Similarly for \(B=1\) or \(C=1\), since then \(p+1=(A-1)(B-1)\) in the latter case. Such a divisor \(q\) has \(1<q<p\) and gives length two. Conversely for length two write \(p=Bq-1\) and take \(A=1,C=q+1\); length one is impossible for a nonresidue denominator.

The certificate is equivalently an integer \(q>0\) and a divisor \(A\mid q+1\) with \(p\equiv-A\bmod q\) and \((q/p)=-1\): take \(C=(q+1)/A,\ B=(p+A)/q\). It can be checked by factoring just \(n+x\) and \(nx+1\) for \(x\) up to the smallest positive \(L\) with \(L^3-2L\ge n\). In fact \(\min(A,B,C)\le L\) by monotonicity, and for \(A=x\) or \(C=x\) respectively one tests divisors \(q\equiv-1\bmod x\) of those two numbers. For the second test the complementary divisor is automatically \(-1\bmod x\), so \(A=(q+1)/x,\ B=((nx+1)/q+1)/x\). This is a bound on the count of inputs, not the cost of factoring. Cases \(C=4m\) and \(A\equiv C\equiv3\bmod4\) are the ordinary and mixed normalized level-one paths, respectively; \(B=4m\) adds all ordinary levels with one endpoint equal to 1.

**Two warnings.**
- The first \(x\) where one of \(p+x,px+1\) has an inert prime factor need not work, even at primes. At \(p=159721\), prime by trial division through 399, the first such \(x\) is 6, with \(p+6=211\cdot757\), \(6p+1=958327\); no inert divisor is \(-1\bmod6\). At \(x=8\) one gets \((A,B,C)=(8,1439,14)\) and \(q=111\). Thus the extremal inert-factor argument alone is insufficient.
- The natural extension to ALL odd nonsquares \(n\equiv1\bmod8\) is false. At \(n=105\) the only positive triples up to interchanging ends are \((1,1,107),(1,2,54),(1,53,3),(1,106,2),(2,107,1),(3,54,1)\). All have positive Jacobi sign. This is a failure of the short certificate only, not of Egyptian splitting.

As a finite check I obtained no further misses among nonsquares \(n\equiv1\bmod8\) below \(10^8\). To reproduce: index \(n=8j+1\) and delete squares. For \(2\le q\le4000\), let \(o\) be its odd part; for each \(x\mid q+1\) with \((-x/o)=-1\) delete the single progression \(8j+1\equiv-x\bmod q\) if compatible. The survivors are
~~~
105, 702585, 6390945, 16839825, 17445345, 28051401, 29692545, 51440145,
52380825, 58216041, 62016465, 64612185, 71308545, 84168945, 89530945.
~~~
Apply the two factorization tests to these, using \(L=\lfloor n^{1/3}\rfloor+2\). Only 105 misses. The sieve relies on \((q/n)=(-x/o)\) in the indicated progression, since \(o\mid q\) and \(n\equiv1\bmod8\). These finite checks have no extrapolation to a general theorem.
