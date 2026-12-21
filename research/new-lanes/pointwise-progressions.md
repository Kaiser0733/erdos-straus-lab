# Candidate theorem: many representations in every long progression

16 December 2026. **Draft for independent checking. This does not solve the problem for every integer.** No priority claim. The exponent \(3/4\) for initial segments is already in Dmytro Trybushnyi, [arXiv:2611.14167v2](https://arxiv.org/abs/2611.14167), with a uniform result for the numerator as well. That paper reports a Lean formalization of its result; no such formal verification is claimed here. This approach specializes to the numerator 4. It builds on the semi-composite conditioning in Benjamin Dahan, [arXiv:2611.08717](https://arxiv.org/pdf/2611.08717), §7, but uses coprime lattice spacing and concentration to allow substantially larger cofactors. It uses ordinary Bombieri–Vinogradov and a short Charlier-polynomial moment in place of an exceptional-modulus estimate or a polymer expansion.

## Statement and scope

Let \(R(n)\) count unordered representations of \(4/n\) by three **distinct** positive unit fractions. Put
\[
 C_0=\frac{3}{14\zeta(3)},\qquad
 A_* = C_0\big(1/8-\log(3/2)+1/3\big),\qquad
 c_*=\frac{4A_*^{1/4}}{6^{3/4}}=0.32509649\ldots .
\]
For any fixed \(0<c<c_*\), there should be a constant \(\gamma(c)>0\) such that, for all sufficiently large \(H\), in every arithmetic progression of \(H\) positive integers with positive step \(D\) satisfying
\[
 \log\log(3D)\le(\log H)^{1/5},
\]
at most \(H\exp[-c(\log H)^{3/4}]\) terms have \(R(n)<\gamma(c)(\log H)^{3/4}\). The starting point is unrestricted. The same argument works along any sequence with \(\log\log(3D)=o((\log H)^{1/4})\). The proof is asymptotic and is not offered as an effective finite threshold. The estimate counts terms, not the fraction of primes in an interval containing few primes. In particular it does **not** locate a witness for a particular hard prime.

## 1. Witnesses and geometry of the bins

All logarithms are natural. Work with a large parameter \(t\asymp(\log H)^{1/4}\), calibrated below. Take any fixed finite disjoint grid of half-open boxes \(j\) whose closures lie in
\[
 \mathcal D=\{(s,\alpha,\beta,v): s,\alpha,\beta,v>0,\quad
                        v<\alpha+\beta<s/2\}.
\]
Use a rectangular grid so the \(s\)-intervals of different boxes are either identical or disjoint. In a box use positive coprime integers \(u,a\), an odd positive integer \(q\) coprime to \(ua\), and a prime \(\ell\nmid D\), where respectively
\[
 (\log\ell,\log u,\log a,\log q)/t\in j.
\]
The box inequalities always hold with fixed positive margins. Define
\[
 S=q\ell,\qquad S\equiv-1\pmod{4ua},\qquad
       n\equiv-u/a\pmod S.
\]
The last condition is a single reduced residue because \(\gcd(S,ua)=1\). These conditions give a split: write \(m=(S+1)/(4ua)\), \(d=(an+u)/S\); the triple is
\[
                 (m u d,\; n m a d,\; n m a u).
\]
Multiplying out verifies the identity. Since \(a>2\), equality of the first and second or the first and third entries would force \(a\mid u\). Equality of the last two would give \(d=u\), forcing \(a\mid S-1\) by coprimality, impossible since \(a\mid S+1\). From the ordered triple recover \(a/u\) by dividing the second by \(n\) times the first, then \(d/u\) by dividing the second by the third, and then \(m,S\). Since \(\ell>q\), the prime \(\ell\) is the unique largest prime factor of \(S\). Thus each unordered triple is counted at most six times.

We will discard some pairs \((u,a)\) based only on the box and an ordinary prime-distribution estimate. Write \(W_j(n)\) for the number of surviving witnesses in box \(j\). For a fixed \(\ell\), all events across its boxes are mutually exclusive. Indeed if two occur, \(\ell\mid ua'-u'a\). Both products are smaller than \(\ell\), since each coordinate \(u,a,u',a'\) is smaller than \(\sqrt\ell\). Coprimality gives identical \(u,a\). Also \(q\equiv-\ell^{-1}\bmod 4ua\) and \(q<ua\), so \(q\) is fixed. Thus for each \(\ell\) there is at most one hit.

Write \(s_-,s_+\) for the \(s\)-endpoints of a box, and \(\Delta\alpha,\Delta\beta,\Delta v\) for its other widths. Put
\[
 h_j=s_++v_+,\quad
 c_j=C_0\log(s_+/s_-)\Delta\alpha\Delta\beta\Delta v,\quad
 \lambda_j=c_jt^3.
\]
There are at most \(K_j\ll e^{h_jt}t^2\) candidate events. For each \(u,a,q\) the progression for \(\ell\) gives \(O(e^{s_+t}/(ua))\) integers by the box margins, and the harmonic sums over \(u,a\) cost \(O(t^2)\).

## 2. Prime distribution at the two large-prime endpoints

For \(M=4ua\) and \(L_j=\log(s_+/s_-)\), define
\[
 E(M)=\max_{(r,M)=1}
 \left|\sum_{\substack{e^{s_-t}<\ell\le e^{s_+t}\\\ell\equiv r\bmod M}}
        \frac1\ell-\frac{L_j}{\phi(M)}\right|
\]
where the sum is over primes. For every fixed \(A>0\), ordinary Bombieri–Vinogradov and partial summation give
\[
                 \sum_{M\le4e^{(\alpha_++\beta_+)t}} E(M)\ll_A t^{-A}.
\]
Indeed the modulus range is smaller by a fixed power than the square root of **every** argument in the interval. Apply the usual theorem on \(\pi(x;M,r)-\operatorname{li}(x)/\phi(M)\) at both endpoints and integrate the sum of absolute errors against \(dx/x^2\), spending one logarithm. This is the standard Bombieri–Vinogradov theorem, not a claim of a power saving in the original prime scale.

Discard all pairs with \(M E(M)>t^{-1}\). For the discarded pairs
\[
                  \sum_{\rm discarded}\frac1{ua}\ll_A t^{-A}
\]
for arbitrary \(A\), since \(\sum_{M\ {\rm bad}}1/M\le t\sum_M E(M)\), each \(M\) occurs at most \(\tau(M)\) times, and \(\sum_{M\le e^{O(t)}}\tau(M)^2/M\ll t^4\) by \(\tau^2\le\tau_4\) and the harmonic sum. Apply Cauchy–Schwarz. For every retained pair and each coprime \(q\), the prime sum with \(\ell q\equiv-1\bmod M\) and \(\ell\nmid D\) equals
\[
                   \frac{L_j}{\phi(M)}(1+O(1/t)).
\]
In fact \(\log D\le e^{o(t)}\), so the removal of the primes dividing \(D\) costs at most \(e^{-s_-t+o(t)}\), negligible even after multiplication by \(M\).

## 3. The conditional CRT law and its concentration

First count only progressions \(n=r+Dk\) with \(\gcd(r,D)=1\). The full Chinese remainder model takes \(k\) uniform modulo a common multiple of all witness moduli and the primes up to \(Y=t^{7/2}\). It is harmless to include all prime powers needed up to each bin's upper bounds. The coordinates at different primes are independent. At primes not dividing \(D\), \(n\) is uniform modulo every chosen prime power. At primes dividing \(D\), \(n\) is certainly a unit.

Let \(F(n)=\prod_{p\le Y}(1-\mathbf1_{p\mid n})\). For now condition on \(F=1\), still a product law. Reveal prime coordinates in increasing order, revealing the entire needed prime power when its prime is reached. At the start of a common \(s\)-interval, reveal everything through \(e^{s_-t}\). In particular all the \(q\)-conditions in that block are known. Each \(\ell\) in the block then has an independent vector of mutually exclusive hits (or no hit). If \(b\) denotes the past residue tuple, the conditional mean in box \(j\) is
\[
 \mu_j(b)=\sum_{\substack{q,u,a\ {\rm in\ box}\\(a,u)=1,\ (q,ua)=1\\
             ab+u\equiv0\bmod q\\{\rm retained}}}
     \sum_{\substack{\ell\ {\rm in\ interval},\ \ell\nmid D\\
                              \ell q\equiv-1\bmod 4ua}}\frac1\ell .
\]
We prove \(\mu_j(b)=\lambda_j+o(t^3)\) except with probability \(\le e^{-\omega(t^3)}\), and uniformly \(\mu_j(b)=O(t^3)\).

**Lattice bound.** For each odd \(q\) its contribution to \(\mu_j\) is \(O(t^2/q)\) uniformly in the history. If \(b\) is not a unit modulo \(q\), it contributes zero. Otherwise use Step 2 and sum \(1/\phi(4ua)\) over admissible pairs. In a dyadic rectangle of sides comparable to \(U,A\) for \(u,a\), write
\[
 \frac1{\phi(4ua)}=\frac{h(u)h(a)}{2ua},\qquad
 h(w)=\sum_{\substack{e\mid w\\ e\ {\rm odd}}}\frac{\mu^2(e)}{\phi(e)}
      =\prod_{\substack{p\mid w\\p>2}}\frac p{p-1},
\]
where \(\mu\) without a subscript denotes the Möbius function. In expanding the weights take \(e\mid u,\ d\mid a\), coprime to \(q\). Distinct coprime pairs give distinct rational numbers \((u/e)/(a/d)\). The cross-determinants of these fractions are nonzero multiples of \(q\): this follows on dividing \(u a'-u'a\) by \(ed\). The fractions lie in an interval of length \(O(Ud/(Ae))\) and are spaced by at least a constant times \(q d^2/A^2\). Thus the number of pairs is \(O(1+UA/(edq))\). Summing the \(e,d\) weights and dividing by \(UA\) gives
\[
           O\left(\frac{t^2}{UA}+\frac1q\right)=O(1/q)
\]
because \(UA/q\) is exponentially large uniformly over these rectangles. Here \(\sum_{e\le X}\mu^2(e)/\phi(e)\ll\log(2X)\) by Euler products or divisor expansion. There are \(O(t^2)\) rectangles. This argument is also valid if no pairs are discarded and the prime sum is replaced by \(1/\phi(4ua)\).

Consequently changing one prime-power coordinate of \(b\) at a prime \(p\) can alter \(\mu_j\) by at most \(O(t^3/p)\), by summing over multiples of \(p\). Condition further on all prime coordinates in \(\mathcal S=\{p\le Y\}\cup\{p:p\mid D\}\), which are units. Only coordinates from this set needed for \(q\) are relevant to \(\mu_j\). The remaining independent coordinates have total squared difference bounds \(O(t^6/Y)\). The bounded-differences inequality gives
\[
 \Pr\left(\left|\mu_j-\mathbb E[\mu_j\mid\mathcal S]\right|>
                 t^3/\log t\,\middle|\,\mathcal S\right)
 \le 2\exp(-c_1 Y/\log^2 t)=e^{-\omega(t^3)}.
\]
Here conditioning on \(\mathcal S\) means fixing those coordinates, not conditioning on a random set of primes. The inequality follows also by the Doob martingale exposing one independent coordinate at a time and the usual bounded increment estimate. This concentration will be used without conditioning on any future good event.

## 4. Evaluation of the mean after fixing the small coordinates

Write \(q=q_0q_1\), where \(q_0\) contains all prime powers in \(q\) supported on \(\mathcal S\). For some sufficiently small fixed \(\xi>0\) with \(\xi<\alpha_-/3\), discard temporarily the \(q\) with \(q_0>e^{\xi t}\). Their harmonic sum is \(o(t)\): for \(Q=e^{v_+t}\),
\[
 \sum_{q\le Q}\frac{\log q_0}{q}
 \ll t\sum_{p\in\mathcal S}\frac{\log p}{p-1}=o(t^2).
\]
The last sum is \(O(\log Y+\log\log(3D))\), by splitting the divisors of \(D\) at \(\log(3D)\), bounding the larger ones by \(\sum_{p\mid D}\log p\le\log D\) after taking out the denominator, and using \(\sum_{p\le X}\log p/p=O(\log X)\). By the lattice bound the discarded \(q\) cost \(o(t^3)\) uniformly.

For the remaining \(q\), the random condition modulo \(q_1\) has probability \(1/q_1\) when \((q,ua)=1\), independent of the fixed condition modulo \(q_0\). Replace each prime sum by its Step 2 main term with total error \(o(t^3)\) and then restore the discarded **pairs** in that main term. For the latter operation define
\[
 R_{u,a}=\sum_{\substack{q\ {\rm remaining}\\ q_0\mid ab+u}}\frac1{q_1}
       \ll t\sum_{\substack{d\le e^{\xi t}\\d\mid ab+u}}1 .
\]
In the last upper bound one may restrict to \(d\) supported on \(\mathcal S\), or choose any integer representative \(b\) of the fixed residues. Uniformly
\[
             \sum_{u,a}\frac{R_{u,a}^2}{ua}\ll t^7 .
\]
Indeed, after opening the square, \(u\) is in one class modulo \([d,d']\le e^{2\xi t}\); its harmonic sum is \(O(t/[d,d'])\) by the lower bound \(u>e^{\alpha_-t}\). Also \(\sum_{d,d'\le e^{\xi t}}1/[d,d']\ll t^3\) by extracting the gcd. Now use weighted Cauchy–Schwarz, the arbitrary saving on discarded pairs in Step 2, and \(4ua/\phi(4ua)\ll t\), to see that restoration costs \(o(t^3)\).

It remains to evaluate
\[
 L_j\sum_{q\ {\rm remaining}}\frac1{q_1}
 \sum_{\substack{(a,u)=1,\ (q,au)=1\\u\equiv-ab\bmod q_0}}
                  \frac{h(a)h(u)}{2ua} .
\]
All variable intervals here and below are the relevant box intervals. Put \(T_u=t\Delta\alpha,\ T_a=t\Delta\beta\). For fixed \(a\) coprime to \(q\), the inner sum over \(u\), without \(h(a)/(2a)\), is
\[
 \frac{T_u}{q_0}\frac{\phi(aq_1)}{aq_1}
 \prod_{p\nmid2a q}\left(1+\frac1{p(p-1)}\right)
 +O\!\left(t\tau(aq_1)e^{-\alpha_-t}\right).
\]
For clarity: impose \((u,aq_1)=1\) by Möbius inversion; in expanding \(h(u)\), its divisor \(e\) can be restricted initially to \((e,2a q)=1\) since that coprimality is automatic on the surviving \(u\). Thus each term is a single progression modulo \(q_0 e d\) for \(d\mid aq_1\). Its harmonic sum differs from \(T_u/(q_0 e d)\) by \(O(e^{-\alpha_-t})\), uniformly even in the modulus. Summing the errors costs at most \(O(t\tau(aq_1)e^{-\alpha_-t})\); the tail of the Euler product for \(e>e^{\alpha_+t}\) is \(O(e^{-\alpha_+t})\) by \(\sum_{e\le X}e/\phi(e)=O(X)\), which follows by divisor expansion.

For the \(a\)-sum, use \(h(a)\phi(a)/a=1-\tfrac12\mathbf1_{2\mid a}\). Expand the remaining product in \(e\) with weight \(\mu^2(e)/(e\phi(e))\) and \((e,2q)=1\), and impose \((a,e q)=1\). For odd \(e q\) the harmonic sum of the parity factor over these \(a\)'s equals
\[
             \frac34 T_a\frac{\phi(e q)}{e q}
                    +O(\tau(e q)e^{-\beta_-t}).
\]
Since \(\sum_e\tau(e)/(e\phi(e))<\infty\), this gives, including the factor \(1/q_1\), the main term per \(q\)
\[
           \frac38 T_a T_u\,
             \frac{\phi(q)}{q^2}\frac{\phi(q_1)}{q_1}
                    \prod_{p\nmid2q}(1+p^{-2}).
\]
The summed errors are exponentially small: for the first sum one can bound \(\tau(aq_1)\le e^{o(t)}\) uniformly at these scales and \(\sum_{q_0\le e^{\xi t},q_1\le Q}1/q_1\ll t e^{\xi t}\); for the second sum use \(\sum_{q\le Q}\tau(q)/q\ll t^2\). The factor \(\phi(q_1)/q_1\) is \(1+o(1)\) uniformly because every prime of \(q_1\) exceeds \(Y\) and \(\log q_1=O(t)\). Restoring \(q\) with too large \(q_0\) in this last explicit main term costs \(o(t^3)\).

Finally
\[
 \sum_{\substack{q\le Q\\q\ {\rm odd}}}
     \frac{\phi(q)}{q^2}\prod_{p\nmid 2q}(1+p^{-2})
             =\frac4{7\zeta(3)}\log Q+O(1).
\]
To see it, factor out \(\prod_{p>2}(1+p^{-2})\); the remaining multiplicative factor on odd \(q\) is the product over \(p\mid q\) of \((1-1/p)/(1+p^{-2})\). Expand as a divisor sum whose squarefree local nonconstant coefficients are \(O(1/p)\); their absolute sum weighted by \((1+\log d)/d\) converges. The average at an odd prime is \((1-1/p)(1+1/p^2)+(1/p)(1-1/p)=1-1/p^3\), including the factored-out constant, and oddness contributes \(1/2\). This proves the formula and
\[
             \mathbb E[\mu_j\mid\mathcal S]=c_j t^3+o(t^3)
\]
uniformly, as needed.

## 5. Conditional polynomial moment

Let \(k_j=\lfloor e^{-h_j}\lambda_j\rfloor\), fixed independently of the CRT history. Write
\[
 P_j(w)=\sum_{i=0}^{k_j}
 (-1)^i\frac{(k_j)_i}{\lambda_j^i}\binom wi
 =\frac{k_j!}{(-\lambda_j)^{k_j}}[z^{k_j}]e^{-\lambda_j z}(1+z)^w ,
\]
with descending factorial \((k)_i\). In particular \(P_j(0)=1\), all binomial-basis coefficients have absolute value at most one, and \(|P_j(w)|\le2^w\) for nonnegative integer \(w\).

Take one block of boxes with the same large-prime interval and condition on its past. Write \(p_{\ell j}\) for the conditional probability of a hit at \(\ell\) in box \(j\). Uniformly \(\sum_j p_{\ell j}\le e^{-c_2t}\) for some fixed \(c_2>0\): there is at most one eligible \(q\) per pair and the number of pairs is at most \(O(e^{s_-t/2})\). The exact joint generating function is
\[
 \mathbb E\!\left[\prod_j (1+z_j)^{W_j}(1+w_j)^{W_j}\mid {\rm past}\right]
 =\prod_\ell \left(1+\sum_j p_{\ell j}(z_j+w_j+z_jw_j)\right).
\]
At \(|z_j|=|w_j|=\sqrt{k_j/\lambda_j}\le1\), multiplying by
\(\exp[-\sum_j\lambda_j(z_j+w_j)]\) gives modulus bounded by
\[
                   \exp\left(\sum_j k_j+o(t^3)\right)
\]
whenever all means in the block are good, \(\mu_j=\lambda_j+o(t^3)\). Indeed use \(\log|1+x|\le\mathrm{Re}(x)+O(|x|^2)\); the squared errors sum to \(O(e^{-c_2t}\sum_j\mu_j)=o(1)\), the linear terms cancel up to \(o(t^3)\), and \(\sum_j\mu_j |z_j w_j|=\sum_j k_j+o(t^3)\).

Use Cauchy's coefficient bound at degrees \(k_j,k_j\) and Stirling to obtain
\[
 \mathbb E\!\left[\prod_{j\ {\rm in\ block}}P_j(W_j)^2
                 \mid {\rm past}\right]
 \le\exp\left(-\sum_{j\ {\rm in\ block}}
                k_j\log(e\lambda_j/k_j)+o(t^3)\right)
\]
on those good histories. To multiply these estimates, place the indicator of each good history immediately before its block and integrate backwards by the tower property. There is **no** assumption of independence between different blocks. The contribution of the union of bad histories is negligible: by Cauchy–Schwarz, Steps 3–4 and \(\prod_j P_j(W_j)^4\le16^{\sum W_j}\), it is at most \(\exp[-\omega(t^3)]\exp[O(t^3)]\). The latter moment bound follows by the same conditional Bernoulli product block by block, using only the uniform bound on the means. Thus
\[
 \mathbb E_{\rm CRT} F(n)\prod_j P_j(W_j)^2
       \le \exp[-(A+B+o(1))t^3],\qquad
 A=\sum_j c_j e^{-h_j},\qquad B=\sum_j c_j h_j e^{-h_j}.
\]
We conditioned throughout on \(F=1\); multiplying by its probability can only improve this nonnegative bound.

For a lower bound at small counts, put \(\theta=(1-\max_j e^{-h_j})/2>0\). The polynomials satisfy the difference relation
\[
 P_j(w+1)=\big(1+(w-k_j)/\lambda_j\big)P_j(w)
                     -(w/\lambda_j)P_j(w-1)
\]
with the last term omitted at zero. This follows immediately by applying \(-z\,d/dz\) to the generating series. By induction \(P_j(w+1)/P_j(w)\ge\theta\) while \(0\le w\le\theta^2\lambda_j\), since the right-hand ratio is at least \(1-k_j/\lambda_j-w/(\theta\lambda_j)\). Therefore for any sufficiently small fixed \(\rho>0\),
\[
         \sum_j W_j\le\rho t^3
         \quad\Longrightarrow\quad
         \prod_jP_j(W_j)^2\ge\theta^{2\rho t^3}.
\]

## 6. Transfer back to progressions; removing the prefilter

A product of witness indicators and small-prime divisibility indicators is either empty or a single residue class in the progression index \(k\), even at moduli sharing a factor with \(D\): first solve each linear congruence in \(k\), then use generalized CRT. Hence its count in any block of \(H'\) consecutive indices differs from \(H'\) times its CRT probability by at most 1. The binomial-basis expansion bounds the total absolute coefficient sum for \(F\prod_jP_j(W_j)^2\) by
\[
 2^{Y}\prod_j(K_j+1)^{2k_j}\le\exp\big((2B+o(1))t^4\big).
\]
Here \(\binom{W_j}i\) is exactly the sum of products over \(i\)-subsets of the \(K_j\) candidate events. Thus with \(F=1\) the number of indices with \(\sum W_j\le\rho t^3\) is at most
\[
 \theta^{-2\rho t^3}
      \left(H'\exp[-(A+B+o(1))t^3]+\exp[(2B+o(1))t^4]\right).
\]

For a small fixed \(\varepsilon>0\), choose \(t^4=(1-2\varepsilon)\log H/(2B)\). All preceding estimates hold uniformly for the same \(t\), step \(D\), any reduced starting residue and all subprogression lengths \(H'\).

Now handle the terms removed by \(F\). For \(n\) let \(d\) be its entire \(Y\)-smooth part (all prime powers in \(n\) at primes \(\le Y\)). If \(d\le H^\varepsilon\), then \(d\) is coprime to the step \(D\) in a reduced progression. Among the original terms divisible by \(d\), the quotients \(n/d\) form a reduced progression of step \(D\) and length at most \(H/d+1\). Retain those with \(F(n/d)=1\). Every representation of \(n/d\) gives one of \(n\) by scaling each denominator by \(d\), injectively. Apply the last bound and sum for \(d\le H^\varepsilon\): the main term costs only an extra \(O(\log H)\), and the total error is \(H^{1-\varepsilon+o(1)}\).

If \(d>H^\varepsilon\), some \(Y\)-smooth divisor \(d'\mid d\) lies in \((H^\varepsilon,YH^\varepsilon]\) by multiplying prime factors one at a time. There are at most \(2H/d'\) original multiples of any such \(d'\). By Rankin's trick with \(\sigma=1/\log Y\),
\[
 \sum_{\substack{d'>H^\varepsilon\\P^+(d')\le Y}}\frac1{d'}
 \le H^{-\varepsilon\sigma}
       \prod_{p\le Y}(1-p^{-1+\sigma})^{-1}
 \le \exp\big[-\varepsilon\log H/\log Y+O(\log Y)\big],
\]
negligible on this scale. A nonreduced progression is reduced by dividing all terms and the step by their common gcd first, then scaling back. This cannot decrease the guaranteed number of representations.

By injectivity up to six permutations, these estimates give the claim, for any exponent constant strictly below
\[
 (A+B-2\rho|\log\theta|)\left(\frac{1-2\varepsilon}{2B}\right)^{3/4}
\]
and any \(\gamma>0\) smaller than \(\rho ((1-2\varepsilon)/(2B))^{3/4}/6\).

## 7. Optimizing the limit

Choose larger and finer finite interior grids, before taking \(H\) large. The sums \(A,B\) converge in this approximation to the integrals
\[
 C_0\int_{\mathcal D} e^{-(s+v)}\,\frac{ds}{s}\,d\alpha\,d\beta\,dv,
 \qquad
 C_0\int_{\mathcal D}(s+v)e^{-(s+v)}\,\frac{ds}{s}\,d\alpha\,d\beta\,dv .
\]
The first is
\[
 C_0\int_0^\infty\frac{e^{-s}}s
                   \int_0^{s/2} z(1-e^{-z})\,dz\,ds
      =C_0\left(\frac18-\log(3/2)+\frac13\right)=A_*,
\]
by \(z=\alpha+\beta\). The second is \(3A_*\) by replacing the exponent by \(-r(s+v)\), scaling all variables to get \(r^{-3}A_*\), and differentiating at \(r=1\). These integrals are convergent. The limiting expression with \(\rho,\varepsilon\downarrow0\) is \(c_*\). For any smaller \(c\), first fix a finite grid with slack, then small \(\varepsilon,\rho\) (depending on that grid), then \(\gamma\). This order avoids any need for analytic estimates uniform as the box margins shrink.

## Limits and audit targets

- The CRT calculation is transferred by a polynomial, not by assuming random factorization of a fixed input. The strength of the conclusion is nevertheless statistical: its upper bound on exceptions goes to infinity, not zero.
- The lattice bound needs primitive pairs, \(q<ua\) by a power margin, and a uniform prime-sum bound. The removal of bad moduli must be paid only after averaging over unfixed coordinates; the second moment there concerns \(q_0\), not all of \(q\).
- A block's hits are independent across its large primes conditional on the past. They are **mutually exclusive**, not independent, across different bins at the same prime. Cross-block dependence is why the square moment and the backwards induction matter.
- The numerator 4 is fixed; the constants here should not be compared as uniform-in-\(K\) constants. In particular the method is not claimed to improve every regime of Trybushnyi's result.
- Independent proof review is requested before promoting this draft. A useful next check is to rewrite the conditional mean without bin shorthand, including the exact density at each odd prime and the parity correction at 2. A route beyond \(3/4\) likely needs an ingredient beyond bounded-product CRT moments: see §9 of Trybushnyi's paper for an independent-events obstruction.
