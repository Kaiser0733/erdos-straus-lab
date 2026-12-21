# Quadratic-character filter for the full continued-fraction criterion

**16 December 2026. Known quadratic reciprocity restrictions in the project parameterization.** The underlying prime ratio sign is [Bright–Loughran, Corollary 1.3 and Appendix A, arXiv:1908.02526](https://arxiv.org/pdf/1908.02526), unifying conditions of Yamamoto. See also [Borowiecki, arXiv:2611.08717, Theorem 2.4, Corollary A.4 and Lemma A.5](https://arxiv.org/pdf/2611.08717) for the same full-Type signs in equivalent variables and Theorem 9.7(a) for an existing Linnik logarithmic witness-depth lower bound. This note records a short elementary proof for the exact Type I and II parameters used in `esa-exact-cf.md`, plus a quantitative consequence of the Linnik progression in `short-hj-linnik-depth.md`. Not a proof of the conjecture or a priority claim.

Write \(\chi_n(t)=(t/n)\) for the Jacobi symbol, with \(n>1\) odd. The two statements also work for composite \(n\) with the explicit coprimality hypotheses shown. All parameters below are positive.

* **Type I.** A solution with \((X,Y,Z)=(Dac,Dbc,nDab)\), \(\gcd(Dabc,n)=1\), satisfies \(4Dabc=n(a+b)+c\). Then
  \[
   \chi_n(D)=\chi_n(ab)=-\chi_n(-1).
  \]
* **Type II.** A solution with \((X,Y,Z)=(Dab,nDac,nDbc)\), \(\gcd(Dab,n)=1\), satisfies \(4Dabc=n c+a+b\). Then
  \[
   \chi_n(ab)=\chi_n(4Dac-1)=\chi_n(4Dbc-1)=-\chi_n(-1).
  \]
  With \(e=4Dab-n\), also \(\chi_n(De)=-\chi_n(-1)\).

The same letter \(D\) is the common factor of the three denominators *after* dividing the \(n\)-divisible denominators by \(n\) and taking the primitive pairwise factorization. It is not the determinant called \(D\) in the Farey witness rows.

## Exact reciprocity step

In Type I put \(e=(4Dab-1)/n=(a+b)/c\), integral because \(\gcd(c,n)=1\). In Type II put \(e=4Dab-n=(a+b)/c\). In either type \(e\equiv-n\bmod4\), and \(e\) is coprime to \(Dab\); it is additionally coprime to \(n\) in Type II. Type I does not need this latter coprimality. The common identity is

    (D/e) = (D/n).

To see this, for each odd prime \(\ell\mid D\), we have \(e\equiv-n^{-1}\bmod\ell\) in Type I and \(e\equiv-n\bmod\ell\) in Type II. In either case \((e/\ell)=(-1/\ell)(n/\ell)\). Because \((e-1)/2\) and \((n-1)/2\) have opposite parity, quadratic reciprocity converts \((\ell/e)\) to \((\ell/n)\). If \(2\mid D\), then \(e\equiv-n\bmod8\), so \((2/e)=(2/n)\). Multiply with multiplicities. This works also at \(e=1\), with the convention that its symbol is 1.

For **Type I**, \(b\equiv-a\bmod e\), \(4Dab\equiv1\bmod e\), and \(\gcd(2a,e)=1\). Consequently \(-D\equiv(2a)^{-2}\bmod e\), so \((D/e)=(-1/e)=-\chi_n(-1)\). Modulo \(n\), \(4Dab\equiv1\) gives \(\chi_n(ab)=\chi_n(D)\).

For **Type II**, \(b\equiv-a\bmod e\), and \(n\equiv4Dab\bmod e\). Reciprocity gives \((e/n)=(n/e)\) since \(e,n\) are coprime and one is \(1\bmod4\). Thus
\[
 \chi_n(e)=(D/e)(ab/e)=\chi_n(D)(-1/e).
\]
But \(e\equiv4Dab\bmod n\) also gives \(\chi_n(e)=\chi_n(D)\chi_n(ab)\). Cancel \(\chi_n(D)\). Finally \((4Dac-1)b=n c+a\) and \((4Dbc-1)a=n c+b\), so both ordinary moduli are units and their characters equal \(\chi_n(ab)\).

## Why this applies to all prime solutions

For a positive solution at an odd prime \(p\), at least one denominator is divisible by \(p\) by clearing denominators, and not all three are (scaling would give 4 as a sum of three unit fractions). Divide the divisible denominators by \(p\). In the one-divisible case, the exact equation shows each of the three resulting integers divides the product of the other two: for example \(4XY(Z/p)=p(Z/p)(X+Y)+XY\), and \(X,Y\) are coprime to \(p\). Here \(Z/p\) is a unit as well because the same equation yields \(4(Z/p)\equiv1\bmod p\). In the two-divisible case use \(4X(Y/p)(Z/p)=p(Y/p)(Z/p)+X(Y/p)+X(Z/p)\), and \(\gcd(X,p)=1\), to get the divisibilities. After dividing out the common gcd \(D\), each prime divides precisely two entries to equal exponents, so the primitive parts are pairwise products of pairwise coprime \(a,b,c\), in the orientations above. In Type II the sign also forces \(p\nmid c\): otherwise \(4Dac-1\equiv-1\bmod p\) would have the opposite sign. Thus the two original \(p\)-divisible entries have valuation exactly one.

## Consequences and remaining gap

1. At primes \(p\equiv1\bmod4\), the exact Type II continued-fraction search may skip every \(q=4Dac-1\) with \(\chi_p(q)\ne-1\). For a true solution with \(a\le b\), \(q<p\) follows from \(Dac\le(p+3)/6\) in the exact CF note. A negative \(q\) is only a filter: the strict upper convergent \(b/c>p/q\), \(a=qb-pc\le b\), and \(ac\mid(q+1)/4\) still have to exist. A general proof of that last conditional incidence is missing.
2. In the infinitely many primes with explicit splits of both types in the Linnik note, all primes \(\le H\) are residues, where \(H\gg\log p\). Hence **every** Type I representation, not just the displayed one, has \(D>H\) and \(\max(a,b)>H\); every Type II has \(\max(a,b)>H\) and both \(4Dac-1,4Dbc-1>H\). More precisely each negative parameter or product must have an inert prime factor \(>H\). A Type II with square \(D\) necessarily has \(e>H\) too.
3. For an odd square \(n\), the Jacobi sign \(-\chi_n(-1)=-1\) is impossible under the stated coprimality hypotheses. This recovers the square Type I/II obstruction, not a counterexample to general integer Erdős–Straus. General square inputs can have inherited solutions not of these two coprime types.
