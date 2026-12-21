# Candidate three-quarter exception bound by two small coprime factors

**08:03 UTC, 16 December 2026. New analytic draft: not independently checked. Do not use as a headline until refereed and literature-compared.** This is a variant of `short-hj-conditional-sieve.md`. That note's short-HJ construction has conditional mass Θ(H²). Here a different Type II construction has a third free small variable and is *not* claimed to produce a length-three HJ word. It appears to give a stronger exception bound for Type II, not a pointwise proof.

**Proposed result.** Fix ε>0. For sufficiently small κ>0 put H=κ(log X)^(1/4) and B=floor(e^H). Uniformly for every reduced progression j mod m with m≤X^(1−ε), all but

    O_ε((X/m) exp(−c (log X)^(3/4)))

primes p≤X, p=1 mod4 (and p=j modm) admit a Type II solution with first denominator (p+b)/4, b≤B. The prime can equivalently be assumed p=1 mod8; the proof only uses p=1 mod4 here. The classical exponent was 2/3; the unrestricted 3/4 is already proved in [Trybushnyi v2](https://arxiv.org/pdf/2611.14167v2). The proposed extra scope is near-first Type II shifts, progression uniformity, and a different proof. No record or priority claim.

## 1. Isolate a prime in one of two small coprime factors

Let b≤B, b=3 mod4. Let a,d be odd positive integers with a,d<sqrt(b), gcd(a,d)=1, gcd(ad,b)=1, and let ell be a prime in (B³,B⁴]. For fixed ell, admit only tuples satisfying the **coefficient condition**

    ell = −d a^(-1) mod b.

For such a tuple, let the event in n be

    n = −b mod ell,        n = −b mod ad.                       (E)

The two congruences make sense because ell>B>ad. For n=1 mod4, K=(n+b)/4 is integral and ad ell|K. Put u=a ell, v=d and

    D=K/(uv),        c=(u+v)/b.

Both are positive integers. Then 4D u v=n+b and b c=u+v. The exact three denominators

    K,        n D u c,        n D v c

sum reciprocally to 4/n. Indeed their last two reciprocals sum to (u+v)/(n D u v c)=b/(n K). For n prime >B, n does not divide K; this is Type II. The latter denominators differ because u>v, and the smaller of them is still larger than K, since n c/u>n/b>1. Thus this is a near-first-denominator solution.

For fixed ell the union I_ell of the (E) events is **disjoint**. First, n≡−b mod ell determines b because b≤B<ell. Second, a,d are coprime and each is less than sqrt(b). If two eligible pairs for this b have d/a=d'/a' mod b, the integer d a'−d'a has absolute value less than b, so is zero; the reduced fractions then agree as pairs. Thus the coefficient condition has at most one eligible pair for fixed ell,b. This disjointness is essential twice: in the conditional mean and in the bounded CRT transfer.

We are not requiring ell to be the conventional Dahan/Vaughan witness modulus. It is a prime factor of u and of K, while the conventional witness can be large. The prime's occurrence here is in the first denominator's factorization.

## 2. Small state and mean bounds

Condition on the small CRT state P (all residues prime-power-wise modulo lcm(1,…,B)). For each ell the event involves its own independent residue, and rho_ell(P) is the number of b for which the eligible pair exists and ad|P+b. Its conditional probability is rho_ell(P)/ell. Define Λ(P)=Σ rho_ell(P)/ell over the prime range (omitting ell|m).

**Uniform upper bound O(H³).** For fixed b, only coprime pairs whose product k=ad<b divides P+b can contribute; at most τ(k) pairs per k. For b in a dyadic block (L,2L], expand 1/φ(b) as (1/b)Σ_{j|b}μ²(j)/φ(j). If gcd(k,b)=1 and j|b, then gcd(k,j)=1, and b≡−P modk, b≡0 modj have at most L/(kj)+1 solutions in the block. Thus

    Σ_{L<b≤2L} (1/φ(b)) Σ_{k<b,k|P+b,(k,b)=1} τ(k)
     ≪ Σ_{k≤2L} τ(k)/k · Σ_j μ²(j)/(j φ(j))
       +(1/L) Σ_{k≤2L} τ(k) · Σ_{j≤2L} 1/φ(j)
     ≪ log²(2L).

The two harmonic facts used are Σ τ(k)/k≪log², Σ τ(k)≪L log L, and Σ 1/φ(j)≪log L by elementary convolutions. Summing dyadic blocks gives O(H³). For each b and eligible pair the auxiliary ell's lie in a reduced class mod b, so by Brun–Titchmarsh and partial summation their Σ1/ell in (B³,B⁴] is O(1/φ(b)), uniformly in b≤B. This proves the upper bound for all small states, not only unit ones.

**Uniform lower bound Ω(H³) on unit states.** In each dyadic bin B^(1/2)≤L<b≤2L≤B restrict a,d≤U=floor(L^(1/4)), odd and coprime. For a unit P, any ad|P+b automatically gives gcd(ad,b)=1. The congruences b≡3 mod4 and b≡−P modad have ≥ L/(8ad) solutions in the bin for L large, since ad≤sqrt L. Write F_b for the number of eligible restricted pairs. Therefore

    Σ_{b in bin} F_b ≫ L Σ_{a,d≤U, odd, (a,d)=1} 1/(ad)
                    ≫ L (log L)².

For the last inequality, remove common odd-prime divisors by a union bound: their total weighted fraction is at most Σ_{prime l≥3}1/l² < 1/2 of the unrestricted odd harmonic product.

For the capped BV step the following rough second moment suffices. Since F_b ≤ Σ_{k≤U²,k|P+b} τ(k),

    Σ F_b² ≪ L Σ_{k,k'≤U²} τ(k)τ(k')/lcm(k,k')
               +(Σ_{k≤U²}τ(k))²
            ≪ L (log(2L))^8.

For the first sum factor gcd g, use τ(gi)≤τ(g)τ(i), sum over i,i' harmonically, and use τ(g)²≤τ4(g), Σ_{g≤U²}τ4(g)/g≪log⁴(2L). The second term is O(L log² L). At each b select at most H^9 of the eligible pairs **for analysis of the lower bound only**. The loss in the first moment is O(L (log L)^8/H^9)=O(L/H). The selected multiplicities therefore contribute ≫H² to Σ s_b/φ(b) in each of Θ(H) bins, hence ≫H³ total.

Ordinary BV on b≤B and ell in (B³,B⁴] gives the same aggregate log-weighted progression error O_A(H^(1−A)) as in §3 of the preceding note. Multiplying by the cap H^9 gives O_A(H^(10−A)), negligible with fixed A large. The main term from these distinct reduced classes gives Λ(P)≫H³. The cap is **not built into I_ell**, and must not be introduced there. Omitting ell|m loses at most B log m/(B³ log B)=o(1).

## 3. Transfer the exact CRT model, not a heuristic

Count all integers n≤X in the imposed reduced progression, majorizing prime failures. Let W count its prime divisors ≤B and V=Σ I_ell. Use exactly the two even Bonferroni majorants P_J0(W) P_J1(V) of the preceding note, now with J0,J1 fixed large multiples of H³. Conditional on P, the I_ell are independent as abstract CRT coordinates; their exact total mean lies between c H³ and C H³ on unit states, with the same upper bound for all states. The factorial tail is exp(−c' H³) uniformly by taking J1 large. On unit states the no-hit model probability is ≤exp(−c H³). On nonunit states the conditional big polynomial has mean ≤1+tiny, and the small polynomial's extra contribution is exp(−c'' H³), since W has independent prime-divisibility indicators, mean ≤1+log B, and even truncation. Thus the model expectation is exp(−Ω(H³)).

Each term of the expanded product picks at most J0 small primes and at most J1 large primes with single disjoint (a,d,b) events. Modulus consistency and the conditional residue probability in the given progression are exact by CRT; the count is X/m times that probability plus O(1). There are at most

    (J0+1) B^J0 · (J1+1) (B⁴ B³)^J1 = exp(O(H⁴))

terms. This includes the unit mask, and the combined small state modulus is never paid in the error. Choose κ so this error is ≤X^(ε/2) whereas X/m≥X^ε. The remaining count is O((X/m) exp(−c H³)). Primes below B or in the bounded geometry cutoff can be counted trivially; they are negligible for this scale. This finishes the candidate proof.

## Audit and scope

* The exact ordinary Type II criterion used is only uv | (n+b)/4 and b | u+v. It is standard and follows by the above displayed denominators, so no need to assume a classification theorem. Our chosen u=a ell and v=d make these two conditions an event with an unconditional coefficient condition in ell.
* Carefully check that a,d BOTH less than sqrt(b), and gcd(a,d)=1, are essential for the disjointness at fixed ell,b. In the lower mean a,d≤L^(1/4), so this is automatic. In the actual event either threshold may be used as specified.
* The only BV multiplicity is the cap H^9 in the analytical lower estimate. No large modulus m appears in BV. For actual term expansion it is the CRT with O(1) individual error, not an estimate for primes in arithmetic progressions, that handles m. See §5 of the two-variable note for the same progression calculation.
* Compare [Vaughan 1970](https://doi.org/10.1112/S0025579300002886), [Elsholtz–Tao](https://arxiv.org/pdf/1107.1010v6), and [Dahan arXiv:2608.24035v2](https://arxiv.org/pdf/2608.24035v2). The last paper's ceiling for a τ3-type single-prime **witness-modulus** sieve does not automatically apply to this construction, where the auxiliary prime divides K. For the known unrestricted 3/4 result and a different polymer-gas proof, see [Trybushnyi, arXiv:2611.14167v2](https://arxiv.org/pdf/2611.14167v2); comparison of the restricted guarantees and constants remains open.
* Even if this argument is right, it leaves a very large absolute set of exceptions. It does not prove that each prime has a solution, and it cannot be turned into that statement by changing the words “almost all.”

## Two consequences if the draft passes independent review

1. **Fixed numerator K0≥4.** Replace b≡3 mod4 by b≡−r mod K0 on the chosen reduced input class n≡r mod K0. Require a,d coprime to 2 K0 and use the same auxiliary ell>B>K0, then the first denominator is A=(n+b)/K0 with u v|A and b|u+v. The construction yields K0/n as above. For fixed K0, use the finitely many reduced classes r and absorb K0 in the constants. The first-moment lower count is now L/(2 K0 ad) on each dyadic bin for large L; harmonic sums restricted to units of fixed 2K0 still give Ω_{K0}(log²L), and coprimality of the pair costs at most the same union-bound fraction over primes outside 2K0. The upper estimates only get easier. Combine the input progressions using lcm(m,K0), using ε/2 in the exponent range for large X. No uniform-in-K0 claim is made.
2. **From prime exceptions to all integer exceptions.** If an integer n is not representable, all its prime divisors belong to the exceptional prime set E (a representation of K0/p scales to K0/n). Add the finitely many primes dividing K0 to E if necessary. If π_E(t) ≪ t exp(−c log(t)^α) with α=3/4, then for s=1−(c/2)(log X)^(α−1), every p≤X satisfies p^(1−s) ≤ exp((c/2) log(p)^α). By partial summation, Σ_{p∈E} p^(-1) exp((c/2) log(p)^α) converges. Thus the usual product bound on integers with prime factors in E is

       ≤ X^s ∏_{p≤X,p∈E}(1−p^(−s))^(−1)
       ≪ X exp(−(c/2)(log X)^α).

   The finite product is uniformly bounded using the convergent sum and s≥1/2. In particular no assumption that every small prime has been solved is needed. This recovers the known 3/4 exponent for fixed K0, rather than improving it; Trybushnyi's uniform statement and explicit constants are stronger in that aspect.

The optional `conditional-sieve-three-quarter-check.py` compares exact conditional/expanded CRT expectations at five small progressions and substitutes five integer witnesses (three with a nontrivial small pair). It checks bookkeeping, not BV or the asymptotic theorem.
