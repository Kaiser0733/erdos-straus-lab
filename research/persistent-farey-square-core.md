# A square-level blind spot, with a logarithmic rarity bound

16 December 2026. Exact counterexamples to a **restricted search**, not to Erdős–Straus. The analytic argument is a specialization of the residue-involution method of [Dahan, Lemma 4.2 and Theorem 4.3](https://arxiv.org/html/2608.24035v2); no novelty claim.

## The exact obstruction

In the two standard parametrizations from the level-diagnostic note, K=mD². A square level is equivalent to square m.

- In M (mixed) square m is impossible for every prime p≡1 mod4. Otherwise write m=s². We have f≡−p≡3 mod4 and (2mD)²≡−m mod f; f is coprime to 2mD. Dividing by s² would make −1 a square unit mod f, contradicting its Jacobi symbol (−1/f)=−1.
- In O (ordinary), if m=s², replace (m,a,b,D) by (1,sa,sb,sD) to preserve all three denominators and K. It is therefore enough to search m=1. By the ordinary side-level argument, choose a<b; then p≥4ma²+1, and the identity is equivalent to requiring a divisor q of p+4ma² with q≡−1 mod4ma. This is a complete finite test of the core m regardless of how large D is.

For p=3361≡1 mod840, a can take at most 28 values when m=1, since a²≤840. None of the 28 integers 3361+4a² has the required divisor. Thus **no choice of square level works, however large**, in either channel. Yet the ordinary data m=5, a=5, b=34, D=1 give (850,84025,571370). The first ordinary squarefree core is exactly 5, since m=2 and 3 also fail the complete side test; the mixed sign excludes m≤5 by showing m is a quadratic nonresidue mod p, while 2,3,5 are residues at p≡1 mod840. The same prime's known composite marker q=99 is in [Marangoni's fixed-denominator preprint](https://www.academia.edu/176400926/The_Erd%C5%91s_Straus_equation_with_a_fixed_denominator_Divisor_criteria_and_quadratic_obstructions_with_reproducible_finite_searches); the point here is ruling out the entire square-level slice.

| exact tested prime p≡1 mod840 | smallest ordinary squarefree core |
|---:|---:|
| 3,361 | 5 |
| 31,081 | 3 |
| 291,481 | 2 |
| 1,093,681 | 2 |
| 1,312,921 | 2 |
| 2,084,041 | 2 |
| 2,476,321 | 2 |
| 3,622,081 | 2 |

The standard-library companion independently verifies each row with complete divisor enumeration and direct cross multiplication of a positive split. The separate SymPy candidate scan saw only these eight failures of m=1 among 57,840 primes p<200,000,000, p≡1 mod840; the companion does **not** claim to reproduce the whole-interval absences. The square-core slice differs from freezing D=1 (Dahan's modulator): p=3361 has a D=1 solution but no m=1 solution, whereas p=1,726,201 has an m=1 solution at D=12 but is an example in Dahan's Proposition 3.8 of no D=1 solution.

## Why this blind spot can be statistically hard to see

For any fixed J≥1 the number of primes p≤X, p≡1 mod4, with no ordinary square level K=D² for 1≤D≤J is
  O_J(X/(log X)^(1+J/2)).
Thus the count of primes missing the **entire** square slice is O_A(X/(log X)^A) for every fixed A>0. The same upper bounds hold upon restricting to p≡1 mod840. These are upper bounds; no infinitude, lower bound, or effective small cutoff for exceptions is claimed. The exact examples above prevent interpreting high statistical coverage as pointwise success.

For each fixed D, let T_D be the set of residues occupied by prime factors of 4D²p+1 in the unit group modulo 4D. All factors are units, and failure of the square-level O test means no divisor is −1 modulo 4D. Hence T_D cannot contain both x and −x⁻¹. These are distinct residues because −1 is not a square modulo 4. A pair would be supplied by distinct primes whose product hit the test. Thus at most half the unit residues are occupied. Condition on a choice of all such T_D; the number of choices depends only on J. At each sufficiently large prime q, if q mod4D is outside T_D, remove the residue p≡−(4D²)⁻¹ mod q. For distinct values of D≤J the removed residues are distinct once q>2J², and none is zero. Also remove p≡0 mod q to enforce primality for p larger than the sieve bound. By [Williams, Mertens in fixed progressions](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf), the weighted number of removed residues ω(q) satisfies
  sum_{q≤z} ω(q)/q = κ log log z + O_J(1),
  κ=1+sum_D (1−|T_D|/φ(4D)) ≥ 1+J/2.
The few small primes may be skipped, and 1≤ω(q)≤J+1 on the rest.

For clarity, an elementary Selberg upper bound here does not need prime distribution for varying moduli. Sieve **integers**, including the zero residue where specified above. For a squarefree d composed of the sieve primes write g(d)=ω(d)/d multiplicatively. Its forbidden-at-every-q count is Xg(d)+O(ω(d)) by CRT. Support the weights λ_d on such d≤R and require λ_1=1. Squaring their weighted sum over forbidden divisors of an input bounds the indicator of surviving. The main quadratic form is
  sum_{d,e} λ_d λ_e g(lcm(d,e))
  = sum_r (1/h(r)) (sum_{d:r|d} λ_d g(d))²,
where h(q)=g(q)/(1−g(q)) multiplicatively. This follows by expanding 1/g(gcd(d,e))=sum_{r|gcd(d,e)} 1/h(r). With H=sum_{r≤R}h(r) over squarefree sieve divisors, prescribe the inner sum as μ(r)h(r)/H there and zero elsewhere. Möbius inversion gives λ_1=1, the main form is 1/H, and
  |λ_d| ≤ product_{q|d}(1−g(q))⁻¹ ≤ d
since we can restrict to q>2(J+1). The total counting error is O_J(R^(4+2 log₂(J+1))) by ω(lcm(d,e))≤(lcm(d,e))^log₂(J+1). Take R a sufficiently small fixed power of X and sieve primes up to R. Primes at most R contribute at most R separately.

To lower bound H, use only primes q≤R^η for a small fixed η>0. Give each squarefree product r their weight h(r), and divide by Z=product_{q≤R^η}(1+h(q)) to form a probability measure. Choosing a prime factor q then has independent probability g(q), so E log r=sum g(q)log q ≪_J η log R by Chebyshev and partial summation. Choose η so this is ≤(log R)/2. At least half the weight lies on r≤R, hence H≥Z/2. Mertens as above gives Z≈_J(log R)^κ. The resulting upper bound, summed over finitely many tuples T_D, proves the claim. No lower sieve or independence of the original arithmetic events is being assumed; independence in the argument is only the artificially defined finite product measure for the weight sum.


**Later independent full-interval check.** The standalone `2026-12-16-persistent-farey-level-fullscan.py` repeats both searches without SymPy: a progression Eratosthenes sieve lists candidate primes, a modular progression scan plus complete trial division handles the ordinary discriminants, and a separate exact divisor-pair progression tests the square-core restriction. Run with no arguments for all primes p<200,000,000, p≡1 mod840. The observed 57,840 inputs give a unique largest first level among the two channels, 144 at p=1,726,201 (all other inputs hit at ≤56), and exactly the eight square-core exceptions in the companion square-core note. Both outputs matched the independent SymPy candidate scans. These are bounded computation claims only.

**Stricter input stratum.** If one also requires p+1 to have no prime divisor 3 mod4, add the removed residue p≡−1 for each such sieve prime. It is different from all the ordinary exclusions except at primes dividing one of the fixed integers 4D²−1. The same proof therefore raises the exponent by 1/2, to (3+J)/2, for the number of misses in that stratum. This remains a counting upper bound, not an existence guarantee at any one prime.

The fixed-core counting argument is unchanged for any fixed positive squarefree m₀ in the ordinary channel: replace 4D²p+1 and 4D by 4m₀D²p+1 and 4m₀D. Discard the finitely many primes dividing m₀ in the sieve. The distinct-root and fixed-point-free involution arguments still hold, so the same exponent applies with constants depending on m₀ and J. No corresponding mixed-channel bound is asserted; its quadratic sign already excludes some inputs for every fixed m₀.

## Complete marked-screen extension to five billion

The Dahan benchmark 5·10⁹ concerns D=1, not square m. At the same numerical cutoff, the independently executable standard-library `2026-12-16-persistent-farey-square-core-five-billion.py` checks **all 7,339,050 primes p<5·10⁹ in the six classical hard progressions mod 840** against the entire square-core slice, with no cap on D.

| residue | exact prime count | complete fallback tests | no square-level witness of either kind |
|---:|---:|---:|---|
| 1 | 1,223,412 | 959 | 3361, 31081, 291481, 1093681, 1312921, 2084041, 2476321, 3622081 |
| 121 | 1,223,529 | 873 | 7681, 51361, 197521, 217681, 231961, 290761, 6193441 |
| 169 | 1,222,641 | 457 | 225289, 711649 |
| 289 | 1,223,365 | 449 | 18133369 |
| 361 | 1,222,891 | 931 | 58321, 167521, 285121, 370801, 1456921 |
| 529 | 1,223,212 | 468 | 88729, 704449, 3888889 |

A progression Eratosthenes sieve gives the input primes exactly. First, for each t≤48 and q≤40,000 with q≡−1 mod4t, mark the exact progression where q|4t²p+1 (ordinary D=t) or q|p+4t² (ordinary a=t). Both divisibilities construct square-core witnesses; q need not be prime. For p=840i+r, each marking solves one linear congruence in i after dividing by the appropriate gcd; hence the finite screen is one-sided, never ruling a prime out. Then the 4,137 unmarked inputs are checked by the unrestricted exact side criterion: for every a≤√((p−1)/4), test each possible smaller divisor of p+4a² or its complement in the required residue. Together that is a complete test of m=1, and therefore of all square m. There is no false negative from the initial screen bounds. Trial division over every factor-pair independently rechecks all 26 negatives and directly reconstructs a split of each.

Every one of the 26 misses has a witness with a small **nonsquare** core: the minimal ordinary core is 2 for 23 cases, 3 for p=31081, and 5 for p=3361 and 7681. Thus the four ordinary squarefree cores {1,2,3,5} suffice for every input prime in this computed range. This is bounded evidence only. Whether those four cores suffice for all primes in these progressions is a precise further question, not decided by the scan or the logarithmic upper bound.

The packaged run reproduced all table entries and fallback-core counts in about 17 seconds in the development environment. The class-1 prefix below 200 million also has the separate SymPy and standard-library exhaustive scans described above. No second independent computing implementation was run over the full five-billion interval.


The separate `2026-12-16-persistent-farey-square-core-growing-depth.md` gives an optional growing-depth refinement by the same one-parameter sieve method: O_m(X exp(−c_m√log X)) misses at D≤exp(a_m√log X) for each fixed ordinary core. This does not change the exact finite examples or give pointwise success.