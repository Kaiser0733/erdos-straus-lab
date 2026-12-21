# Average first-digit obstruction via cubic and quintic roots

16 Dec 2026. Addendum to **pointwise-profinite-powers**. **Proof candidate, no novelty claim.** This bounds the number of residue classes that could have a finite algebraic menu; it is **not** a bound on which numbers have Egyptian splits.

## Statement

For each odd prime q let \(H(q)\) count the nonsquare first digits \(a\bmod q\) for which **every** lift in the companion's profinite test is a polynomial hit. Let \(H_1(q)\) count those arising from row I or II with \(e=1\). Then
\[
\boxed{\begin{aligned}
  \sum_{q\le X} H(q)&\ll X(\log X)^2\log\log X,\\
  \sum_{q\le X} (H(q)-H_1(q))&\ll_\epsilon X(\log X)^{3/2+\epsilon}.
\end{aligned}}
\]
Here and below sums over q run over odd primes; \(\epsilon>0\). In particular, for all but a relative density zero set of primes q, at most \(O_\epsilon((\log q)^{3+\epsilon})\) of their \((q-1)/2\) nonsquare first digits can possibly have a finite menu of algebraic formulas working for every sufficiently large prime in the class. One can additionally require q to be the least quadratic nonresidue and impose \(p\equiv1\bmod L\) for any prescribed L coprime to q, as in the companion and **pointwise-algebraic-menus**. The gap count \(H-H_1\) is nonnegative because each \(e=1\) hit covers the entire first-digit cylinder. We do **not** assert it is always zero or that a hit on this profinite slice suffices for a menu.

The new counting step here is the following elementary estimate for \(r=3,5\), writing \(m=(r-1)/2\):
\[
    \sum_{X<q\le 2X} R(q^r)\ll_\epsilon X^{m+1}(\log X)^{3/2+\epsilon},        \tag{1}
\]
where \(R(Q)\) counts positive integer tuples
\[
                  4ABCD=QA+B+C,\qquad B\le C .
\]
There is no need to impose coprimalities in (1). This estimate applies to both odd prime powers that gave the largest tails in the companion.

## 1. Reducing the counts to two mean values

Fix \(Q=q^r\). Write \(T=ABD,\ M=4T-1\). Put \(E=(B+C)/A=4BCD-Q\), a positive integer, and note
\[
             EM=Q+4B^2D,\quad 4B^2D\le Q+E,\quad ET\le Q.
\]
For the last inequality, \(E(4T-2)\le2Q\) and \(2T-1\ge T\). Set \(L_X=\log X\).

* When \(E\le X^m\sqrt{L_X}\), fix q. For each E the relation \(4BCD=Q+E\) gives at most \(d_3(Q+E)\) choices since \(A=(B+C)/E\), where \(d_3(n)\) is the number of ordered triples of positive factors with product n. The interval bound below sums these over E to \(O_\epsilon(X^m L_X^{5/2+\epsilon})\). The prime count \(O(X/\log X)\) gives (1) for this part.
* Otherwise \(T\le 32 X^{m+1}/\sqrt{L_X}\). Fix \(A,B,D\). We must have \(q^r\equiv-4B^2D\equiv-B/A\bmod M\); all of \(A,B,D\) are units modulo M. Write \(\rho(A,B,D)\) for the number of r-th roots of this unit modulo M. Then there are at most \((1+X/M)\rho(A,B,D)\) choices of q, and \(C=(QA+B)/M\) is determined. The root estimate below, summed dyadically, gives
\[
   \ll_\epsilon \big(X^{m+1}/\sqrt{L_X}+X\log X\big)L_X^{2+\epsilon}.
\]
This proves (1) given the following estimates for large Y and H:
\[
\begin{aligned}
 &\sum_{1\le v\le Y} d_3(n_0+v)
       \ll_\epsilon Y(\log Y)^{2+\epsilon}
       &&(1\le n_0+v\le Y^5),\\
 &\sum_{H\le ABD<2H}\rho(A,B,D)
       \ll_\epsilon H(\log H)^{2+\epsilon}.
\end{aligned}                                                     \tag{2}
\]
The first condition holds with \(n_0=q^r,\ Y=\lfloor X^m\sqrt{L_X}\rfloor\) for X large.

## 2. Elementary mean-value tools

For an integral affine function n of an integer x ranging over Y consecutive integers, assume its coefficients are coprime and \(1\le n\le Y^5\). Write \(\mathbb E\) for uniform averaging in x. For any positive integer d the number of x with \(d\mid n\) is at most \(Y/d+1\), and is zero unless the linear coefficient is coprime to d. We use the standard Mertens bound \(\sum_{p\le y}1/p=\log\log y+O(1)\) and \(\sum_{p\le y}(\log p)/p=O(\log y)\) over primes. All constants below are absolute or depend only on the displayed fixed exponents. They may be very large.

For every fixed positive integer j we have
\[
           \mathbb E d_3(n)^j\ll_j (\log Y)^{3^{10j}}.                 \tag{3}
\]
Strip off the at most five prime factors larger than Y, with multiplicity. Group the remaining prime factors consecutively, starting a new block only when multiplying the current block by the next prime would exceed Y. Every adjacent pair of blocks has product \(>Y\), so there are at most ten blocks. By submultiplicativity,
\[
 d_3(n)^j \le 3^{5j}\sum_{d\mid n,\ d\le Y} d_3(d)^{10j}.
\]
This uses the block with largest \(d_3\) (or \(d=1\) if none). Averaging the sum costs at most \(2\sum_{d\le Y}d_3(d)^{10j}/d\). Its Euler product is bounded as in (3): the first-order term at p is \(3^{10j}/p\) and all further terms sum to \(O_j(p^{-2})\), since \(d_3(p^r)=\binom{r+2}2\).

Let \(K=\lceil10^{64}\log\log Y\rceil,\ U=Y^{1/(8K)}\), throughout taking Y sufficiently large. Separate n into its parts \(n_{\rm s}\) on primes \(\le U\), \(n_{\rm r}\) on primes \(>U\). Write \(\omega,\Omega\) for prime-factor counts without and with multiplicity. We can discard either event
\[
                  n_{\rm s}>Y^{1/8}\qquad\text{or}\qquad\omega(n)>K    \tag{4}
\]
at a negligible cost even when weighted by \(d_3(n)^2\) times the rough majorant below. Indeed in the first case n has a divisor \(d\in(Y^{1/8},Y^{1/4}]\) supported on primes \(\le U\), by multiplying these primes until reaching the interval. With \(\sigma=1/\log U\), its probability is bounded by
\[
    2e^{-K}\prod_{p\le U}(1-p^{-1+\sigma})^{-1}\ll e^{-K}\log U .
\]
The product estimate follows because \(p^\sigma-1\ll \sigma\log p\) in this range and \(\sigma\to0\). In the second case use \(2^{\omega(n)}\le d_3(n)\) and (3) to bound the probability by \(O(2^{-K}(\log Y)^{3^{10}})\).

For the rough part,
\[
 d_3(n_{\rm r})\le 5^{\Omega(n_{\rm r})}\le 5^{40}\mathcal R(n),
 \qquad
 \mathcal R(n)=\sum_{\substack{d\mid n,\ d\le Y^{1/8}\\p\mid d\Rightarrow p>U}}
                      5^{40\Omega(d)} .
\]
The product of the smallest \(\lfloor\Omega(n_{\rm r})/40\rfloor\) rough prime factors (with multiplicity) is at most \(n_{\rm r}^{1/40}\le Y^{1/8}\), proving this bound. For any fixed \(b>1\),
\[
     \sum_{\substack{d\le Y\\p\mid d\Rightarrow p>U}}\frac{b^{\Omega(d)}}d
                    \ll_b K^{O_b(1)}.                                \tag{5}
\]
This follows by the Euler product on \(U<p\le Y\) and \(\log Y/\log U=8K\), with \(U>2b\). Also \(\mathbb E\mathcal R(n)^2\ll K^{O(1)}\) by expanding two sums, using the divisibility probability \(\le 2/[d_1,d_2]\) for their least common multiple, at most \(Y^{1/4}\), then (5). For example the number of pairs with lcm d is at most \(4^{\Omega(d)}\), and their weights are \(\le5^{80\Omega(d)}\). Hölder with exponents \(4,2,4\) on \(d_3(n)^2,\mathcal R(n),1_{\text{event}}\) and (3) at \(j=8\) shows that either event (4) costs \(o(1)\) for this weighted average; \(10^{64}\) more than suffices.

For the interval bound in (2), on \(n_{\rm s}\le Y^{1/8}\) expand
\[
 d_3(n_{\rm s})=\sum_{a\mid n_{\rm s}} d_2(a).
\]
The rough majorant multiplied by this sum is averaged termwise: the coprime product ad is at most \(Y^{1/4}\). Thus the average is at most a constant times \(\sum_{a\le Y}d_2(a)/a\ll(\log Y)^2\) times the rough factor (5), while (4) takes care of the discarded case. Since any fixed power of K is \(O_\epsilon((\log Y)^\epsilon)\), this proves the first estimate of (2).

## 3. Two-variable cancellation for both root counts

Partition A,B,D into dyadic intervals with endpoints \(Y\ge Z\ge W\), respectively in order of size, permuting which variable is in each. That is, one of the variables x runs over integers \([Y,2Y)\), another y over \([Z,2Z)\) and the third z over \([W,2W)\). Work uniformly at fixed z. Take \(n=M=4xyz-1\); as a function of x it satisfies §2 when Y is large. Set \(V=Z^{1/(8K)}\).

At a prime \(p\ne r\) dividing M, the number \(r_p\) of r-th roots of \(-B/A\bmod p\) is 0, 1 or r, and the same holds with the same count at every positive power of that prime by simple-root lifting. The r-primary factor costs at most r since the unit group modulo an odd prime power is cyclic. Even M never occurs. Thus by CRT
\[
 \rho(A,B,D)\le 5\cdot 5^{40}\mathcal R(M)
   \prod_{\substack{p\le V\\p\ne r}}(1+\delta_p)
   \prod_{\substack{V<p\le U\\p\equiv1\bmod r}}(1+(r-1)\,1_{p\mid M}),
 \qquad
 \delta_p=
 \begin{cases}r_p-1 &p\mid M,\\0& p\nmid M.\end{cases}
\]
The crucial cancellation is that at \(p\le V,\ p\ne r,\ p\nmid 2z\), after solving \(4xyz\equiv1\bmod p\) for x, \(r_p-1\) has **mean zero** over unit y modulo p. Indeed \(-B/A\) then has the form \(c y^i\) with \(i\in\{\pm1,\pm2\}\) and c a unit, for any permutation of A,B,D. When \(r\nmid p-1\) every unit has one r-th root. Otherwise taking r-th powers has index r, and \(y^i\) samples the r cosets equally since \((i,r)=1\).

Expand the two products, indexing squarefree divisors l from the first and k from the second, omitting terms with \(\omega(l)+\omega(k)>K\). The error vanishes except at \(\omega(M)>K\), and its absolute value before multiplying by the rough factor is bounded by \(5^{\omega(M)}\le d_3(M)^2\) by summing absolute values. Hence the error in the average is \(o(1)\) by §2, even though this is a signed expansion. In the remaining terms \(l\le Z^{1/8}\), \(k\le Y^{1/8}\), and the rough divisor \(d\le Y^{1/8}\). These three are pairwise coprime. Put \(g=kd\), and denote the weight by \(w_g=(r-1)^{\omega(k)}5^{40\Omega(d)}\); k,d are determined by g and the cutoffs. For \(l=1\) a direct divisibility bound gives an average at most
\[
       2\sum_g w_g/g
       \ll K^{O(1)}\prod_{\substack{V<p\le U\\p\equiv1\bmod r}}(1+(r-1)/p)
       \ll K^{O(1)}
            \left(\frac{\log(2Y)}{\log(2Z)}\right)^2.                 \tag{6}
\]
This holds also for \(V<2\), using \(\log(2U)/\log(2V)\le \log(2Y)/\log(2Z)\). For r=3 the second inequality in (6) follows from the unrestricted prime reciprocal bound. For r=5 use
\[
         \sum_{\substack{V<p\le U\\ p\equiv1\bmod5}}\frac1p
         \le \tfrac12\log\!\left(\frac{\log(2U)}{\log(2V)}\right)+O(1).
\]
Indeed \(1_{p\equiv1\bmod5}\le(1+\chi(p))/2\) for \(\chi(p)=(p/5)\), and \(\sum_{p\le w}\chi(p)/p=O(1)\). For clarity, \(L(1,\chi)\) is finite and positive by grouping \(1/(5j+1)-1/(5j+2)-1/(5j+3)+1/(5j+4)>0\), and \(L(s,\chi)\to L(1,\chi)\) as \(s\downarrow1\) by summation by parts. Its logarithmic Euler product at \(s=1+1/\log w\) therefore bounds \(\sum_p\chi(p)/p^s\). The contribution from \(p>w\) is \(O(1)\) by partial summation using \(\pi(t)\ll t/\log t\); replacing \(p^{-s}\) by \(p^{-1}\) up to w costs \(O(\sum_{p\le w}(\log p)/(p\log w))=O(1)\).

One also has
\[
                       \sum_g w_g d_2(g)/g\ll K^{O(1)}(\log Y)^4,    \tag{7}
\]
by (5), \(d_2(k)=2^{\omega(k)}\), the same prime reciprocal estimate doubled, and \(d_2(d)\le2^{\Omega(d)}\).

For \(l>1\) the term without the weight is
\[
          1_{g\mid M}\prod_{p\mid l}\delta_p .
\]
Only \((2z,lg)=1\) matters. For y a unit modulo lg the congruence \(lg\mid M\) fixes one x class modulo lg, with product of the local differences equal to some \(\psi_l(y)\) on it. For every y unit modulo l define \(\psi_l(y)\) using x fixed modulo l only, independently of g. Set \(\psi_l(y)=0\) for y nonunit modulo l. This function is l-periodic, bounded by \(4^{\omega(l)}\), and has sum zero over a period by the cancellation just proved and CRT. Averaging in x gives
\[
 \frac{1_{(y,g)=1}\psi_l(y)}{lg}+O(4^{\omega(l)}/Y).
\]
Averaging the first term in y costs at most \(d_2(g)4^{\omega(l)}/(gZ)\) in absolute value: expand \(1_{(y,g)=1}\) over divisors of g by Möbius inversion, then use the zero period sum on multiples of each divisor, which is coprime to l. Since \(\sum_{l\le Z^{1/8}}4^{\omega(l)}\le Z^{3/8}\), all \(l>1\) errors together are
\[
      \ll K^{O(1)}(\log Y)^4
        \left( Z^{-5/8}+\frac{Z^{3/8}Y^{1/4}}{Y}\right)=o(1).
\]
Here we used (7), \(g\le Y^{1/4}\), and the fact that \(l>1\) occurs only when \(Z\ge2^{8K}\); if not, this sum is empty. Thus (6), up to an absolute constant, gives the required average bound in the box.

For \(H\le ABD<2H\), write \(Z=2^j,\ W=2^i\); then \(0\le i\le j\ll\log H\) and for each pair there are \(O(1)\) possible dyadic Y with \(YZW\asymp H\). The boxes may be enlarged to their full size by nonnegativity. Summing (6) now costs
\[
       \ll H(\log H)^2(\log\log H)^{O(1)}
                     \sum_{0\le j\ll\log H}\frac{j+1}{(j+1)^2}.
\]
This proves the remaining estimate of (2), and therefore (1).

## 4. Applying the counts

Use the marked-cylinder argument of **pointwise-profinite-powers**, §4. Row II at \(e=r\) contributes at most \(2R(q^r)/q^{(r-1)/2}\) to the number of first digits that did not already have an \(e=1\) hit. The factor 2 allows the exchange of B and C. By (1) the sum of these contributions on \(X<q\le2X\) for \(r=3,5\) is \(O_\epsilon(X(\log X)^{3/2+\epsilon})\).

The remaining tail at each q is \(O(q^{-1/10})\): by [Elsholtz–Tao, Proposition 1.7](https://arxiv.org/pdf/1107.1010), use the pointwise exponent \(3/5+1/100\) starting at \(e=3\) for I, and \(2/5+1/100\) starting at \(e=7\) for II. The cylinder factors are \(q^{1-e}\) and \(q^{(1-e)/2}\) respectively, so each tail is a decreasing geometric sum with first term \(O(q^{-1/10})\) or smaller. This proves the second displayed bound after dyadic summation.

For \(e=1\), the number of marks at q is at most \(f_{\rm I}(q)+f_{\rm II}(q)\) for the same reason as in the companion. By [Elsholtz–Tao, Theorem 1.1](https://arxiv.org/pdf/1107.1010), the sum of these for primes up to X is \(O(X(\log X)^2\log\log X)\), giving the first bound. Finally apply Markov's inequality on dyadic intervals and the prime number theorem to obtain the relative-density assertion.
