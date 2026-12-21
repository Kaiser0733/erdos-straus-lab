# A concentrated family of distinct Type II splits for almost all primes

16 Dec 2026. **Proof candidate for independent review. No priority claim.** The positive theorem in §§1–4 stands on its own. The only heavy input is Bombieri–Vinogradov below level \(1/2\). No conjecture about individual primes, and no assertion that all representations concentrate.

## 1. Statement and explicit denominators

Let \(X\to\infty,\ L=\log X\), and choose a prime q uniformly among those with \(X<q\le2X\). Use the set \(\mathcal T\) of all positive integer triples \(t=(A,B,D)\) with
\[
 X^{1/100}\le A,B\le X^{1/50},\quad (A,B)=1,\qquad
 X^{1/10}\le D\le X^{1/8}.
\]
Put \(s_t=4ABD-1\) and let
\[
    Z_X(q)=\#\{ t\in\mathcal T:qA+B\equiv0\bmod s_t\}.
\]
Then
\[
  \mathbb E_q\left(\frac{Z_X(q)}{L^3}-\kappa\right)^2\longrightarrow0,\qquad
  \kappa=\frac{(1/50-1/100)^2(1/8-1/10)}{4\zeta(2)}
               \prod_{p>2,\ p\ {\rm prime}}\left(1+\frac1{p(p+1)}\right)>0.        \tag{1}
\]
In particular for a set of primes q of relative density one there are
\[
                                 \gg(\log q)^3
\]
**different unordered triples of distinct positive denominators** splitting \(4/q\), each with exactly two denominators divisible by q. Indeed, by (1) a fraction tending to one on each dyadic interval has \(Z_X(q)>\kappa L^3/2\); summing the exceptional counts dyadically gives the assertion. All logarithms are natural.

For each counted t, put \(s=s_t,\ C=(qA+B)/s\). Then \(s<X<q\) for large X, \(A,B,D,C\) are q-units (for C use \(q\nmid Bs\)), and
\[
 4ABCD=qA+B+C,\qquad
            (x,y,z)=(BCD,\ qABD,\ qACD).
\]
Clearing denominators gives the desired split. The only q-free denominator is x. Also \(C>B\) for large X since \(s\le4X^{0.165}\), \(B\le X^{0.02}\) and \(qA>X\). Thus \(y<z\). The smaller q-divisible entry gives \(s=4y/q-1\). At fixed q there is at most one counted tuple with that s: equality of \(B/A\bmod s\) forces equality as rationals since each cross-product is \(\le X^{0.04}<s\), and coprimality and s recover A,B,D.

The marks \(-B/C\equiv-s\bmod q\) are therefore distinct as well, since \(0<s<q\). Each mark is a nonsquare: \((-s/q)=(q/s)=(-1/s)(B/s)(A/s)=-1\) in Legendre/Jacobi notation, since \(s\equiv3\bmod4\) and every prime factor of \(ABD=(s+1)/4\) has Jacobi symbol +1 at s by reciprocity (a factor 2 means \(s\equiv7\bmod8\)).

## 2. Reducing prime moments to harmonic sums

For two tuples denote their data by \(A,B,D,s\) and \(A',B',D',s'\); put \(g=(s,s')\) and \(\Delta=BA'-B'A\). The two prime congruences are compatible iff \(g\mid\Delta\), and when compatible they give one reduced class modulo \([s,s']\), the lcm. Put
\[
 M_1=\sum_{t\in\mathcal T}\frac1{\varphi(s)},\qquad
 M_2=\sum_{t,t'\in\mathcal T}
           \frac{\varphi(g)\,1_{g\mid\Delta}}{\varphi(s)\varphi(s')}.
\]
These are the predicted first and second moments, by \(\varphi(g)\varphi([s,s'])=\varphi(s)\varphi(s')\).

Here are details ensuring that the multiplicities of the moduli cause no loss. All moduli in either sum are at most \(16X^{0.33}\le X^{2/5}\). Let \(\mathcal E_m\) denote the maximum absolute error in counting primes in a reduced class modulo m on \((X,2X]\), with reference \(({\rm li}(2X)-{\rm li}(X))/\varphi(m)\). By [Bombieri–Vinogradov in Elsholtz–Tao, (A.13)–(A.14)](https://arxiv.org/pdf/1107.1010#page=49) at \(\theta=2/5\), applied at both endpoints,
\[
   \sum_{m\le X^{2/5}}\mathcal E_m\ll_J X L^{-J}
\]
for every fixed J. Also \(\mathcal E_m\ll X\tau(m)/m\) by counting integers and \(m/\varphi(m)\le\tau(m)\).

Write \(d_j(n)\) for the number of ordered j-fold factorizations, \(\tau=d_2\). The number of candidate tuples with \(s\mid m\) is at most
\[
       R(m)=\sum_{s\mid m,\ s\equiv3\bmod4}d_3((s+1)/4),
\]
so either multiplicity is at most \(R(m)^2\) (R integral). We have
\[
                    \sum_{m\le X}\frac{\tau(m) R(m)^4}m\ll L^{O(1)}.             \tag{2}
\]
Indeed \(R(m)^4\le\tau(m)^3\sum_{s\mid m,\ s\equiv3(4)}d_3((s+1)/4)^4\). Write \(m=su\), use \(\tau(su)\le\tau(s)\tau(u)\), and apply Cauchy to the sum of \(\tau(s)^4 d_3((s+1)/4)^4/s\). The two resulting sums, and the u sum, are bounded by fixed log powers using \(\sum_{n\le X} d_j(n)^h/n\ll_{j,h} L^{j^h}\) for fixed positive integers j,h. This follows by the Euler product: the first-order prime term is \(j^h/p\), higher terms total \(O_{j,h}(p^{-2})\) per prime. In the shifted sum change variables \(s=4n-1\).

Cauchy now bounds \(\sum_{m\le X^{2/5}} R(m)^2\mathcal E_m\) by the square root of \((\sum\mathcal E_m)(X\sum\tau(m)R(m)^4/m)\) up to a constant. Taking J sufficiently large, the total error is \(o(X/L)\). Thus, writing \(b_X=({\rm li}(2X)-{\rm li}(X))/(\pi(2X)-\pi(X))\to1\),
\[
           \mathbb E_q Z_X(q)=b_X M_1+o(1),\qquad
           \mathbb E_q Z_X(q)^2=b_X M_2+o(1).                              \tag{3}
\]

## 3. Local means and cancellation of the small gcds

On \(\mathcal T\) put probability proportional to \(1/(ABD)\), writing \(\mathbf E\) for this harmonic law and also for two independent copies when needed. The normalizer is
\[
       J_X=\sum_{\mathcal T}\frac1{ABD}
         \sim\frac{(1/50-1/100)^2(1/8-1/10)}{\zeta(2)}L^3 .
\]
For each **fixed** modulus m, in the limit A,B,D modulo m are uniform on triples with \((A,B,m)=1\). To see both facts, first ignore the coprimality restriction: each coordinate under harmonic weighting is asymptotically uniform modulo every fixed integer by summing over progressions. Impose coprimality at primes up to an arbitrary fixed cutoff by CRT, then let the cutoff grow. The omitted probability is \(O(\sum_{p>\text{cutoff}}p^{-2})\), since a harmonic coordinate in \([X^\alpha,X^\beta]\) is divisible by p with probability \(\ll_{\alpha,\beta}1/p\) by direct summation. This also gives a bounded cost for removing the coprimality restriction in upper bounds on nonnegative sums.

Let \(W(s)=s/\varphi(s)\), \(W_y(s)\) the product of the local factors for primes \(\le y\). Uniformly for large X,
\[
       \mathbf E W(s)^{12}\ll1,\qquad
       \lim_{y\to\infty}\limsup_{X\to\infty}\mathbf E(W(s)-W_y(s))=0.          \tag{4}
\]
Indeed, for given A,B the event \(d\mid s\) forces D into at most one class modulo d. A harmonic coordinate in \([X^\alpha,X^\beta]\) occupies any specified residue class modulo d with probability \(\ll_{\alpha,\beta}1/d+X^{-\alpha}\) by summation by parts. Expand \(W(s)^{12}\) over squarefree d with prime weight \((1-1/p)^{-12}-1\ll1/p\). The \(1/d\) term sums to a convergent Euler product; the \(X^{-0.10}\) term costs at most \(X^{-0.10}(\log X)^{O(1)}=o(1)\), using \(d\le4X^{0.165}\). The same argument with exponent 1 and a factor \(p>y\) proves the second part.

At an odd prime p, the limit probability that p divides s is \((p-1)/(p(p+1))\): A,B are both units with probability \((p-1)/(p+1)\) and then one D residue works. At 2 the probability is zero. Thus
\[
    \mathbf E W(s)\to w:=\prod_{p>2}\left(1+\frac1{p(p+1)}\right),\qquad
    M_1\sim J_X w/4=\big(\kappa+o(1)\big)L^3,
\]
where we used \(1/\varphi(s)=(1+o(1)) W(s)/(4ABD)\) uniformly.

For fixed G let \(K=\operatorname{lcm}(1,\ldots,G),\ g_K=(s,s',K)\). Then
\[
   \mathbf E\big[W(s)W(s')\varphi(g_K)1_{g_K\mid\Delta}\big]\ \longrightarrow\ w^2 .
                                                                            \tag{5}
\]
First replace W by \(W_y\) for a fixed y. Work modulo the lcm of K and all primes up to y. In the limiting law, condition on s and \(s'\) modulo this modulus. At any prime power dividing \(g_K\), both A and B must be units. More explicitly, at the full prime-power component of the modulus, if \(p\mid s\), then \(4ABD=s+1\) specifies a unique D for every unit pair A,B, each equally likely. This prime is odd. Hence \(B/A\) is uniform on the units modulo \(g_K\), by CRT, and likewise \(B'/A'\) independently. The equality of these two ratios has probability exactly \(1/\varphi(g_K)\), including \(g_K=1\). This cancels the entire local factor. Finally let y tend to infinity, using (4), independence of the two tuples, and the fixed bound \(g_K\le K\). This proves (5).

## 4. Large common divisors

We show that
\[
  \lim_{G\to\infty}\limsup_{X\to\infty}
   \mathbf E\big[ W(s)W(s')\varphi(g)1_{g\mid\Delta}1_{g>G}\big]=0 .          \tag{6}
\]

**Unequal ratios.** If \(\Delta\ne0\) then \(g\mid\Delta\) forces \(g\le X^{0.04}\). For any \(d\le X^{0.04}\),
\[
 \mathbf P(d\mid s,\ d\mid s',\ d\mid\Delta)
       \ll d^{-2}(d^{-1}+X^{-0.01}).
\]
For this upper bound ignore coprimality at bounded cost. Both denominators A and \(A'\) must be units modulo d. Fix \(A,B,A'\); at most one \(B'\) class is possible, costing \(O(d^{-1}+X^{-0.01})\). Then independently D and \(D'\) each occupy at most one class, costing \(O(1/d)\) each because \(d\le X^{0.04}\). By Hölder with (4) and independence across tuples, the part of (6) in question is at most
\[
 \begin{aligned}
  &\ll \sum_{G<d\le X^{0.04}}d\,[d^{-2}(d^{-1}+X^{-0.01})]^{11/12}\\
  &\ll \sum_{d>G} d^{-7/4}
      + X^{-0.01\cdot 11/12}\sum_{d\le X^{0.04}}d^{-5/6}
   \ll G^{-3/4}+X^{-1/400}.
 \end{aligned}
\]
Here d majorizes \(\varphi(d)\), and in the upper bound we require just divisibility, not exact gcd.

**Equal ratios.** Coprimality now gives \(A=A', B=B'\). The part with \(D=D'\) contributes exactly \(M_1\) to the unnormalized \(M_2\), hence \(O(M_1/J_X^2)=o(1)\) in the normalized expectation. Otherwise take \(D'>D\) by symmetry. Since \(g\mid4AB(D'-D)\) and \((g,4AB)=1\), we have \(g\le D'-D<D'\). Fix A,B,D and average over \(D'\). For each \(d\mid s\), the event \(d\mid s',\ D'>d\) has probability \(O(1/d)\): sum the reciprocals of the positive integers in the single progression beyond d up to \(X^{1/8}\), then divide by the full harmonic mass \(\asymp L\). Consequently
\[
    \mathbf E_{D'}[g\,1_{D'>D}]\ll\sum_{d\mid s}d/d=\tau(s).
\]
The weight \(W(s)W(s')\) and this divisor bound together are \(O_\epsilon(X^\epsilon)\) for every fixed \(\epsilon>0\) by the elementary divisor bound, since \(W(n)\le\tau(n)\). The probability that the second pair equals the first is \(O(X^{-0.02})\) uniformly in A,B by the harmonic weights. This gives \(o(1)\) and completes (6).

For \(g\le G\) one has \(g=g_K\). By nonnegativity we can bound that contribution from above by the **full** expression in (5), without needing an estimate of the truncated expression on \(g>G\). Equations (5) and (6) imply
\[
            \limsup M_2/(J_X/4)^2\ \le\ w^2.
\]
Combining with (3) and the first moment shows that the nonnegative mean square in (1) has limsup at most zero, as asserted.

## 5. Consequences and boundaries

* This is a concentration statement for **one restricted family** of Type II solutions. It does not estimate the variance of the full solution count. By [Elsholtz–Tao, Theorem 1.1](https://arxiv.org/pdf/1107.1010) and Markov, the total number of ordered splits for primes is \(O_\epsilon((\log q)^{3+\epsilon})\) outside a relative-density-zero set for each fixed \(\epsilon>0\). Thus its logarithmic exponent is 3 in relative density.
* In **pointwise-profinite-powers** each of the marks counted here covers the entire first-digit cylinder at \(e=1\). Therefore the number \(H(q)\) defined in **pointwise-profinite-average** is at least a positive constant times \((\log q)^3\) for a relative-density-one set of primes, complementing its \(O_\epsilon((\log q)^{3+\epsilon})\) upper bound there. The exact menu interpretation requires the *existential* modulus L in **pointwise-profinite-lower**, unrelated to the symbol \(L=\log X\) used in this note.
* Neither statement rules out infinitely many exceptional primes. In particular there is no unrestricted Erdős–Straus proof here.
