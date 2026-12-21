# Analytic candidate only: simultaneous avoidance via low-order prime marginals

**Status: research draft, NOT independently verified.** This is an attempted unconditional lower bound on two search parameters. No claim of novelty, peer review, GRH-level improvement in exponent, or resolution of Erdős–Straus. Before relying on it, audit the precise dependency versions and the probability transfer in §§4–6. In particular, ordinary absolute errors in progressions or merely approximate independence of bits would not by themselves justify the argument.

## Proposed statement

Fix 0<α<1/28. Put T=log X, H=T^α and B=exp(H). For all sufficiently large X, the candidate conclusion is that at least

    X exp(−O_α(√log X))

primes p in (X/2,X] satisfy p=1 mod 840 and have neither of the following witnesses with R≤B:

* Ordinary: R=4a t D−1 and R | p t+a.
* Mixed: R=4mD, f g=R D+1 and p=−f mod R.

All displayed witness parameters are positive integers. The ordinary witness gives the type II denominators D a b, p D t a, p D t b with b=(p t+a)/R. The mixed witness gives the type I denominators m A B', m D A, p m D B' with A=(p+f)/R, B'=(p g+1)/R. The claim excludes small R, **not** larger witnesses, not all decompositions, and not algorithms that measure cost differently. It does not assert that any given p is a counterexample. It does not include the optional arbitrary finite-menu conclusion of the separate near-square-log draft.

## Exact external inputs

* [Elsholtz–Tao, arXiv:1107.1010v6, Proposition 1.4](https://arxiv.org/pdf/1107.1010v6), [journal DOI](https://doi.org/10.1017/S1446788712000468). For U,V≥1 and 1≤k≤C(UV)^C one has Σ_{i≤U,j≤V} τ(k i j²+1) ≪_C UV log(2U+2V) log(1+k). Only the absolute polynomial range k≤4(UV)² is needed.
* [Thorner–Zaman, arXiv:2108.10878v2, p. 1, Theorem 1.1 and p. 2, (1.2)](https://arxiv.org/pdf/2108.10878v2), [journal DOI](https://doi.org/10.1007/s00209-023-03414-3). We use their relative estimate including the exceptional-real-zero factor, their recorded McCurley region and their lower bound for the exceptional-zero distance with exponent 1/2. The preprint's exact formulation is the input here.
* [Razborov, ECCC TR08-081, 11 September 2008, Theorem 1, p. 2](https://eccc.weizmann.ac.il/report/2008/081/download/), proving the theorem of [Bazzi](https://doi.org/10.1137/070691954). A disjunction of M conjunctions of bit literals has expectation under **exactly k-wise independent unbiased bits** differing from its uniform expectation by at most M^O(1) exp(−Ω(√k)). We use the dependence on the term count and error, not only the polynomial-size constant-error corollary.

We also use elementary divisor estimates, n/φ(n) ≪ log log(3n) (Mertens), CRT, and finite Fourier orthogonality. The local-lemma argument and reduction to uniform bits are detailed below. For comparison [Murakami's Dec 9 preprint](https://hexagonmath.org/pdf/2612.00878v1) obtains a substantially larger exponent, below 1/4, for the ordinary witness **under Dirichlet GRH**. Compare also [Dahan §9](https://arxiv.org/abs/2611.08717). We have not certified a priority comparison. The present draft does not invoke the local high-level classification, determinant bounds or unproved conjectures.

## 1. Cylinder events and the initial mass

Use one coordinate for each prime ℓ≤B, with alphabet the units mod Q_ℓ=ℓ^floor(H/log ℓ). Each coordinate modulus is ≤B. Start with the product of uniform distributions on these finite alphabets. Each witness tuple forbids a single **reduced** residue ρ mod R:

    ordinary ρ=−a/t,     mixed ρ=−f.

Both residues are nonsquare in the sense that they are not squares of units modulo R. For the odd ordinary modulus R=3 mod 4, Jacobi reciprocity gives (a/R)=(t/R)=1 since R=−1 mod 4at (including the factor 2 if present), so (ρ/R)=−1. For the mixed modulus suppose −f were a square mod 4mD. Then f=3 mod 4, and reciprocity gives (m/f)=1: for each odd prime dividing m use that −f is square there, and if 2|m then f=7 mod 8. But 4mD²=−1 mod f gives (−m/f)=1, a contradiction. Thus if all coordinates of a forbidden event have been fixed to unit squares, it is impossible.

Retain repetitions of events, which only enlarge weighted sums. An event on the product space prescribes the indicated residues modulo each ℓ^j exactly dividing R. These are cylinder conditions on a coordinate (possibly a proper initial segment of its prime-power digits). Its probability is 1/φ(R), and it uses ω(R) distinct coordinates. Once some coordinates are fixed, discard incompatible events and erase the matched conditions in the others. At any stage define

    W=2+1/H,      Ψ=Σ_E W^|supp E| Pr(E),

where probability refers to the uniform product on coordinates not fixed. Initially we claim

    Ψ ≪ H^(13/2) log(2H).                                         (1)

Indeed W^ω(R) ≪ 2^ω(R) since ω(R)≤H/log 2. The φ factor costs O(log(2H)) relative to using 1/R. For the ordinary tuples put n=(R+1)/4. Their multiplicity is τ_3(n). On a dyadic range n comparable to Z, Cauchy–Schwarz gives

    Σ 2^ω(4n−1) τ_3(n)
     ≤ (Σ τ_4(4n−1))^(1/2) (Σ τ_9(n))^(1/2)
     ≪ Z log(2Z)^(11/2).

Here τ_j counts ordered products of j integers. The inequalities are 4^ω(n)≤τ_4(n), τ_3(n)²≤τ_9(n), and Σ_{n≤Z} τ_j(n) ≪ Z log(2Z)^(j−1). For the second inequality at a prime power, pairs of decompositions of its exponent into three nonnegative parts are margins of nonnegative integer 3×3 matrices; each pair is realizable and distinct pairs have disjoint matrices. Summing dyadic ranges with weight 1/R gives H^(13/2) before the φ loss.

For mixed tuples, for each m,D there are τ(4mD²+1) choices of f. Also 2^ω(4mD)≤2τ(m)τ(D). For m≤U,D≤V use the divisor symmetry bound τ(m)≤2Σ_{i|m,i≤√U}1 and similarly for D. The sum of τ(m)τ(D)τ(4mD²+1) in this box is at most

    4 Σ_{i≤√U,j≤√V} Σ_{u≤U/i,v≤V/j} τ(4 i j² u v²+1)
      ≪ U V H^4.

The inner bound is the stated input with coefficient 4ij² ≤4UV≤4[(U/i)(V/j)]², and the two harmonic sums each cost O(H). If one box side is 1 it may be increased to 2 at constant cost. Summing over O(H²) dyadic boxes with weight 1/(4mD) gives O(H^6) before the φ loss. This proves (1). There are at most B^O(1) events in total, also by trivial counting.

## 2. Budget and order of operations

Choose γ>0 so small that (14+3γ)α<1/2. Define

    V_0=H^(13/2+γ),   k=ceil(H^(13+3γ)),   J=ceil(H^(9+2γ)),
    U_0=B^(2(k+J+4)).

In particular Ψ initially is o(V_0), log U_0=O(H^(14+3γ))=o(√T), and √k dominates V_0. The letter k now denotes the independence order, not the divisor-sum coefficient used above.

We specify the order to avoid a dependence of the prime distribution on a later arbitrary choice of coordinates.

1. Look for a very close exceptional zero, defined as a real Dirichlet zero β≥1−1/(13 log(3U_0)) of a character on any product of at most k+J+4 distinct coordinate moduli Q_ℓ. The trivial empty product may be ignored. If one exists, select **all** coordinates in one such product as forced coordinates. If not, select none. This selection uses no forbidden digits or random samples.
2. Fix the four prime coordinates 2,3,5,7 and the selected forced coordinates to suitable square digits as below. Then fix at most J additional heavy coordinates. The product M of all fixed moduli is the base modulus. Let a_0 be its fixed CRT residue.
3. Only then apply the prime number theorem to M and to M times arbitrary products of at most k other coordinate moduli. The count of their prime factors is at most 2(k+J+4), so all are ≤U_0. In the no-zero case no extra forced coordinates were selected and at most k+J+4 factors occur.

No computational search for exceptional zeros is required: this is a case split for an existence argument.

## 3. Square conditioning and a product-space lower bound

First fix 2,3,5,7 to square coordinates ensuring 1 mod 840. At 2 average over the class 1 mod 8, all of whose odd lifts are squares modulo the relevant power of 2. At the other three primes use 1 mod ℓ, whose lifts are unit squares by elementary lifting. The index in the unit group is bounded absolutely at each of these four primes. By averaging we can select the digits successively so that Ψ increases by at most a fixed factor overall. Thus still Ψ=o(V_0).

At any further odd prime coordinate, if we choose a uniform unit square, a prescribed residue condition at that coordinate has probability at most twice its previous probability under the uniform unit distribution. This also holds for projection to a lower power because one may simply condition the full coordinate on its index-two square subgroup. For any event touching that coordinate its contribution to the **new** potential therefore has expected size ≤2/W times the old contribution: the support loses one factor W. Incompatible events drop out; an event whose final coordinate is being fixed cannot become certainly true, by the nonsquare check in §1. Other contributions are unchanged. Hence some square choice reduces Ψ by at least

    (1−2/W) Σ_{E touching ℓ} W^|supp E| Pr(E).                   (2)

Use such choices for all remaining forced coordinates. The potential stays o(V_0) regardless of how many were forced.

Set w=ceil(H/log 2). While some free coordinate has load Σ_{E touching ℓ} Pr(E)>1/(8w), fix it by (2). The decrease is ≫H^(−2), so fewer than J additional coordinates suffice since V_0 H²=o(J). At the end every surviving event has at least one free coordinate, and the sum of the probabilities of events sharing a coordinate with any given event is at most 1/8, since no event uses more than w coordinates.

For the remaining product-uniform law U, let p_E=Pr_U(E), x_E=2p_E. Then x_E≤1/4 and, over the other events sharing a coordinate with E,

    x_E ∏_{F~E}(1−x_F) ≥ x_E (1−Σ_{F~E} x_F) ≥ p_E.

Thus the probability of avoiding every event is at least ∏(1−x_E)≥exp(−4Σ p_E)≥exp(−o(V_0)). For completeness, induct on the size of a set A of other excluded events to get Pr(E | avoiding A)≤x_E. First condition on the non-neighbors, whose joint avoidance is independent of E. Then divide by the conditional probability of avoiding the neighbors in A, bounded below by their product of (1−x_F) by the chain rule and the smaller-set induction. This induction also proves positivity of the conditioning events via the same chain rule. Finally multiply the conditional avoidance bounds. This step uses genuine product independence **only** for U.

## 4. Relative prime marginals with the same exceptional factor

All fixed coordinates are squares, so a_0 is a unit square modulo M. Consider any modulus Q formed from M and at most k free coordinate moduli, and any reduced residue a= a_0 mod M. Uniformly the proposed estimate is

    Σ_{X/2<p≤X, p=a mod Q} log p
      = [Λ X/(2φ(Q))] (1+O(exp(−c√T))),                         (3)
    exp(−O(log U_0)) ≤ Λ ≤ 1,

where Λ is common to every such Q,a.

If §2 captured a zero β, the associated real character on the selected product induces a character mod Q with the same zero: only Euler factors nonzero near β are added. The threshold lies inside the region for Q described just before Theorem 1.1 of Thorner–Zaman, and by uniqueness this is the exceptional character there. The character value at a is 1, since its original modulus divides M and a_0 is a unit square there. In this case use

    Λ=(2/X) ∫_{X/2}^X (1−t^(β−1)) dt.

By (1.2) in that source with exponent 1/2, 1−β≫U_0^(−1/2), hence Λ≫min(1,(1−β) log(X/2))≥exp(−O(log U_0)). If no such zero was captured, the search covered every Q now used; any exceptional zero in the source's formula satisfies 1−β≥1/(13 log(3U_0)). Then its effect on the factor is O(exp(−c√T)) since log U_0=o(√T). Use Λ=1.

In both cases apply the cited Theorem 1.1 with x=X, h=X/2 and its ε=1/100. The corrected main term is at least X exp(−O(log U_0))=X^(1−o(1)), larger than X^(32/37+1/100). Its exponential error denominator is O(log Q + 1 + T^(2/5)(log T)^(1/5))=O(√T). The error is **relative** to the corrected main term, so (3) follows even if Λ is very small.

Let ν be the distribution of the free residue coordinates under primes in the base progression in (X/2,X], giving p weight log p and normalizing the total to one. For large X these primes exceed B and hence occupy unit classes. Divide (3) by its instance with Q=M. On every choice of at most k free coordinates, every value tuple has relative probability

    ν_J(x_J)/U_J(x_J) = 1+O(exp(−c√T)).                          (4)

This is a relative bound on each small marginal, not a total-variation bound on the full distribution.

## 5. Correct the modular law before turning it into bits

Identify each free alphabet with a cyclic group of size N_ℓ=φ(Q_ℓ) just by assigning ranks; multiplicative cyclicity is not needed. Choose the ranks in increasing lexicographic order of the base-ℓ digits, **least significant digit first**. Thus a condition modulo ℓ^j is a single contiguous rank interval. Take the product group and Fourier-expand the density g=dν/dU. A nontrivial character χ supported on at most k coordinates has coefficient

    |E_U[g conjugate(χ)]| = |E_ν conjugate(χ)| ≪ exp(−c√T)

by (4) and orthogonality. There are at most (2B)^(2k+2) such characters (≤B coordinates, each of size ≤B). Let P be their partial Fourier sum, **excluding the constant**. It is real because the set is closed under conjugation. Its uniform norm is bounded by

    Δ = O(exp(−c√T + O(k H))) ≤ exp(−c'√T),

since k H=o(√T). Take any such positive upper bound Δ and form

    g'=(g−P+Δ)/(1+Δ).

This is nonnegative, has integral 1 and has all the indicated nonconstant coefficients zero. Consequently its law ν' has exactly uniform product marginals on ≤k coordinates, by Fourier inversion on each subproduct. Moreover

    ∫ |g'−g| dU ≤ (∫|P|dU + Δ + Δ∫g dU)/(1+Δ) ≤ 3Δ.

Thus any event differs in probability by at most 3Δ under ν and ν'. This operation is only a comparison of measures. It need not retain support on actual primes and is used solely after the error is bounded. If the number of free coordinates is ≤k, (4) itself transfers the entire product estimate directly, so the remaining argument may assume there are more than k.

## 6. Exact independent bits, approximation of the event, and conclusion

The coordinate alphabet sizes are generally not powers of two. Do **not** encode a uniform modular coordinate by the binary expansion of its rank and assume the bits are unbiased. Instead, for each rank x_ℓ in {0,…,N_ℓ−1}, add an independent real U_ℓ uniform on [0,1) and set

    y_ℓ=(x_ℓ+U_ℓ)/N_ℓ.

Under ν', any at most k of these real variables are independent uniform reals. Under U they are fully independent. Take the first t=ceil(10V_0) binary digits of each. (The choice at dyadic endpoints is immaterial.) Under ν' these bits are exactly k-wise independent and unbiased, since any k bits occur in at most k blocks. Under U they are uniform.

Replace y_ℓ by its t-bit downward truncation y'_ℓ and decode the rank by floor(N_ℓ y'_ℓ). A wrong decoding requires y_ℓ to lie within 2^(−t) of a boundary j/N_ℓ. Under either law, by the one-coordinate marginals and a union bound, the total mismatch probability is ≤2 B² 2^(−t)=o(exp(−V_0)).

An interval of decoded ranks corresponds to an interval of consecutive t-bit strings when read as integers. Every such interval is a disjoint union of at most 2t+1 dyadic prefix blocks, by the usual binary interval subdivision; every block is a conjunction of bit literals. Therefore a remaining event, which prescribes one rank interval on each of at most w coordinates, is an OR of at most (2t+1)^w conjunctions. The union of all events has a DNF of term count

    M_D ≤ B^O(1) (2t+1)^w,       log(2M_D)=O(H log(2H)).

A zero-event case is trivial. Apply Razborov's Theorem 1 to that DNF under the two bit laws. The bias is at most

    M_D^O(1) exp(−Ω(√k)) = o(exp(−V_0)),

because √k grows as H^(13/2+3γ/2), whereas V_0=H^(13/2+γ). Taking complements, including the two decoding errors and going back from ν' to ν, the avoidance probability under ν is at least

    exp(−o(V_0)) − o(exp(−V_0)) − 3Δ ≥ exp(−V_0)

for sufficiently large X. In particular this comparison is additive only after the errors have been made smaller than the small product-space survival bound.

Finally the total base logarithmic weight is ≥X exp(−O(log U_0)) by (3) at M. Divide the surviving weight by log X to pass from weighted primes to a count. Since log U_0 and V_0 are o(√T), this gives the proposed X exp(−O_α(√T)) lower bound.

## Where to try to break this proof

1. **Most fragile transfer:** (4) is not full independence. The number of corrected characters is exponential in kH. The argument needs the *relative* version of the Thorner–Zaman estimate, a common Λ under every extension, and kH=o(√T), all at once. Check the thresholds, the handling of imprimitive characters, and the use of a square fixed digit at *every* prime-power coordinate of a captured conductor. An absolute main-term error ignoring Λ does not suffice. The correction would also be invalid if g−P alone were used as a probability density; the added Δ and normalization are essential.
2. **Order of conditioning:** the heavy-coordinate choices happen only after fixing every coordinate of one possible very-close modulus. The no-zero case is tested on all products of at most k+J+4 coordinates, not merely the initial 840 progression. Check that J allows all later choices and that no all-fixed forbidden event can occur at 2 or an odd prime.
3. **DNF interface:** the k-wise bit assertion is made only after Fourier correction and independent randomization inside rank cells. Direct use of a near-uniform modular law as a bit law is not justified. Check the term count with prime-power rank ordering and the absolute constants in the cited bias bound.
4. **Multiplicity and scope:** audit both weighted divisor sums, in particular the uniform range of Proposition 1.4 after extracting two small divisors. The conclusion is only about the two named positive-parameter witnesses. It is not the all-menu statement of the other draft.
5. **What finite checks can and cannot show:** exact small examples can verify the square obstruction, potential bookkeeping, Fourier positivity and interval decoder. They cannot establish uniform prime estimates, asymptotic independence, an effective numerical cutoff, or originality.

## Finite audit and overlap notes

The companion Python checker uses only the standard library. Through R=1600 it checks 9,193 ordinary and 12,214 mixed tuples for the square obstruction. Its small greedy demonstrations use the rational proxy W=2+1/w (rather than 2+1/H); the same averaging algebra applies. At B=120 all 665 events are eliminated. At B=240, 37 coordinates are fixed, and 3 of 1,740 events remain; direct counting gives survival 69/70, above the local-lemma product bound. In a 480-point exact-rational model, subtracting the supported nonconstant terms alone produces a negative density −43/5000, whereas the corrected density has minimum 6/1687 and exactly uniform two-coordinate marginals. The decoder check covers 1,237 intervals. These checks do not establish the asymptotic result.

For additional overlap, [Murakami, quarter-barrier companion v0.7.1, source](https://github.com/planicrand/erdos-straus-depth-lean/blob/main/preprint/quarter-barrier-v0.7.1.tex) uses Thorner–Zaman and Landau–Page for an unconditional auxiliary prime-count estimate and develops considerably stronger CRT-density and approximation bounds in the ordinary Type II setting. Its logical-dependencies paragraph distinguishes that input from its GRH-conditional transfer to counts of avoiding primes. Neither bounded independence nor use of this PNT is claimed to be new. No theorem about a best possible exponent is proposed here.
