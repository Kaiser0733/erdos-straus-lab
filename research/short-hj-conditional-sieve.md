# Candidate conditional CRT sieve for a small first shift and a short HJ word

**16 December 2026. Proof draft for independent audit; not a pointwise result or priority claim.** The exponent in the exception bound is the same 2/3 as [Vaughan's general theorem](https://doi.org/10.1112/S0025579300002886), not a claimed improvement on that theorem. The intended extra scope is a specific short-HJ subfamily, a quantitative bound on its first shift, and a conditional estimate inside progressions. The proof below uses unconditional standard analytic inputs.

## Statement

Fix ε>0. There are κ,c>0 such that for X sufficiently large, any reduced progression j mod m with m≤X^(1−ε) has at most

    O_ε((X/m) exp(−c (log X)^(2/3)))

primes p≤X, p=1 mod 8, p=j mod m that **lack** a short negative HJ word of the following special form. Put H=κ(log X)^(1/3), B=floor(e^H). There are odd integers 1≤a<b≤B, b=3 mod 4, and a prime ell in (B³,B⁴] such that with x=4a ell, z=b we have

    p = x y z − x − z,       y≥2 integral.

Because x is divisible by 4, this is an inert length-three word. It gives a Type II solution with first denominator **(p+b)/4**, a shift at most B above p in the numerator. For prime p large compared with B^6, that denominator is the smallest of the three. The other two are p a ell y and p a ell y (b y−1). The same bound holds for B-rough integers in the progression with p=1 mod 8 (as a statement about Jacobi sign); the definitions below use n as the sieve variable.

This does not say anything pointwise about a prime in the exceptional set, and no finite source bound is asserted uniformly in all primes.

## 1. A set of disjoint large-prime cylinder events

For ell in (Y,Z]=(B³,B⁴], and a,b as above with gcd(a,b)=1, use the joint event

    n = −b mod ell,
    n = −b mod a,
    n = −4a ell mod b.                                        (E)

For fixed ell these events are disjoint as (a,b) vary. The first congruence determines b because b<ell. The last then determines a because gcd(4 ell,b)=1 and 1≤a<b. Let I_ell be their union indicator, and V=Σ I_ell over the prime range. From (E), x=4a ell divides n+b (since n+b=0 mod4 and a,ell odd and coprime), and b divides n+x. The endpoints are coprime. Therefore y=(n+x+b)/(x b) is integral; it is ≥2 as soon as n>8 B² Z. This suffices by the elementary short-HJ result. Directly, put D=a ell, q'=b y−1, so n+b=4D q': the displayed denominators are Dq', nDy, nDyq', all positive and distinct. Their unit fractions sum to 4/n. Since q'=(n+b)/(4D)<n for n large, Dq' is the smallest.

For the analytic count, the **small state** S consists of all residues modulo prime powers dividing lcm(1,…,B). It is an abstract finite CRT state; its combined modulus is never used in an error bound. Take S eventually uniform subject to the imposed progression, and each large ell residue uniform and independent except omit ell|m. The same construction works for any fixed small state S, represented symbolically by an integer P modulo that lcm.

Conditional on S, the event I_ell has probability rho_ell(S)/ell, with rho_ell(S) equal to the number of b=3 mod4, b≤B for which some eligible odd a<b, gcd(a,b)=1, a|P+b satisfies

    ell = −P/(4a) mod b.                                      (3)

If gcd(P,b)>1, no prime ell>B can be in that class. When gcd(P,b)=1 these are distinct reduced classes as the eligible a's vary. Thus for each S the I_ell's are independent Bernoulli variables. The proof hinges on the uniform bounds

    Λ(S)=Σ rho_ell(S)/ell  ≪ H² for every S,
    Λ(S) ≫ H² for every *unit* S.                              (4)

A unit S means gcd(P,product of primes ≤B)=1. No coprimality of P to ell is needed in the product model.

## 2. Uniform upper bound in every small state

Write A_b(P) for the count of eligible a<b (odd, with a|P+b and gcd(a,b)=1). For a dyadic block L<b≤2L, use

    1/φ(b) = (1/b) Σ_{d|b} μ²(d)/φ(d).

The number of b in the block with a|P+b and d|b is ≤L/(ad)+1 whenever gcd(a,d)=1, which is necessary for gcd(a,b)=1. Dropping the other restrictions and truncating both a,d at 2L gives

    Σ_{L<b≤2L} A_b(P)/φ(b)
     ≤ (1/L) Σ_{a,d≤2L} (μ²(d)/φ(d)) (L/(ad)+1)
     ≪ log(2L).

Here Σ μ²(d)/(d φ(d)) converges by its Euler product, and Σ_{d≤u}1/φ(d)≪log(2u) follows from the same identity. Thus the total through B is O(H²), uniformly in P.

For a reduced class k mod b≤B, [Brun–Titchmarsh as in Montgomery–Vaughan](https://doi.org/10.1112/S0025579300004708) gives π(v;b,k) ≪ v/[φ(b)log(v/b)] for v>b. Partial summation on Y<v≤Z yields Σ_{Y<ell≤Z,ell=k modb}1/ell≪1/φ(b): log(v/b) is comparable to log v there, and log(log Z/log Y)=O(1). Summing over the distinct classes (3) gives the first half of (4). Omitting ell|m only lowers this expectation.

## 3. Uniform lower bound in every unit state

Use a dyadic L<b≤2L with B^(1/2)≤L≤B/2. Restrict to odd a≤L^(1/4). Because P is a unit on all small primes, a|P+b implies gcd(a,b)=1. For each such a the two constraints b=3 mod4 and a|P+b select one class mod4a, hence at least L/(8a) choices of b for L large. Let F_b count these small eligible a for a b=3 mod4. Then

    Σ F_b ≫ L log L.
    Σ F_b² ≪ Σ_{a,a'≤L^(1/4)} (L/lcm(a,a')+1)
            ≪ L (log(2L))³.

For the second estimate use gcd decomposition, since Σ_{a,a'≤U}1/lcm(a,a')≪(log(2U))³; the +1 error is O(L^(1/2)). At each b choose a subset of min(F_b,floor(H³)) eligible a's. The total loss is at most Σ F_b²/floor(H³) ≪ L. Thus the selected multiplicities s_b satisfy

    Σ_{L<b≤2L} s_b/φ(b) ≫ H
    and Σ_b s_b/φ(b) ≫ H² across the chosen blocks.            (5)

The cap per b is used **only for this lower estimate**, not in the actual event definition and not in the CRT count. Hence no long dependency is introduced by this selection.

Use the [Bombieri–Vinogradov theorem](https://doi.org/10.1112/S0025579300005313) in its standard form Σ_{b≤B} max_{(k,b)=1}|ψ(v;b,k)−v/φ(b)|≪_A v log^(−A) v when B≤v^(1/2)/log^(C(A))v. For v≥B³ that range holds. Replacing ψ by θ costs O(B sqrt(v) log²v), which is negligible since B≤v^(1/3). Partial summation therefore gives

    Σ_{b≤B} max_k | Σ_{Y<ell≤Z,ell=k mod b} (log ell)/ell
                  − log(Z/Y)/φ(b)| ≪_A H^(1−A).

The multiplicity cap H³ makes the total error across selected classes O_A(H^(4−A)). Since log(Z/Y)=log B and 1/ell≥(log ell)/(ell log Z), (5) gives Λ(S)≫H². Removing ell|m loses at most B Σ_{ell|m,ell>Y}1/ell ≤ B log m/(Y log Y)=o(1). This establishes (4) uniform in all eligible progressions.

## 4. Count integers by two Bonferroni polynomials

Let W be the number of distinct prime divisors of n with size at most B, and for even J use

    P_J(w)=Σ_{0≤i≤J} (−1)^i binom(w,i).

For nonnegative integer w this is nonnegative and majorizes 1_{w=0}; also P_J(0)=1. Let J0,J1 be even, each Θ(H²) with large fixed constants, chosen so that J1≥10 times the upper bound in (4) and J0≥10 times Σ_{l≤B}1/l. A prime p>B with no event has W=V=0, so we can upper-bound the counted primes by the sum of P_{J0}(W) P_{J1}(V) over *all* integers n≤X in the specified progression (even dropping n=1 mod8). This product is nonnegative pointwise.

Expand the two polynomials. A term picks at most J0 distinct small primes with l|n, and at most J1 distinct large primes; expand each selected I_ell using the disjoint events (E). The whole term is either incompatible or a single CRT residue class. Conditional on the imposed fixed progression n=j mod m, its count is exactly X/m times its probability in the product CRT model (small state uniform on the compatible states, remaining ell residues independent), plus O(1). Distinct ell dividing m have already been omitted. The number of expanded terms is at most

    (J0+1) B^J0 · (J1+1) (Z B²)^J1 = exp(O(H³)).

Thus the actual sum equals X/m times the model expectation, with error exp(O(H³)). The complete small CRT modulus lcm(1,…,B) does not occur in this error; only the finite product intersections are expanded.

For a sum T of independent Bernoulli indicators of mean λ, the alternating expansion and elementary symmetric functions give, for even J,

    E P_J(T) ≤ Pr(T=0)+Σ_{i>J} λ^i/i!.

Conditional on S this applies to V. The first term is ≤exp(−Λ(S)), and the second ≤exp(−c_1 H²) uniformly, by i!≥(i/e)^i and the choice of J1. Hence E[P_{J1}(V)|S] ≤exp(−c_2 H²) if S is a unit, and ≤1+exp(−c_1 H²) at every S.

Within the product model W consists of independent divisibility indicators for the small primes; if a prime divides m then its indicator is fixed 0 since gcd(j,m)=1. Its mean is at most Σ_{l≤B}1/l ≤1+log B. Because S is a unit exactly when W=0,

    E[P_{J0}(W); W>0]
      = E P_{J0}(W)−Pr(W=0) ≤Σ_{i>J0}(1+log B)^i/i!
      ≤exp(−c_3 H²).

On unit states P_{J0}(W)=1. Combining the two conditional bounds proves that the product expectation is ≪exp(−c_4 H²) without demanding that integer samples globally have a fixed small CRT state.

Finally choose κ>0 sufficiently small depending on ε, so exp(O(H³))≤X^(ε/2) on our scale. Because X/m≥X^ε, this is negligible compared with (X/m) exp(−c_4 H²). Integers n≤8B²Z omitted when certifying y≥2 add at most 8B²Z/m+1, likewise negligible. This proves the proposed bound with c=c_4 κ².

## Audit targets and literature scope

* Verify the first moment lower bound is used on the *capped analytical subset only*. A cap on permitted a inside (E) would depend on the other residues of S and invalidate the simple CRT term count.
* Audit the exact disjointness for fixed ell, the conditional *upper* bound at nonunit S, and the use of the even Bonferroni polynomial for small divisors before taking the CRT expectation. Dropping the nonunit terms without that polynomial would not justify a prime-only count.
* The incomplete class count for a tuple has O(1) error regardless of the modulus. The argument controls the **number of tuple terms**, not the size of the complete state modulus.
* The present proof uses only standard unconditional Bombieri–Vinogradov and Brun–Titchmarsh. It does not appeal to a probabilistic independence model for arithmetic primes beyond an exact model for the bounded intersection counts. Compare [Ventas's ceiling-CF heuristic](https://arxiv.org/pdf/2605.04551v3) for a different mixed subfamily. For work on fixed first shifts compare [Alderliefste, arXiv-style preprint v2](https://hexagonmath.org/pdf/2612.00589v2). Vaughan's unrestricted exception bound is classical; the note does not certify priority for this restriction.

## 5. Audit of the progression range and all summed errors

For a reduced starting progression n≡j mod m, the proof does **not** apply a prime number theorem, sieve level, or distribution statement to n in that progression. It counts **all integers** there and uses a unit majorant to bound primes. Here is the precise term comparison.

For one expanded term let R be the lcm of its selected small prime moduli and its event moduli a_i b_i ell_i. Class consistency is the same in the finite CRT model and in integers. If the term collapses to n≡c mod R, it is impossible when c≠j mod gcd(m,R). Otherwise its model probability conditional on n≡j mod m is gcd(m,R)/R, and its exact count on 1≤n≤X is

    X/lcm(m,R)+O(1)
      = (X/m) gcd(m,R)/R + O(1).

The constant in O(1) is absolute even when lcm(m,R)>X. The abstract small state only specifies a framework for this probability; it brings no factor of lcm(1,…,B) into the error. For primes ell in (Y,Z] with ell|m we omit the event entirely. There are at most log(m)/log(Y) of them and each omitted probability is at most B/Y, so the loss in Λ is O(log(X)/(B² log B))=o(1) on the stated scale. Small-prime divisibility indicators at prime factors of m are forced to zero since gcd(j,m)=1; the remaining small divisibility indicators are independent. Thus the product CRT model has exactly the conditional structure asserted.

For even J0,J1 between fixed multiples of H² (the larger multiples selected from the uniform upper bound on Λ), the number of expanded terms, **including the unit mask**, is ≤(J0+1)B^J0 (J1+1)(Z B²)^J1. For some absolute C_* it is ≤exp(C_* H³) for H large. Consequently choose κ with C_* κ³≤ε/2. The error summed over all terms is ≤X^(ε/2), which is o((X/m)e^(−c_4 H²)) for m≤X^(1−ε). No smaller range for m is needed here. The cutoff integers below 8B²Z contribute O(B^6/m+1), also negligible in the entire range.

The only analytic distribution input, ordinary BV at moduli b≤B, is applied to the **auxiliary** primes ell in (Y,Z], Y=B³. It is never asked to handle m or m b. For every v in this interval, B≤v^(1/3) lies strictly below the asserted sqrt(v)/log^C(v) range. The sum of the prime-power removals in replacing ψ by θ is O(B sqrt(v) log²(v))≤O(v^(5/6) log²(v)), negligible for any fixed logarithmic saving. Partial summation from Y to Z uses the sum of maxima over reduced classes, hence uniform in the fixed small state P. The lower estimate uses at most H³ residue classes per b **only when evaluating Λ**; thus ordinary BV's total O_A(H^(1−A)) error becomes O_A(H^(4−A)), and there is no extra moduli multiplicity or condition on m in this use. Brun–Titchmarsh similarly has modulus b≤B only. This is why the progression range is a CRT term-count issue rather than an extra distribution hypothesis.

The same argument actually works for (log X)^(1/2)≤B≤exp(κ(log X)^(1/3)), with the exponent c(log B)² in the bound. The lower endpoint keeps the possible loss from ell|m at O(1/log B); for a fixed m one only needs B→∞. This is a tradeoff, not a claim about bounded B.

## 6. Optional multiplicity reinforcement (same analytic inputs)

The exact conditional argument also gives, with changed constants and the same exception scale, at least c H² successful auxiliary primes ell, hence at least c H² **distinct solutions** of the displayed kind. For an even J, `Σ_{j≤J} (−t)^j binom(V,j)` with, say, t=1/2, majorizes (1−t)^V: independently retain each of the V successful indices with probability t and take the expectation of ordinary Bonferroni. Its conditional model expectation on a unit state is ≤exp(−tΛ)+e^(−C H²), where the latter constant can be made large by choosing J. To majorize `1_{V≤s}` multiply by (1−t)^(−s) with s a sufficiently small constant times H². Taking both truncation constants large gives a negligible nonunit-mask term as before. The extra factor exp(O(H²)) in the CRT error is harmless. For two hits at the same first shift b the second denominator p(p+4D+b)/(4b) is strictly increasing in D=a ell. Since D has unique prime factor ell>B, distinct successful ell produce distinct triples; different b already differ in the first denominator.

One can also get **at least a fixed fraction of the dyadic bins** [L,2L] between B^(1/2) and B containing successful b. The uniform first-moment argument gives ≫H conditional weight in each of those Θ(H) bins. For any prescribed half of the bins, re-run the proof with (E) restricted to those bins: the total remains ≫H² on unit states and the bounds are uniform in the choice of half. Union-bound over at most exp(O(H)) subsets to rule out missing half the bins, preserving the advertised exp(−cH²) exception rate. Thus the result is not limited to one exceptionally fertile first shift.

The accompanying `short-hj-conditional-sieve-check.py` checks exact rational equality of the conditional and expanded CRT models at five finite progression choices, including a shared higher prime power and an omitted large prime dividing the input progression. It also substitutes twelve synthetic word witnesses. These are bookkeeping checks only, not a substitute for the analytic proof.

## Comparison with a small witness modulus

[Dahan, arXiv:2608.24035v2, Theorems 3.9 and 4.33](https://arxiv.org/pdf/2608.24035v2) gives a 2/3 exception exponent for a small prime modulus in a Type II two-parameter search. A small modulus is not a small first shift in the present statement. Indeed if normalized Type II data has p+e=4D a b, a+b=e c, a≤b, and m=D a c is the smaller p-divisible denominator divided by p, its conventional modulus is 4m−1 and

    (p+e)/4 ≤ m e = (p+e)(1+a/b)/4 ≤ (p+e)/2.

Thus a very small modulus corresponds to a large shift e. The result here uses a different auxiliary prime ell in an endpoint factor, with e=b small and the conventional modulus generally large. This comparison distinguishes the statements, not their priority.
