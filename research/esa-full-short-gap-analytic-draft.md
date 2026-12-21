# Prime-AP draft: a power-log gap between exact Type II and short HJ

**16 December 2026. Technical draft awaiting independent review.** The elementary logarithmic gap is proved separately in `esa-full-short-gap.md`. This note proposes a strengthening using the published relative prime number theorem of [Thorner–Zaman, arXiv:2108.10878v2, Theorem 1.1](https://arxiv.org/pdf/2108.10878v2). It is a lower bound on search depth on deliberately constructed primes, not a universal Erdős–Straus result or a bound for the number of exceptions. No priority claim.

## Proposed statement

For each \(\epsilon>0\), infinitely many primes \(p\equiv1\bmod840\) have a fixed smallest full Type II ordinary modulus \(r=23\), but the least negative short-HJ denominator is \(\gg_\epsilon(\log p)^{12/7-\epsilon}\). A short hit exists and can be supplied as a length-two word in the construction.

## 1. Base progression and potentially forbidden CRT coordinates

Let \(2<\alpha<3\), \(Y\to\infty\), \(B=Y^\alpha\) (cutoffs rounded down), and set
\[
 M=\prod_{\ell\le Y,\ \ell\ {\rm prime}}\ell^{\lfloor\log B/\log\ell\rfloor}.
\]
Thus \(\log M\asymp_\alpha Y\) by the ordinary prime number theorem. Impose \(p\equiv7\bmod 23^J\) for \(23^J\parallel M\), and \(p\equiv1\bmod M/23^J\). In addition use a prime \(v\equiv3\bmod4\), \(B<v\le2B\), and impose \(p\equiv-1\bmod v\). This fixes one reduced base class \(h_0\bmod m\), \(m=Mv\). For large \(p\) it gives the full witness at 23 and the negative length-two word at \(v\), as in the elementary gap note. All smaller candidate full ordinary moduli are residues and therefore impossible by the sign filter.

Any negative short denominator \(q\le B\) consisting entirely of primes \(\le Y\) is excluded by the elementary residue obstruction: its away prime powers divide \(M/23^J\). A remaining \(q\) has at most two distinct primes \(>Y\), and if two occur each has exponent exactly one, because \(B<Y^3\). For every prime \(\ell\in(Y,B]\), introduce a coordinate \(\omega_\ell\), uniform among units modulo \(\ell^{d_\ell}\), \(d_\ell=\lfloor\log B/\log\ell\rfloor\in\{1,2\}\). Let the independent-coordinate measure be \(\mathbb P_0\). An actual prime supplies the coordinate \(p\bmod\ell^{d_\ell}\).

For a potential negative length-three denominator \(q=xy-1\), write \(q=N A\), where \(A\) contains only primes \(\le Y\) other than 23, and \(N=23^j P\), with \(P\) a product of one or two large-prime powers. All actual \(p\equiv1\bmod A\); since \(p\equiv-x\bmod q\) and \(xy=q+1\), both \(x,y\equiv-1\bmod A\). Thus
\[
 x=A u-1,\quad y=A z-1,\quad N=Auz-u-z,\quad NA\le B.
\]
For each allowable triple, mark the corresponding tuple of one or two large residues \(p\equiv-x\) (swapping \(u,z\) is harmless); these residues are units because \(xy\equiv1\) at every factor of \(N\). It is legitimate to mark a superset: ignore the sign check and the congruence at the 23 power in building these events. A length-two denominator with a large prime factor forces its coordinate to be \(-1\bmod\ell\); mark this unary event. It then need not be marked separately as a pair event.

For a fixed \(N\), the triple count is
\[
 \ll_\delta B^\delta\min(N^{1/3},B/N)\quad(\delta>0).
\]
Indeed either one digit is 1, or \(Auz\le2N\), so some digit is \(\le(2N)^{1/3}\). Fixing an endpoint gives the factorization \(N+u=(Au-1)z\); fixing the middle gives \((Au-1)(Az-1)=NA+1\). The divisor bound yields the \(N^{1/3}\) estimate (adjusting its \(\epsilon\) to cover \(N^{4/3}\)). Alternatively fix \(A\le B/N\) and factor \(NA+1\). Summing as \(N\) ranges through \(P\cdot23^j\), split at \(B^{3/4}\); the two sides are geometric and the maximum is \(B^{1/4}\). Thus for each fixed large support and exponents there are \(O_\delta(B^{1/4+\delta})\) marked tuples.

Write \(K=C_\delta B^{1/4+\delta}\) with a sufficiently large constant, and choose \(\delta\) so that \(\alpha(1/4+\delta)<1\). Let \(U_i^0\) be the single-coordinate bad events, \(E_{ij}\) the pair bad events. For the latter both exponents are 1 (the underlying larger coordinate may still be sampled modulo its square). Their probabilities are bounded by
\[
 \mathbb P_0(U_i^0)\ll K/\ell_i,\qquad
 \mathbb P_0(E_{ij})\ll K/(\ell_i\ell_j).
\]
The single-variable bound allows the at most two exponents. Since \(\sum_{Y<\ell\le B}1/\ell=O_\alpha(1)\), their total weight is \(O(K)\) and incident weight at coordinate \(i\) is \(O(K/\ell_i)=o(1)\), uniformly.

## 2. Heavy unary masks and forest moments

Fix a sufficiently small absolute \(\eta>0\), say \(1/1000\). Mark an additional unary event at coordinate \(i\) when, at its fixed value \(x\), \(\sum_j\mathbb P_0(E_{ij}\mid\omega_i=x)>\eta\). Let \(U_i\) be the union with \(U_i^0\). By Markov's inequality \(\mathbb P_0(U_i)\ll_\eta K/\ell_i\); total and incident probabilities retain the same orders.

Replace each ordinary active edge by \(F_{ij}=E_{ij}\cap U_i^c\cap U_j^c\), and for every \(U_i\) add an active edge from \(i\) to a private dummy leaf. On every assignment, the dummy edges are isolated components. Avoidance of all active edges is exactly avoidance of all original events \(U_i,E_{ij}\). For ordinary \(F_{ij}\), uniformly in a fixed value at \(i\) the sum of outgoing conditional probabilities is at most \(\eta\) (zero at a unary-bad value).

Let \(F_j(G)\) count active forests with \(j\) edges in this augmented graph \(G\). Then
\[
 \mathbb E_0\sum_{j\ge0}2^j F_j(G)\le e^{C K}.
\]
To see this, total ordinary edge probability \(W=O(K)\). For a tree on \(k\ge1\) ordinary edges, root it, order the children, and anchor the first root edge; summing its label/value choices costs at most \(2W\). Every further edge added into a new vertex costs at most \(\eta\) after summing labels and integrating the new value, by induction from leaves of the rooted tree. One may drop distinct-label restrictions for this upper bound by integrating fresh independent copies at repeated labels, which agrees on terms with distinct labels. There are at most \(4^k\) rooted ordered shapes, so the sum of probabilities over \(k\)-edge ordinary trees is at most \(2W4^k\eta^{k-1}\). The only other connected forest components are single unary dummy edges, whose total probability is \(O(K)\). In a forest, components use disjoint real-coordinate sets, so their probabilities factor. Dropping disjointness in the enumeration of unordered components bounds the generating function by the exponential of the component sum; evaluate at \(2\).

## 3. A finite pointwise minorant using ranks instead of numbers of edges

For fixed active \(G\) and \(j\), sum the alternating edge-subset signs over subgraphs of forest rank \(j\) (rank is number of supported vertices minus number of connected components). Denote the coefficient \((-1)^j b_j(G)\), where \(0\le b_j(G)\le F_j(G)\). This remains true when one restricts to an exact vertex support.

Here is a short direct proof. Pick a total edge order. Group subgraphs by their unique **maximum** spanning forest \(F\) under that order. The subgraphs in a group are \(F\) together with an arbitrary subset of the eligible active edges inside its components, where an edge is eligible if every edge along its path in \(F\) is greater. This equivalence is the descending Kruskal algorithm. The signs of this group cancel unless the eligible set is empty, in which case the coefficient is \((-1)^{|F|}\). The rank and support are the same for all members of a group.

If \(G\) is nonempty, its smallest active edge can be added to or removed from any surviving forest that does not/does contain it. Addition does not form a cycle, since otherwise this globally smallest edge was an eligible extra. It also creates no eligible extra, since any new path would contain the globally smallest edge; removal cannot create one either. Thus the alternating rank polynomial has a factor \(1-z\), with quotient counting surviving forests not containing that edge, signed by rank. In particular at \(z=1\) the odd prefix
\[
 P_j(G)=\sum_{i\le j}(-1)^i b_i(G),\quad j\ {\rm odd},
\]
is a pointwise lower bound for the edgeless indicator, with error at most \(b_{j+1}(G)\). For empty \(G\) both give 1. By the forest moments, expected error is \(\ll 2^{-j}e^{CK}\).

For the analytic transfer write \(P_j\) as a sum of CRT functions grouped by rank and exact support. Each such function uses at most \(2j\) real coordinates, since a support of rank \(j\) has at most \(2j\) vertices (dummy coordinates are not CRT variables). The sum of their expected absolute values under \(\mathbb P_0\) is at most \(\mathbb E_0\sum_{i\le j}F_i(G)\le e^{CK}\), by the exact-support cancellation just proved. This grouping is needed: absolute summation of the original edge subsets would not give this bound.

## 4. Lower mass and effect of an exceptional character

Let \(\mathcal A\) be joint avoidance of the events \(U_i,E_{ij}\) in the independent CRT model. These are local events in one/two independent variables. Their total probability is \(O(K)\), and the sum of probabilities of events incident to any coordinate is \(o(1)\). Apply the elementary asymmetric Lovász local lemma with weights \(2\mathbb P_0(E)\) for each event \(E\); it gives \(\mathbb P_0(\mathcal A)\ge e^{-C'K}\), and for any event its probability conditional on avoiding any collection of other events is at most twice its original probability. Explicitly, the latter is proved inductively by separating neighboring events from independent ones, chaining the latter avoidance denominators \(\prod(1-2\mathbb P_0(F))\), and using that the total weight of neighbors is \(o(1)\). Chaining over all events gives the lower bound. The criterion applies to the original pair events, not just the disabled versions.

For any nontrivial character factor \(\chi_i\) on a new CRT coordinate \(\omega_i\), let \(\mathcal A_{-i}\) avoid only events not incident to \(i\). Since \(\chi_i\) averages to zero and \(\mathcal A_{-i}\) is independent of that coordinate, for a product character \(\chi\) having this factor,
\[
 \big|\mathbb E_0[\chi 1_{\mathcal A}]\big|
 \le \mathbb P_0(\mathcal A_{-i}\setminus\mathcal A)
 \le o(1)\mathbb P_0(\mathcal A_{-i})
 =o(1)\mathbb P_0(\mathcal A).
\]
The bound uses the conditional event estimate for the sum of incident events. Thus any weight \(1-\theta\chi\), \(0\le\theta\le1\), with a nontrivial new factor leaves at least half the original avoidance mass for large \(Y\).

## 5. The prime transfer, including absolute error and weak zeros

Choose odd \(j\asymp C_1 K\) with sufficiently large \(C_1\), and \(X=\exp(C_2 Y j)\) with \(C_2\) sufficiently large afterward. Every supporting CRT modulus \(q_S=m\prod_{\ell\in S}\ell^{d_\ell}\) has \(\log q_S=O_\alpha(Y)\), because \(|S|\le 2j\), each prime power is at most \(B\), and \(K=Y^{\alpha(1/4+\delta)}=o(Y/\log Y)\). Take \(h=X/2\). Thus \(q_S\le X^{1/100}\) for large \(Y\), the Theorem 1.1 size hypothesis follows directly from its displayed sufficient condition (1.8), even with an exceptional zero, and its relative error is
\[
 O(\exp(-c C_2 j)).
\]
Here \((\log X)^{2/5}(\log\log X)^{1/5}=o(Y)\). All quantitative constants are for fixed \(\alpha,\delta\).

For clarity, the effective exceptional-zero convention in that theorem comes from McCurley's width \(1/(13\log(3q_S))\) at height zero. Put \(Q_*=m B^{4j}\), bounding the lcm of any two supporting moduli, and call a qualifying real zero **strong** if \(1-\beta\le1/(26\log(3Q_*))\). There is at most one strong primitive real character/zero over the supporting moduli: two would contradict that same zero-free assertion at their lcm, where imprimitive induction preserves a real zero near 1. The strong zero is the exceptional term for every supporting modulus divisible by its conductor. Any weak exceptional term has secondary weight \(O(\exp(-c'C_2 j))\), since the prime interval starts at \(X/2\), and can be absorbed into the unweighted error.

If the strong conductor divides the base \(m\), the factor \(\lambda_0=1-\chi(h_0)\theta\) in Theorem 1.1 is positive, constant on the entire problem and can be factored out of **both** main and relative error terms. Here \(\theta=(X/2)^{-1}\int_{X/2}^{X} t^{\beta-1}\,dt\). Do not discard this possibly very small factor asymmetrically. If the strong conductor does not divide \(m\), it depends on at least one new local CRT coordinate by a nontrivial factor and gives one weight \(W_0=1-\theta\chi\) on the full product model (including the fixed base value). For a term whose support does not contain all new conductor primes its conditional character average is zero, matching the absence of that exceptional term from its AP main term. Otherwise its AP term is exactly the restriction of this same weight. If there is no strong character set \(W_0=1,\lambda_0=1\). In the base-conductor case take \(W_0=1\), and in the outside-base case take \(\lambda_0=1\).

Now sum the AP formula on each grouped CRT function from §3 and over its local residue assignments. After normalization by \(h/\varphi(m)\), this gives
\[
 \lambda_0\,\mathbb E_0[W_0 P_j(G)]
 + O\big(\lambda_0 e^{-c''C_2 j} e^{CK}\big).
\]
The absolute error bound uses the previously bounded sum of absolute values of the grouped functions, not the number of all edge subsets. Since \(0\le W_0\le2\), the expected minorant error is at most \(2^{1-j}e^{CK}\). The avoidance mass is at least \(\tfrac12 e^{-C'K}\) in the non-base-weight case by §4, and at least \(e^{-C'K}\) otherwise. With the choices of constants, the displayed prime sum is strictly positive, implying an actual \(p\in(X/2,X]\) with no bad event.

The elementary base excludes all short denominators \(\le B\) with only small factors, and the bad events exclude the rest. The inserted \(v\) remains a short hit regardless of the additional restrictions. Finally
\[
 \log p\asymp_\alpha Y^{1+\alpha(1/4+\delta)},\qquad
 B=Y^\alpha.
\]
The exponent \(\alpha/[1+\alpha(1/4+\delta)]\) approaches \(12/7\) as \(\alpha\to3^-\) and \(\delta\to0^+\), as asserted.

**Audit priorities.** Check the endpoint residue reduction for all short \(q\), support-wise grouping under Kruskal (not raw plus/minus signs), leaf independence with dummy coordinates, and Page-style uniqueness via the common modulus bound. This establishes no stronger statement for \(B\ge Y^3\): those events may involve three large primes and are not graph edges. Under a uniform fixed zero-free half-plane for all Dirichlet \(L\)-functions, a direct explicit-formula AP estimate would permit \(\log X\asymp Y\) in the same proof, but that optional assertion is not used here.
