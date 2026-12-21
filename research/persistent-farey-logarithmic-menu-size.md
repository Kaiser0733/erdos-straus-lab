# Optional addendum: a logarithmic lower bound on menu length
16 December 2026. Candidate proof for independent review. This is a lower bound on the number of bounded-complexity formulas, not a solution or counterexample to Erdős–Straus. No priority claim. It is separate from the fixed-length result in `2026-12-16-persistent-farey-adaptive-menus.md`, which does not depend on this addendum.

## Statement

Keep the fixed degree and helper functions of the adaptive-menus note, including, if desired, its fixed exact affine radicals. Coefficients may be real and chosen after inspecting the block. There is an absolute constant c>0 such that, for sufficiently large X, any list of at most c log X entries misses at least X^(1−o(1)) primes p in (X,2X] satisfying p≡1 mod 840. Here log means natural logarithm. More precisely, for each fixed ε>0 the number missed is ≫_ε X^(1−ε) for sufficiently large X, with the starting threshold allowed to depend on the fixed degree and helper data. The choice of c need not depend on the degree. This bound is not asserted to be a positive proportion of the primes. In particular lists covering all of each sufficiently large block must have length Ω(log X). This does not restrict a search that generates an unbounded set of formulas, or formulas with growing degrees or arbitrarily many new inputs.

The main extra ingredient is the **relative** prime number theorem of [Thorner–Zaman, Theorem 1.1, Eq. (1.2) and Eq. (1.7)](https://arxiv.org/pdf/2108.10878). Possible exceptional real zeros must be tracked, not discarded. The X^(1−o(1)) version uses Siegel's ineffective lower bound as recorded there. No claims of effective numerical sizes are made.

## 1. One blocking prime per entry

Sections 2–4 of the adaptive-menus note give a **per-entry** error O(X^(1−δ)), δ>0 fixed, uniform over coefficients, and cover all remaining successful inputs of that entry by one ordinary triple of rational-coefficient polynomials satisfying the reciprocal identity and positive on (0,∞). These reductions precede any compactness argument with fixed list length. The combined exceptional count for the present lists is O(X^(1−δ) log X), still power-sparse. Changing endpoints of the dyadic block costs at most two integers. Distinctness can be ignored for an upper bound on successes.

For the ordinary triple, let Q be the common coefficient denominator. By the primitive square-class obstruction, some ℓ | Q has no accepted local square unit, as in §7 of that note. Indeed, if every local factor of the integrality test admitted a square unit, CRT would produce a primitive square class solved by polynomials, contrary to the known obstruction recalled before [Elsholtz–Tao, Prop. 1.9](https://arxiv.org/pdf/1107.1010). If ℓ | 840, every prime in the target progression is a square unit there at every power, so this entry can be dropped. Otherwise assign the entry to that odd prime ℓ.

For completeness the two-first-digit bound of §7 needs no positive-density assumption for this application. Sort the three polynomials x(t),y(t),z(t) in eventual order. Then x≤3t/4, so deg x≤1. The polynomial 4x−t is positive and bounded away from zero for sufficiently large t. Since y≤2t x/(4x−t), deg y≤2. If either x or y has a coefficient denominator divisible by ℓ, local integrality requires a root of a nonzero reduction of degree ≤2 after ℓ-adic scaling. Otherwise only z has negative coefficient valuation. The identity (4xy−t(x+y))z=txy implies that the coefficient valuation of the parenthesis exceeds the sum of those of x and y. Consequently the latter valuations coincide, say h≥0. After writing x=ℓ^h x₀, y=ℓ^h y₀, reduction gives 4ℓ^h x₀ y₀=t(x₀+y₀) mod ℓ. At a unit input with z integral the same identity gives x₀y₀=0 mod ℓ, hence x₀=0, a nonzero linear or constant test. This uses the minimum coefficient valuation, additive for products by reduction modulo ℓ.

Write m_ℓ for the number of entries assigned to ℓ. Apart from p=ℓ, their successes require p mod ℓ in a set Ω_ℓ of at most 2m_ℓ **nonsquare** first digits: each square unit mod ℓ lifts to squares at all higher powers. The number of p=ℓ exceptions is at most the list length. We have ∑m_ℓ≤c log X.

## 2. A relative prime-count ratio with possible exceptional zeros

Put Θ(q,a)=∑ log p over X<p≤2X with p≡a mod q, for (a,q)=1. Choose a sufficiently small absolute constant 0<ζ<1/100. We use the following uniform inequalities for 2≤q≤X^(2ζ):
  (1/2) λ(q,a) X/φ(q) ≤ Θ(q,a) ≤ (3/2) λ(q,a) X/φ(q).              (1)
Here λ=1 unless there is an exceptional real zero β for a nonprincipal real character χ mod q in the region of Thorner–Zaman, i.e. β≥1−1/(13 log(3q)) at height zero. Such a zero and character are unique if present, and
  λ(q,a)=X^(−1) ∫_X^(2X) (1−χ(a)t^(β−1)) dt.
In particular λ≤2 and λ≫_ε q^(−ε) for every fixed ε>0 by (1.2), (1.7) in that paper. For (1) apply their Theorem 1.1 at x=2X,h=X with its ε fixed at 1/100. Its applicability condition holds since λ X/φ(q)≫X q^(−1/2−1)≥X^(1−3ζ) by the ε=1/2 lower bound, while their θ≤32/37. The error relative to the main term is bounded by a constant times exp(−c₁ log(2X)/(log q+o(log X))) with absolute c₁>0, because x/h=2. Choose ζ small enough first, and X large enough second, to make this at most 1/2. In particular (1) is **relative to λ**, not just relative to X/φ(q).

Suppose M≤X^ζ, ℓ≤X^ζ is prime to M, a is a unit modulo M, and a' is any unit lift to Mℓ. Then
  Θ(Mℓ,a') ≤ 12 Θ(M,a)/(ℓ−1)                                       (2)
for M≥2. If λ(M,a)≥1/2, simply use λ(Mℓ,a')≤2 and (1). If λ(M,a)<1/2, there is an exceptional character χ with χ(a)=1. The integral formula implies X^(β−1)>1/2, so 1−β<log(2)/log X. Since log(3Mℓ)≤3ζ log X for sufficiently large X, this zero still lies in the exceptional region for Mℓ. The induced character there has the same zero: passing to a multiple modulus only inserts nonzero Euler factors at this real β>0. Uniqueness therefore identifies the exceptional character at Mℓ, and it takes the same value on a'. The two λ factors are exactly equal. Applying (1) proves (2) in this case as well. A separate global uniqueness theorem over all moduli is not needed.

## 3. Small, medium and large blockers

Set b=ζ/4, Z=b log X, and take c=b/200. Construct
  M=840 ∏_{assigned ℓ≤Z} ℓ.
Since ∑_{ℓ≤Z} log ℓ≤2Z for large Z by the ordinary prime number theorem, M≤X^ζ. Consider all units a mod M with a≡1 mod 840 and square at each additional prime dividing M. The fraction of unit classes retained is
  2^(−number of additional primes)/φ(840) ≥ 2^(−π(Z))/φ(840)
  =X^(−o(1)).
Every such prime escapes all the small assigned blockers. Applying the lower bound (1) in each retained class, with λ(M,a)≫_ε M^(−ε) and ε arbitrarily small, shows their total log-weight is at least X^(1−o(1)), uniformly in the choice of the small assigned primes. This is the only place the full, ineffective form of Siegel's bound is needed.

For each retained class separately, apply (2) to every forbidden unit residue for Z<ℓ≤X^ζ. The total fraction of its log-weight discarded is at most
  ∑_{ℓ>Z} 12·2m_ℓ/(ℓ−1) ≤ 24 c log X/(Z−1) < 1/4
for sufficiently large X. Thus a fixed positive fraction of the previous log-weight still survives, without any independence assumption for different medium primes.

For ℓ>X^ζ count integers in each forbidden class trivially. Their combined log-weight is O((X^(1−ζ)+1)(log X)²), a power saving. The sparse interpolation and p=ℓ exceptions also contribute only power-saving errors after multiplying by log(2X). They are all negligible against X^(1−o(1)). Finally divide by log(2X) to obtain the count in the statement.

**Audit points.** (i) The single-entry error must be uniform before allowing the list to grow. (ii) Blocking a whole local square class is a theorem about polynomial congruences, not the false assertion that every square fails the original equation. (iii) In (2) a small λ must be retained at both moduli; using a plain Brun–Titchmarsh upper bound after a suppressed main term would lose the estimate. (iv) The Ω(log X) conclusion concerns the number of entries of bounded degree and the fixed helpers, not computational running time or a lower bound on the smallest denominator of a split.