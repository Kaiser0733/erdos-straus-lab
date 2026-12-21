# Exact level diagnostic and a hard prime whose first level is 144

16 December 2026. This is an exact bounded search certificate, **not** a universal existence bound or a claim of priority. Here “level” means the specific integer K=mD² in the two parametrizations below. It is not the ordinary marker q or the mixed marker k=4mD used in the earlier gap notes, and it is not the smallest denominator.

## A concrete hard input

The prime p=1,726,201≡1 mod 840 has **no ordinary witness at levels 1–143 and no mixed witness at levels 1–301**. Both statements are exhaustive for the stated definition of level, not “no witness found.”

- First ordinary level: K=144, h=12, G=48. Here 4Kp+1=59·83·277·733, and the only eligible factor pair in either order is q=22,991=83·277, q'=43,247=59·733. Both factors are ≡−1 mod 48. This gives (431,579; 9,922,203,348; 18,663,685,212).
- First mixed level: K=302, h=1, G=1208. Here 4K+1=1,209=31·39 and p+31=1208·1429. This gives (24,050,727,340; 431,558; 29,052,756,882,460).
- Neither ordinary factor at the first hit is a prime, so a prime-only factor screen misses that rescue. Requiring D=1 would also miss the rescue at level 144. The ordinary marker q_min is instead **239**, with (m,a,D,b)=(6,2,5,36113) and hence level 150. A small marker is not equivalent to a small level.
- The input also lies in the stricter class where p+1 has no prime 3 mod 4: p+1=2·229·3769. This is not needed by the proof.

Candidate generation with SymPy found this as the sole prime p<200,000,000 within p≡1 mod 840 that survived levels 1–56, among 57,840 such primes. The full-range summary is an exploratory result from that run, not independently reproduced by the verification file. The individual first levels 144 and 302 above are independently checked by the standard-library verification file.

## The single-modulus test at each level

Given K≥1, let h be the greatest positive integer with h² | K, and let G=4K/h. For a prime p≡1 mod 4, the exact tests are:

| Channel | Factor this | Accept a positive divisor with this actual congruence |
|---|---|---|
| ordinary | 4Kp+1 | q ≡ −1 mod G |
| mixed | 4K+1 | f ≡ −p mod G |

At most one factorization per channel per level is needed. Cache the second line across different inputs p. Check both divisor orientations in the mixed case: e.g. p=179,201,401 at K=29 has (f,Q)=(39,3) valid but (3,39) invalid. Any superset heuristic, subgroup approximation to the divisor residues, unverified probable-prime factor, or skipped divisor orientation is not an exhaustive negative.

### Ordinary proof

Our data are positive integers m,D,a,b with pD+a=(4mDa−1)b. They give (mab,pmDa,pmDb). Put K=mD² and W=4mD. Their equation is equivalent to
  (Wa−1)(Wb−1)=4Kp+1.
Both factors are −1 mod W. Any D with D² | K divides h, so W=4K/D is a multiple of G. Thus the test is necessary for every such certificate, even if primitive data take D<h. Conversely q≡−1 mod G forces its complementary divisor q'≡−1 mod G, since the product is 1 mod G. Use D=h, m=K/h², a=(q+1)/G and b=(q'+1)/G. These are positive integers, their product identity gives the original equation, and the reciprocal sum is exactly 4/p.

### Mixed proof

Our data are positive m,D,f,Q, fQ=4mD²+1 and W=4mD | p+f. They give (mAB,mDA,pmDB) with A=(p+f)/W and B=(pQ+1)/W=QA−D. At any representation of K=mD², W is a multiple of G. Conversely the divisor condition modulo G means that at D=h, W=G and f is a unit modulo G with fQ≡1. Thus pQ+1≡0 mod G. Define A and B by the positive quotients. The identities fB=pD+A and p(B+D)=A(4mDB−1) follow. Therefore the three denominators are a split by multiplication.

## Why this measures all split types, including primitive data

In a split at prime p≡1 mod4, at least one denominator is a multiple of p by clearing and reducing mod p. All three cannot be, since 4 is larger than a sum of three positive integer reciprocals.

With two multiples write them pw a,pw b with gcd(a,b)=1, and let x be the unmarked denominator. The cleared identity is (4x−p)w ab=x(a+b). Thus ab|x and m=x/(ab). Since p does not divide x, gcd(m,4mab−p)=1, and the equation forces m|w. Taking D=w/m yields exactly the ordinary formula. With one multiple write it pc, and the unmarked denominators zD,zB with gcd(D,B)=1. The cleared identity is c(4zDB−p(D+B))=zDB. The bracket is positive and coprime to DB, so it divides z. Calling it A and putting m=z/A gives c=mDB and A(4mDB−1)=p(D+B). Thus p divides 4mDB−1, Q=(4mDB−1)/p, and D+B=AQ. Set f=4mDA−p; fQ=4mD²+1>0 proves positivity and the mixed equations. Both orientations of the unmarked pair are allowed.

A reconstructed witness at D=h might not yet be primitive. **Normalizing never changes its level.** In the ordinary case let g=gcd(a,b). The equation implies g|Dp, and p∤g since otherwise all denominators would be divisible by p. Thus g|D. Replace (m,D,a,b) by (mg²,D/g,a/g,b/g); it preserves all denominators and K. In the mixed case let g=gcd(D,B). The identity pQ=4mDB−1 implies gcd(Q,g)=1, so g|A from AQ=D+B. Replace (m,D,B,A) by (mg²,D/g,B/g,A/g) and keep f,Q. Again the denominators and K are unchanged. Hence the diagnostic has the same exclusions with or without a primitive requirement.

Distinctness is automatic for p≡1 mod4. In ordinary primitive data a=b would mean a=b=1, then D|2 and p=4m−2/D≢1 mod4. In mixed primitive data D=B would mean D=B=1, then AQ=2 but Q=(4mDB−1)/p≡3 mod4. The other potential comparisons are between denominators with different divisibility by p and cannot be equal.

## Reproduction

The standalone companion 2026-12-16-persistent-farey-level-diagnostic.py uses complete trial division, arbitrary-precision arithmetic, and literal divisor enumeration. No dependency or probable-prime assumption. Run without optimization. With no arguments it verifies the witness and cross-checks 3,175 small (prime,level) pairs in each channel against direct parameter loops over **every** allowed D. The optional positional arguments are a prime p≡1 mod4 and a positive level bound. This is designed for exact moderate-height diagnostic checks, not for cryptographic-size factorization or any performance guarantee.


**Prior-work check.** [Dahan, arXiv:2608.24035v2, Propositions 3.8 and 3.13](https://arxiv.org/html/2608.24035v2) already singles out p=1,726,201 as a failure of the entire D=1 ordinary slice and lists an ordinary certificate with (a,D,q)=(1,2,1983), which in this note's level order is m=248, K=992. The exact minima 144 and 302 above use a different search order than his stated depth; do not present the prime or the existence of a solution as new. See also [Marangoni's September 2026 preprint](https://www.academia.edu/176400926/The_Erd%C5%91s-Straus_equation_with_a_fixed_denominator_Divisor_criteria_and_quadratic_obstructions_with_reproducible_finite_searches) for the square-completed fixed-scale divisor formulation. The value of this note is the labeled normalization, exact cross-check and reproducible minimum certificate, not priority for the parametrization. More precisely, Marangoni's Theorem 7 eq. (13) is exactly the O line: his marked denominators are p u and p v with u=mDa, v=mDb, and x=mab, hence his k=uv/x is K=mD² and his h(k)=K/h. It predates this note. Our contribution here is the paired mixed test, exact independent checks, and the hard-prime minimum evidence; no priority claim even for those.

**Later independent full-interval check.** The standalone `2026-12-16-persistent-farey-level-fullscan.py` repeats both searches without SymPy: a progression Eratosthenes sieve lists candidate primes, a modular progression scan plus complete trial division handles the ordinary discriminants, and a separate exact divisor-pair progression tests the square-core restriction. Run with no arguments for all primes p<200,000,000, p≡1 mod840. The observed 57,840 inputs give a unique largest first level among the two channels, 144 at p=1,726,201 (all other inputs hit at ≤56), and exactly the eight square-core exceptions in the companion square-core note. Both outputs matched the independent SymPy candidate scans. These are bounded computation claims only.

**Six hard classes, same finite cutoff.** `2026-12-16-persistent-farey-level-six-classes.py` extended the standard-library scan to all six classical residual classes modulo 840 for p<200,000,000. The rows (class, exact number of primes, largest first two-channel level, its unique prime) were (1, 57840, 144, 1726201), (121, 57631, 41, 156782761), (169, 57496, 56, 4241329), (289, 57595, 48, 183289129), (361, 57492, 47, 68736721), (529, 57554, 49, 35189809). Independent complete trial-division reconstructions checked each reported maximizer and its earlier levels; the class 361 maximizer hits first in M, the other five in O. Only the class 1 full scan also has an independent SymPy run. This finite extension is ancillary to the core diagnostic.

**Different cost, different minimum.** For p=1,726,201, direct fixed-denominator factor tests through shift 23 give the actual least denominator x=431,556=(p+23)/4; shifts 3, 7, 11, 15, 19 fail. At shift 23 a sorted ordinary split is (431556,32390435564,873642925641099), and a sorted mixed split also exists. Thus x=431,579 at the minimum level is not the least possible x. This comparison is on the single input only.

**Mixed literature cross-check.** [Elsholtz–Tao, Proposition 2.3, fourth displayed criterion](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A1AB4837F744ED30E0F1243E65C2B646/S1446788712000468a.pdf/div-class-title-counting-the-number-of-solutions-to-the-erdos-straus-equation-on-unit-fractions.pdf#page=13) already has n=4acd−f and f|4a²d+1 with c coprime to n. In our labels a=D, c=A, d=m. Our mixed line only groups that known criterion by K and uses the least equivalent modulus 4K/h. The reciprocal conjugate divisor related to p²+4u likewise appears in their Remark 2.4 (the reflected Type I solution). No change to the exact checks is needed.