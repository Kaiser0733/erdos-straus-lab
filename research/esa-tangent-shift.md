# Exploratory ESA note: a shift restriction for high Type I counts

16 December 2026. Separate from the general-count drafts. This is **not** a necessary condition for an individual decomposition. It describes what would be needed to approach a square-root count.

Let \(p\equiv1\bmod4\) be prime. Write a Type I triple (one denominator divisible by \(p\)) as
\[
 (Das,Dbs,pDab),\quad a\le b,\quad
 4Dabs=p(a+b)+s
\]
by the three-gcd normalization, with \(a,b,s\) pairwise coprime. Put \(P=Ds,\ f=4Pa-p,\ g=(a+b)/s\). Then
\[
 fb=pa+s,\quad pg+1=4Dab,\quad fg=4Da^2+1.
\]
Here \(p\nmid Dabs\) from the two unscaled denominators, so \(s\mid a+b\). Conversely these normalized positive data with \(p\nmid Dabs\), pairwise coprimality of \(a,b,s\), and the displayed equation give exactly a Type I triple. We have \(f\le p+2\) because \(s\le a+b\) and \((f-1)b\le(p+1)a\); equality forces \(a=b=1,s=2,4D=p+1\), impossible. By parity and \(f\equiv3\bmod4\), \(f<p\). Fixing any one of \(f,g,P,as\) costs \(p^{o(1)}\) completions: factor \(p+f,\ pg+1,\ p^2+4Ds^2\) (after splitting \(P\)), or \(as\) followed by \(pa+s\), respectively.

**Bound.** For \(0<\delta\le1/6\) the number of triples with
\[
 f\min(D,s)^4\le p^{1-4\delta}
\]
is \(O_\varepsilon(p^{1/2-\delta+\varepsilon})\), summed over all \(D,s\).

Proof. On \(M\le P<2M,\ F\le f<2F\), fix either \(s\) or \(D\). Set \(H=M\sqrt{F/p},\ Q=M/(pF)^{1/4}\). If either is below 1 use the trivial \(M p^{o(1)}\) bound. Otherwise subdivide into blocks of width \(H\). At the left endpoint \(P_0\), Dirichlet approximation gives integers \(1\le q\le Q,\ r\ge0,\ |qp/(4P_0^2)-r|\le2/Q\). Since \(a=(p+f)/(4P)\), expanding \(1/P\) at \(P_0\) shows that \(k=qa+rP\) has
\[
 O(1+QF/M+H/Q+Q pH^2/M^3)
\]
possible integer values in the block.

Each line gives \(p^{o(1)}\) completions. Our construction always has \(q\ge1\); if one also allows \(q=0,r>0\), then \(P\) is fixed, and \(q=r=0\) is not a line. A common factor of \(q,r\) must divide \(k\); one may divide it out but no primitivity is needed below. For \(r=0\) fix \(a\) and use \(fb=pa+s\) or \(fg=4Da^2+1\). For \(r>0\) let \(T(u)=4u(k-qu)-rp\), so \(T(a)=rf\). If \(s\) is fixed, \(f\mid pa+s\), hence \(f\mid p^2T(-s/p)=-4s(pk+qs)-rp^3\ne0\). If \(D\) is fixed, \(f\mid rDfb=(rDp-q)a+k\). With \(c=rDp-q\), either \(c=0\) gives \(f\mid k>0\), or \(f\mid c^2 T(-k/c)=-rp(4Dk^2+c^2)\ne0\). No inverse modulo \(f\) is assumed: substitute \(ca\equiv-k\pmod f\) into \(c^2T(a)\). Likewise substitute \(pa\equiv-s\pmod f\) into \(p^2T(a)\). An identically zero affine polynomial is impossible since \(k>0\). Divisor candidates are only an upper bound; reconstruction must still check integrality, coprimality, order and the original equation.

Summing the blocks gives \(O_\varepsilon(p^\varepsilon(\sqrt{p/F}+(pF)^{1/4}))\) for each fixed \(s\) or \(D\). Discard \(f\le p^{1/3}\) by its one-value bound. Above that cutoff, sum dyadic \(F\) with \(F\le p^{1-4\delta}/s^4\) to get \(O_\varepsilon(p^{1/2-\delta+\varepsilon}/s)\). Sum harmonically over \(s\), then repeat with \(D\) in place of \(s\). This proves the bound.

**Further shape restriction.** Apart from another \(O_\varepsilon(p^{1/2-\delta+\varepsilon})\) triples, one may require
\[
 p^{1/2-3\delta}<a<p^{1/2+\delta},\qquad
 g>p^{1/2-\delta},\qquad s<p^{2/5+14\delta/5}.
\]
Large \(a\) forces \(P<p^{1/2-\delta}\); small \(g\) is immediate. Small \(a\) with \(s\le p^{2\delta}\) gives \(as\le p^{1/2-\delta}\). For the other small \(a\), apply the parallel-line lemma of the anchor-lattice note to the pattern \(A=B=p,C=1\), with its second coordinate \(p g\). In a dyadic box \(a\asymp L,\ s\asymp S\), \(D\ll p/(LS)\); summing \(1+\sqrt{D_{\max}/a}\) over \(a\) gives \(O_\varepsilon(p^\varepsilon(L+\sqrt{p/S}))\), as needed. Finally the first bound and \(g>p^{1/2-\delta}\) give \(p^{3/2-5\delta}<D^4 fg\le5D^5 a^2\). Thus \(s<p/(2Da)\le(5^{1/5}/2)p^{7/10+\delta}a^{-3/5}<p^{2/5+14\delta/5}\).

The unrestricted count is not improved by this argument: in particular, \(f\) comparable to \(p\) with bounded \(s\) can escape the first bound. No lower bound or existence conclusion follows.
