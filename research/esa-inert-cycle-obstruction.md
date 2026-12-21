# Exact obstruction to external inert-prime cycle forcing, and the joint index-six defect

**16 December 2026. Finite counterexample to a proposed forcing step; elementary quotient observation.** The directed graph and the Type-I-only index-three analysis belong to [Chase Bryan's external nonresidue factor-cycle note](https://raw.githubusercontent.com/chasebryan/centl/main/research/erdos-straus/EXTERNAL-NR-FACTOR-CYCLE.md) and [Kneser divisor defect note](https://raw.githubusercontent.com/chasebryan/centl/main/research/erdos-straus/FAB-KNESER-DIVISOR-DEFECT.md). Those notes expressly do not claim that the general cycle forces a solution. We check why that particular inference fails and isolate the actual first possible defect when permitting both ESA types. No priority claim.

## Exact fixed-denominator box

Let \(p\equiv1\bmod8\) be prime, \(k>1\) with \(k\equiv3\bmod4\), \(C=(p+k)/4\) with \(p\nmid k\), so \(\gcd(C,k)=1\). For \(C=\prod \ell^{e_\ell}\), use
\[
 R_C=\left\{\prod\ell^{j_\ell}\bmod k:\ -e_\ell\le j_\ell\le e_\ell\right\}
      =\{d/C\bmod k:\ d\mid C^2\}.
\]
It contains 1 and \(C\bmod k\) and is inverse-symmetric. At the fixed denominator \(C\), Type I is equivalent to \(-p^{-1}\in R_C\) and Type II to \(-1\in R_C\). Indeed the remaining fractions sum to \(k/(pC)\), so
\[
(ky-pC)(kz-pC)=p^2C^2.
\]
Both factors are positive. In Type I one factor is \(d\mid C^2\) and the other \(p^2 C^2/d\); integrality is exactly \(d\equiv-pC\bmod k\), equivalent to \(-p^{-1}\in R_C\) by symmetry. In Type II the two factors are \(p d,p C^2/d\); integrality is exactly \(d\equiv-C\bmod k\). The second congruence in each case follows from the product and invertibility. Here \(C\) is \(p\)-free; hence any Type II split produced is distinct (the two \(p\)-scaled denominators could coincide only for \(d=C\), impossible as \(k>1\) is odd and \(\gcd(C,k)=1\)).

## The first prime \(p=1\bmod840\) already breaks cycle forcing

At \(p=2521\), use vertices the inert primes \(q<p\) and all directed edges to inert prime divisors of
\[
C_q=(p+k_q)/4,\qquad k_q=q\text{ if }q=3\bmod4,\quad k_q=3q\text{ otherwise}.
\]
There are 187 vertices. The graph has **one directed cycle**, which is also forced from its least vertex \(11\): no vertex on the cycle has an alternative outgoing inert prime. Every vertex on this cycle fails *both* fixed-denominator boxes:

| \(q\) | \(k_q\) | Factorization of \(C_q\) | Next inert prime | Box size |
| ---: | ---: | --- | ---: | ---: |
| 11 | 11 | \(3\cdot211\) | 211 | 7 |
| 211 | 211 | \(683\) | 683 | 3 |
| 683 | 683 | \(3^2\cdot89\) | 89 | 15 |
| 89 | 267 | \(17\cdot41\) | 17 | 9 |
| 17 | 51 | \(643\) | 643 | 3 |
| 643 | 643 | \(7\cdot113\) | 113 | 9 |
| 113 | 339 | \(5\cdot11\cdot13\) | 11 | 25 |

There are four vertices with solution boxes, \(23,29,37,1583\); none lies on a directed cycle. The companion checker verifies all primalities by trial division, all inert characters by Euler's criterion, all exact choices of factors and both residue boxes, and every vertex that lies on any directed cycle by reachability. This graph thus does not force a local hit on even *one* of its cycles. It is not a counterexample to checking **all** vertices: those four off-cycle successes are real. Independently, an ordinary Type II split at \(q=47\) is
\[
4/2521=1/644+1/30252+1/1217643.
\]

## Why a joint defect cannot be cubic

For an inert prime shift \(q=k\equiv3\bmod4\), let \(G=(\mathbf Z/q\mathbf Z)^\times\) and let \(H=\{h:hR_C=R_C\}\). Then \(H\subseteq R_C\) since \(1\in R_C\). An odd index \([G:H]\) implies \(-1\in H\), because the image in \(G/H\) of the order-two element \(-1\) must be trivial. This is already a Type II hit. Thus any odd-index failure of the Type I box, including the exact index-three defect, is **never** a failure of both channels. For this inference index three means the actual stabilizer; merely having every factor cubic does not imply the box fills the cubic subgroup.

Also \(-p^{-1}\) is a quadratic residue modulo \(q\): \(p\) is an inert unit at \(q\) by reciprocity and \(-1\) is negative at \(q\). At index two \(H\) is the quadratic subgroup, so Type I hits. Index four is impossible since \(q-1=2\bmod4\). Joint failure therefore has even index \(\ge6\).

When the index is exactly 6, identify \(G/H\) with \(\mathbf Z/6\mathbf Z\). The image of \(-1\) is 3; the image of \(-p^{-1}\) is an even class. Joint failure forbids 3 and both 2 and 4 (inverse-symmetry, and 0 is always present). Hence the image of \(R_C\) is contained in \(\{0,1,5\}\). It contains an odd class because \(C\bmod q\in R_C\) is a quadratic nonresidue and \(H\) lies in the square subgroup. By symmetry it contains both 1 and 5 in additive labelling. Therefore precisely one prime factor of \(C\) is outside \(H\); it has quotient class \(\pm1\) and exponent one. Indeed two such factors can be signed independently to contribute \(1+1=2\), and an exponent of at least two on one would also contribute 2. All other factors lie in \(H\). Conversely, that factor pattern in the index-six quotient and a nonzero even target \([-p^{-1}]\) already forbid both targets, whether or not the box fills each occupied coset.

For \(q\equiv3\bmod4\) the prime factors of \(C_q\) have the same quadratic character modulo \(q\) as modulo \(p\), by reciprocity and \(p\equiv-q\bmod \ell\). (For \(\ell=2\mid C_q\), \(q\equiv7\bmod8\), and both signs are \(+1\).) Thus exact joint index six would give a unique outgoing inert prime, at valuation one. The \(2521\) cycle consists instead of higher defects and mixed shift types, so it does not settle a hypothetical classification specifically of constant index-six cycles.

## A certified cycle consisting entirely of the minimum joint defect

The original 2521 example did not settle whether index-six joint misses could persist. They can. Take
\[
 P=495446061762091700421489841\equiv121\bmod840.
\]
There is a forced cycle \(31\to223\to307\to31\) with all shifts equal to the prime vertex (\(q=3\bmod4\)). The complete factorizations are
\[
\begin{aligned}
C_{31}&=223\cdot2^2\cdot138858201166505521418579,\\
C_{223}&=307\cdot2^2\cdot17\cdot41^2\cdot197\cdot17916581997005063,\\
C_{307}&=31\cdot19\cdot79\cdot101\cdot113\cdot233235248824502279.
\end{aligned}
\]
At each \(q\), the displayed successor is the **only** inert factor at \(P\), has valuation 1, and has class \(\pm1\) in the sixth-power quotient. The signed products of all other factors fill the sixth-power subgroup \(H\), whose sizes are \(5,37,51\) respectively. Their unions with the two successor cosets have sizes \(15,111,153\); the stabilizer is exactly \(H\) and both targets are absent.

This example was designed, not found by scanning all smaller primes. For a proposed triple, require that each successor be a quadratic nonresidue and cubic nonresidue modulo the source. Modulo each vertex \(q\), the congruence \(P\equiv-\text{predecessor}\) creates the incoming edge; require that the predecessor divided by four times the successor be a cube modulo \(q\), with the predecessor itself a noncube. This makes the cofactor of the successor lie in the sixth-power subgroup while leaving the Type I target nontrivial. The triple \(31,223,307\) meets these modular conditions. Force suitably chosen small sixth-power prime factors in the three cofactors by CRT until their signed products fill the subgroups. In the actual computation these were \(2^2\), \(17\cdot41^2\cdot197\), and \(19\cdot79\cdot101\cdot113\), producing the class \(P=292306993078475420491441\bmod343856774145148072917360\). At index 1440 of this class the leftover cofactor factors were the sixth powers displayed above. Search is not used for correctness: the separate pure-Python checker has recursive Lucas/Pocklington certificates for \(P\) and its large cofactor primes, exact signed-box enumeration, and checks the cycle.

The input \(P\) still has a direct actual split: the full ordinary modulus \(11\) with \(a=1,c=3,D=1,\ b=(3P+1)/11\) works and is a length-three HJ word. Thus this excludes the proposed inference from constant **minimum joint index-six defect** to a hit within its forced cycle. It does not claim a counterexample to the published Type-I-only cubic condition, nor to existence of a hit elsewhere.

### The same minimum joint defect can trap the least inert prime

A further certified choice makes \(31\) the **least** inert prime:
\[
 P'=79489536166549236911004604941601\equiv121\bmod840.
\]
Using the same three forced subgroup generators and choosing quadratic-residue classes for all smaller primes gives the CRT residue
\[
P'\equiv21428758758170416083484531921
\pmod{32797402974738368342930714160}.
\]
At index \(2423\) the complete factorizations are
\[
\begin{aligned}
 C'_{31}&=223\cdot2^4\cdot5569614361445434200602901131,\\
 C'_{223}&=307\cdot2^7\cdot17\cdot41^2\cdot197\cdot89829455120620958269,\\
 C'_{307}&=31\cdot19\cdot79\cdot101\cdot113\cdot37420343358490544545259.
\end{aligned}
\]
Thus starting at the least inert prime forces precisely the same three-cycle with exact joint index-six defects at all vertices. Every earlier prime has positive Legendre sign, and no alternate outgoing inert factor exists here. The second checker proves all primes and exact box statements as before. A genuine short rescue at the unrelated ordinary modulus 59 takes \(a=15,c=1,D=1,b=(P'+15)/59\), yielding \((15b,15P',P'b)\). The least-inert graph path therefore fails even at the smallest possible joint defect index, while the input itself has a short exact split.

### Cardinality alone cannot improve the trivial joint-hit threshold

At an inert prime shift \(q\equiv3\bmod4\), a joint miss excludes the three distinct unit residues \(-1,\tau,\tau^{-1}\) with \(\tau=-p^{-1}\). Indeed \(\tau\) lies on the square side, it is not \(1\) (otherwise automatic hit), and it cannot be \(-1\) or have order two. Hence \(|R_C|\le q-4\). This upper bound is attained by an actual hard prime, not just an abstract cyclic box: take
\[
p=220150834225519419110082628147267369\equiv529\bmod840,
\quad q=19,\quad C=(p+19)/4=91823^7.
\]
Here \(91823\) is prime and a generator mod 19. Its signed powers from exponent \(-7\) through \(7\) miss exactly \(\{4,5,18\}\), and the two targets are \(4,18\). The companion dense-box checker certifies all primalities and residue claims. It also checks an ordinary Type II witness at the numerically identical modulus \(19\) with \(a=5,c=D=1\) and \(b=(p+5)/19\): **ordinary modulus** and **fixed first-denominator shift** are different tests. A universal cardinality-only condition \(|R_C|\ge q-4\) cannot force joint success at that shift.

**What remains:** a pointwise rule must allow moves outside this single factor-edge recurrence, or show a stronger incidence across all shifts rather than only cycles. This does not prove that every prime has a short HJ witness or any particular Type I/II split.
