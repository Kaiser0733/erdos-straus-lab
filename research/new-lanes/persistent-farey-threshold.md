# Two-channel inverse-residue threshold for actual Erdős–Straus certificates
2026-12-16. Candidate theorem and proof; no priority claim. Companion to the sharp gap and mixed counting proof in 2026-12-16-persistent-farey-rigidity.md. This is a result on where witnesses can be found statistically, NOT a pointwise solution of Erdős–Straus.

## Statement

For positive integer data use these two markers. Both orders of each unmarked pair are allowed.
* Mixed M: k=4mD, fQ=4mD²+1, p≡−f mod k, as in the companion note. One recovers a=(p+f)/k, b=(pQ+1)/k and the denominators (mab, mDa, pmDb).
* Ordinary O: q=4maD−1, pD+a=qb. Then p=4mab−(a+b)/D and the denominators are (mab, pmDa, pmDb). The converse at a prime p≡1 mod4 is elementary. Write the two marked denominators pza,pzb with gcd(a,b)=1, and the unmarked one x. Then (4x−p)zab=x(a+b), so ab|x. Set m=x/(ab); gcd(4x−p,m)=1 forces D=(a+b)/(4x−p) integral and z=mD. These families together exhaust splits for such p: one or two denominators must be marked, since zero is impossible by reduction modulo p and three would give a sum of three unit fractions equal to 4.

For the corresponding marker h=k or q, p is invertible mod h; define R_h(p)=min{|c|: c ≡ p−p⁻¹ mod h}. Let P be the primes p≡1 mod 840 such that p+1 is divisible by no prime ≡3 mod 4. The count of P up to X has order X/(log X)^(3/2); section 3 includes the necessary uniform argument for progressions. Then:

1. For every A>0 and 0<δ<1/2, there are ≫_{A,δ} X/(log X)^(3/2) primes p≤X in P for which **every** M and O marker in either order has R_h(p)>A h^(1/2−δ). This is positive lower relative density in P, not in all primes. The diagonal O markers a=D would give R=0 and are excluded exactly by the defining condition on p+1.
2. For every fixed ε>0 and T≥1, **almost every** p in P admits at least T different D=1 markers of each kind with R_h(p)≤ε√h/log h. In fact if 0<w_j≤1 and ∑_j w_j diverges, one can find T markers of each kind in dyadic boxes indexed by j, side scale L=2^j, L²≤h≤4L² and R_h(p)≤w_j L; endpoints can be kept strictly interior. Each marker is a genuine split. Here and below ‘almost every’ means the exceptional count up to X is o(X/(log X)^(3/2)) in P. The D=1 assertion also holds for a relative-density-one subset of all primes ≡1 mod 840.
3. Taken together, the exponent 1/2 is the sharp threshold on a power scale for a density-one search in P; the statement makes no claim of a sharp logarithmic boundary at all levels. In (1) one can impose arbitrarily many actual M and O certificates at D=1 simultaneously, by (2), so the obstruction is not vacuous.

Inputs used: the elementary Pell counting argument and mixed descent from the companion note, the fixed-modulus prime number theorem and Mertens estimates in progressions, Bombieri–Vinogradov, and the lower half-dimensional sieve. No conjectural distribution, GRH or novel uniformity in a varying progression modulus is assumed. References for the sieve inputs: Kaisa Matomäki, Lemma 2 and the formula on p. 3 of https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf ; Bombieri–Vinogradov in the π-form with maxima, Theorem 9.2.1 of https://wiki.math.ntnu.no/_media/ma3001/2025h/analyticnumbertheory/bombieri--vinogradov.pdf . Compare Fuchs–Hsu–Rickards–Schindler–Stange, https://arxiv.org/pdf/2504.20289, Theorem 1.1, on primitive shifted quadratic forms. The proof below tracks local constants directly rather than assuming that their fixed-progression implied constant is uniform.

## 1. Ordinary sparse count

In O, p≡−a/D≡−4ma² and p⁻¹≡−4mD² mod q. Hence
   R_q(p)=||4m(D²−a²)||_q,
where || || means least absolute residue. Also (p/q)=−1 by the Jacobi symbol, since p≡−a/D and q≡−1 mod 4aD; each prime factor of aD has symbol +1 modulo q by reciprocity, including 2 if present. If a=D, then q|p+1 with q≡3 mod4, impossible for p∈P. Conversely any prime q≡3 mod4 dividing p+1 gives an O witness with a=D=1, m=(q+1)/4 and b=(p+1)/q.

For K≤q<2K and 0≤C<√K the number of ordered non-diagonal tuples (m,a,D) with R_q(p)≤C is
   O_ε((C+1) K^(1/2+ε)).                                          (O)
Each tuple assigns just one class of p mod q. By the symmetry of the least absolute residue count D>a; the swapped tuple prescribes a possibly different class, and both are counted. Take c=4m(D²−a²)−tq with |c|≤C. Then t≥1 since 4m(D²−a²)>√q. Let r=D−ta and S=D²−a²−taD=Dr−a². Thus c=4mS+t.
* If r<0 then |c|=4m(D|r|+a²)−t ≥2mD|r|+4ma²>√q, since t=(D+|r|)/a≤2D|r|. Impossible.
* If r=0 then q+1=ut, u=4ma², and |u−t|≤C. There are O((C+1)√K) such u,t and O_ε(K^ε) choices of m,a for each.
* If r>0 then 2a²≥D, since otherwise c>2mD>√q. Hence t<D/a≪K^(1/3) (use aD≪K together with 2a²≥D). The integer S is nonzero: the discriminant t²+4 of X²−tX−1 is not a square when t≥1. So for each c,t there are O_ε(K^ε) possibilities m,S by 4mS=c−t. The equation
  (2D−ta)²−(t²+4)a²=4S
has O_ε(K^ε) pairs a,D by the same norm argument as in the companion note: the norm is nonzero of polynomial size, and both embeddings have absolute values between fixed powers of K and their reciprocals. For negative norms, the ratio of any two generators of the same norm with positive first embedding is still a positive norm-one unit. This case therefore costs only O_ε((C+1)K^(1/3+ε)).
This proves (O). No restricted bound on m or D was used.

Large q are harmless for part (1). Put u=(a+b)/D, so p=4mab−u≥2mab and q≤4ma(a+b)≤2p². If q>8p then D>4b, a≥D−b and D/a≤4/3. Consequently 4mDb=(p+u)D/a≤8p/3, and
  p−p⁻¹ ≡ p+4mD² = p+(q+1+4mDb)/u mod q.
For u=1 the remainder after subtracting q lies between p and 4p for p≥3. For u≥2 the displayed representative is between p and q/2+7p/3+1/2<q−p. Thus R_q(p)≥p≥√(q/2). The analogous mixed bound for k>2p is in section 4 of the companion note. In particular any sufficiently large marker that could violate (1) satisfies h≤8p.

## 2. Uniform elementary upper sieve used below

For an interval of T consecutive integer values of a parameter, forbid ν_ℓ≤2 residues modulo each prime ℓ<z, with ν_ℓ<ℓ. Taking z=T^(1/96), the survivor count is at most
  O(T ∏_{ℓ<z}(1−ν_ℓ/ℓ))
with an absolute constant. Here are details to avoid a hidden dependence on the progression. Omit zero-density primes, let P_z be the product of the remaining sieving primes and use squarefree multiplicative g(ℓ)=ν_ℓ/ℓ and h(ℓ)=g(ℓ)/(1−g(ℓ)). Put R=T^(1/12), G=∑_{d|P_z,d≤R} h(d), z_l=μ(l)h(l)/G for l|P_z,l≤R. Take λ_d by inversion, λ_d g(d)=∑_{d|l,l≤R,l|P_z} μ(l/d) z_l. Thus λ_1=1, |λ_d|≤d, and ∑_{d:l|d} λ_d g(d)=z_l. The square of the sum of λ_d over d all of whose primes forbid the parameter majorizes the survivor indicator. Its main term after summing is
  T ∑_{d,e} λ_d λ_e g(lcm(d,e)) = T ∑_l z_l²/h(l) = T/G,
using 1/g(r)=∑_{l|r}1/h(l). The total error from counting residue classes is O(∑_{d,e≤R}d²e²)=O(R^6). Finally, in the product measure with weights h(d)/∏(1+h(ℓ)), the mean log d is ∑g(ℓ)log ℓ≤2log z+O(1) by Mertens. Markov leaves at least half the mass at d≤R for large T. Thus 1/G≪∏(1−g(ℓ)); the error is absorbed by the elementary lower bound ≫(log T)^(−2) for this product.

Let W(L)=∏_{r|L, r prime ≡3 mod4}(1−1/(r−1))^(−1). For a reduced integer progression p≡v mod L, 840|L, L≤X^(3/4), the count of primes p≤X with no prime 3 mod4 dividing p+1 is at most
  O(W(L) X/(φ(L)(log X)^(3/2))).                                  (U)
If the progression is inadmissible the count is zero. Otherwise apply the above sieve to the progression parameter, excluding 0 mod ℓ for p and, at ℓ≡3 mod4, also −1 mod ℓ, for ℓ∤L. Primes p below z can be added back within the bound. By Mertens in progressions the complete local product is ≪(log X)^(−3/2); omitting primes in L costs at most L W(L)/φ(L), as asserted. Constants are absolute.

## 3. Matching lower bound, uniformly in the leading constant

Let M be any FIXED multiple of 840 and v a reduced class equal to 1 mod 840, with gcd(v+1,M)=2. Then for all sufficiently large X in terms of M there are
  ≫ W(M) X/(φ(M)(log X)^(3/2))                                     (L)
primes in that progression with no prime 3 mod4 dividing p+1, with an absolute positive leading constant. Only the threshold in X may depend on M.

Choose a small fixed 0<η<1/6. Let z=X^((1−η)/2). Among primes p≤X in the progression use the half-dimensional lower sieve on p+1 at primes ℓ≡3 mod4, ℓ∤M, below z. The local density is 1/(ℓ−1); the dimension condition follows from Mertens in the fixed progression 3 mod4, and deleting primes dividing M only reduces the upper product in that condition. At distribution level X^(1/2)/(M(log X)^B), Bombieri–Vinogradov bounds the summed absolute remainders by O(X/(log X)^4) for sufficiently large absolute B: each squarefree sieve d gives one reduced class modulo Md, with main term Li(X)/(φ(M)φ(d)). The ratio of the logarithm of the level to log z tends to 1/(1−η). Matomäki’s Lemma 2, cited above, has lower function bounded below by a positive absolute multiple of √η there, from its integral over 1≤t≤s. The local product is ≍ W(M)/√(log X) for sufficiently large X. The lower bound before removing large bad factors is therefore
  ≫ √η W(M) X/(φ(M)(log X)^(3/2)).
This uses fixed M first and then X tending to infinity.

Since (p+1)/2≡1 mod4, the number of bad primes with multiplicities is even. A remaining failure has exactly two such primes r,s≥z and
  p=2nrs−1,    r≤s,    n≤X^η,
where all prime factors of n are 1 mod4 and gcd(n,M)=1. Indeed four bad primes are too large. Fix n,r and put Y=(X+1)/(2nr); we may assume Y≥r≥z. The congruence on p forces s into one reduced class modulo M/2. For s and 2nrs−1 both prime, the elementary upper sieve of section 2 on the progression parameter gives
  ≪ [Y/(M(log X)²)] (M/φ(M))² ∏_{ℓ|n}(1−1/ℓ)^(−1).
Here the two exclusions are distinct outside 2Mnr, primes dividing n have only one exclusion, and r is above the sieve limit. The ratio for turning two exclusions into one is (ℓ−1)/(ℓ−2)=(1−1/ℓ)^(−1)(1+O(ℓ^(−2))) for ℓ≥3. All constants are absolute once X is large for fixed M.

Now ∑_{z≤r≤√X, r prime} 1/r ≪η by Mertens, and
  ∑_{n≤X^η, (n,M)=1, ℓ|n⇒ℓ≡1 mod4} 1/φ(n)
    ≪ √(η log X) ∏_{ℓ|M, ℓ≡1 mod4}(1−1/ℓ),
by the Euler product with local factors 1+ℓ/(ℓ−1)², again for large X after fixing M. Consequently the discarded count is at most
  O(η^(3/2) W(M) X/(φ(M)(log X)^(3/2))),
since (M/φ(M)) times the last product over ℓ|M is ≪ W(M). Choosing one sufficiently small absolute η proves (L). For M=840, (U) and (L) give the claimed order of magnitude of P.

## 4. Simultaneous small-window exclusion in both channels

For fixed A,δ as in (1), (O) and the companion note’s mixed bound (S) together show that the forbidden marker data for K≤h<2K are O_{A,δ}(K^(1−δ/2)) for large K; each prescribes a single reduced class of p. Diagonal O data are already excluded by membership in P. Choose a large fixed Y, and M=840 times the product of primes 11≤r≤Y. Choose all reduced classes v modulo M equal to 1 mod840 and square units other than −1 mod each r≥11. Each class satisfies gcd(v+1,M)=2. Write ρ for the number of classes divided by φ(M). By (L) these classes supply at least c ρ W(M) X/(log X)^(3/2) eligible primes for an absolute c>0 and all sufficiently large X after Y is fixed.

At h≤Y all M markers are impossible by (m/p)=−1, and all O markers by (p/q)=−1, using reciprocity for M and the local square conditions for O. For Y<h≤√X let g=gcd(M,h). The fraction of chosen classes compatible with a given marker is ≤φ(840) 3^ω(h)/φ(g), since at least (r−1)/3 choices per extra r are allowed. Intersect with the marker class and apply (U) to the resulting modulus lcm(M,h)≤X^(3/4) for sufficiently large X. Relative to ρ W(M) X/(log X)^(3/2) this costs
  ≪ 3^ω(h) W(h)/φ(h) ≪_δ h^(−1+δ/4)
per datum. Summing over dyadic intervals costs O_{A,δ}(Y^(−δ/4)), so choose Y large enough that the loss is less than c/2 and the large-marker cutoffs already hold. For √X<h≤8X simply count integers per progression by X/h+1≤9X/h, losing O_{A,δ}(X^(1−δ/4)) in total. This is negligible for fixed Y. Larger markers cannot be forbidden by the bounds in section 1 and the companion note. This proves (1).


## 5. Divergent windows at D=1: no prime-tuple conjecture or distribution of balanced prime factors

Here is the proof of (2). It uses pairs of ordinary integers and a second moment, not a conjecture about primes of the form fQ−1. For M take f,Q≡3 mod4; for O take f≡3, Q≡0 mod4. In both let
   h=fQ−1,     p≡−f mod h.
In M this gives D=1, m=h/4 and the earlier formula. In O it gives D=1, a=f, m=Q/4, b=(p+f)/h. In both cases p⁻¹≡−Q mod h, so R_h(p)≤|Q−f|.

For j with L=2^j and w_j≥L^(−1/5), let B_j be pairs of the specified congruences satisfying
   L≤f<5L/4,    1≤Q−f≤W=⌊w_j L/4⌋.
Discarding other j loses a finite sum of w_j. Thus W≫L^(4/5), N_j=|B_j|≍LW, and L²≤h<2L², with distinct dyadic boxes having disjoint ranges of h. For the rest of the argument choose either channel. It is enough to prove (2) separately for each and take the intersection.

### 5a. Product space and first moment

Use an auxiliary probability space of compatible prime-adic residues. At each prime r choose the residue uniformly among units, independently across primes; if r≡3 mod4 exclude the residue −1 mod r. Higher powers are uniform lifts. Condition on the fixed requirement 1 mod 840. Write
   Φ(n)=φ(n)/W(n),
for the number of permitted unit classes modulo n before the fixed condition (W(n) is the local product from section 2, not the box width W). A cylinder specifies a permitted class v modulo M, 840|M. For a pair in the box let E(f,Q) be the event that the random residue equals −f modulo h, and Z_j the number of these events occurring in that box. We claim for every cylinder H,
   E[ Z_j | H ] ≫ w_j,                                             (F)
for all sufficiently large retained j depending on H. The implied constant is absolute, independent of H. The unconditional bound E Z_j≪w_j also follows in section 5b.

Indeed let g=gcd(M,h). The conditional probability per pair is Φ(g)/Φ(h) if g|f+v and no prime r≡3 mod4 outside M divides both f−1 and Q−1; it is zero otherwise. This is CRT, since r|h and f≡1 mod r imply Q≡1 mod r. For a lower bound replace Φ(h) by 2L². Average the numerator Φ(g) times the compatibility indicators over B_j, first checking only primes up to a fixed cutoff U containing the prime divisors of M. For each fixed modulus, the pair (f,Q) tends to uniform independent residues subject to the given conditions mod4, since both L and W tend to infinity (equivalently enumerate f and Q−f). Therefore the average factors into the following local means.
* For an odd r dividing M, conditional on the exact exponent e≥1 in g (including an exponent capped at its exponent in M), f is uniform among units mod r^e: multiplication of f by a unit and Q by its inverse preserves the product. Hence the expected contribution of Φ(r^e) times the compatibility indicator is Φ(r^e)/φ(r^e). This is 1 for r≡1 mod4 and 1−1/(r−1) for r≡3 mod4. The probability that r divides g is (r−1)/r², so after including e=0 the local mean is either 1 or 1−1/r².
* At 2 the mean is 1 for O, since h is odd. For M it is 2: at each exponent e≥2 in g, f is uniform over the classes 3 mod4 within mod 2^e by the same multiplication action, and −v≡3 mod4.
* For odd r≤U outside M the extra exclusion, if present, has probability 1/r².

The product of the lower bounds is bounded away from zero uniformly. Primes r>U in the excluded condition divide the nonzero difference Q−f≤W. There are at most O(LW/r²) pairs with r|f−1 and r|Q−1 for each such r≤W, by counting f and the difference. Since Φ(g)≤M, the lost average is O(M/U). Choose U large enough in terms of the fixed cylinder before taking j large. This proves (F).

### 5b. Second moment and why shared factors do not spoil it

Write J(h)=h/Φ(h). Uniformly over the boxes, ∑_{B_j} J(h)^3 ≪ N_j. To see this, expand J(h)^3 as a sum over squarefree d|h with nonnegative multiplicative coefficients c(d)≤C₀^ω(d)/d, using the local factors J(r)^3=1+O(1/r). The terms d>W total at most W^(−1)(1+C₀)^ω(h)=o(1) per pair by the divisor bound. For d≤W there are O(N_j/d) pairs with d|h: fix f and then Q lies in at most one residue mod d. Now ∑ c(d)/d converges. Similarly E Z_j≪w_j, since each event has probability ≤φ(840) J(h)/h.

Compare two retained boxes with scales L≤U and widths W,V, allowing identical boxes. Write N,N′ for their sizes. For distinct pairs denote the second pair by f′,Q′, with marker h′. Compatibility of events forces g=gcd(h,h′) to divide BOTH f−f′ and Q−Q′ because fQ≡f′Q′≡1 mod g. In particular g≤2U. Their joint probability is at most
   φ(840) · g J(h)J(h′)/(hh′)
by CRT. We claim that over compatible distinct pairs
   ∑ g^(3/2) ≪ NN′.                                                (C)
Majorize g^(3/2) by the sum of d^(3/2) over d|g. After fixing a first pair and a divisor d|h, the second pair must match f,Q modulo d, so there are O((U/d+1)(V/d+1)) options, by counting the first coordinate and the difference. For d≤min(W,V), the first box has O(N/d) eligible first pairs and the second count is O(N′/d²); the normalized bound is ∑d^(−3/2). For W<d≤V use the same second bound, summing d^(−1/2) over d|h with d>W at cost ≤τ(h)/√W≪1 per first pair. For V<d≤2U the second bound is O(U/d); the sum per first pair is ≪U^(3/2)τ(h)≪UV since h<2U² and V≫U^(4/5). This proves (C). Hölder with exponents 3/2 and 3 and the third moments of J now bound the distinct-pair contribution to E[Z_i Z_j] by O(w_i w_j). Identical pairs add E Z_j≪w_j. Hence for any finite set of retained boxes with H₀=∑w_j,
   E[(∑ Z_j)²] ≪ H₀²+H₀.                                         (V)

### 5c. From the auxiliary probability space to actual primes

Fix any tail of boxes and let U_tail be its union of events. For a finite union S of cylinders, refine to disjoint classes of one modulus. By (F), choosing finitely many sufficiently late boxes with H₀≥1 gives E[1_S ∑Z_j]≫μ(S)H₀, where μ is the auxiliary measure. Cauchy–Schwarz and (V) yield μ(S∩U_tail)≫μ(S)² with a constant independent of S. If the complement of U_tail had positive measure, take S to be the complements of its increasing finite approximations, that is, the complements of the first finitely many events in the tail. Then μ(S) stays positive and μ(S∩U_tail) tends to zero, a contradiction. Thus the union of every tail has measure one and almost every residue meets infinitely many distinct boxes. Events at the same h but with different f cannot occur together here since f<h. Distinct boxes have distinct markers.

For any T and any ζ>0, finitely many boxes now suffice so that the event “fewer than T distinct hits” has μ-measure <ζ. This event is a finite union of allowed classes modulo a fixed multiple M of 840. Each such class costs at most O(X/(Φ(M)(log X)^(3/2))) by (U), with an absolute constant for sufficiently large X after fixing M. There are fewer than ζ Φ(M)/Φ(840) classes. Compared with (L) at 840, the relative exceptional fraction is O(ζ). Let ζ decrease to zero. This transfers the conclusion to P without assuming an asymptotic distribution law for shifted primitive norms. To work instead among all primes 1 mod 840, omit the −1 exclusions, use Φ=φ in this section and the fixed-modulus prime number theorem in place of (U) and (L).

Finally w_j=min(1,ε/j) gives the stated example because W≤εL/(4j), √h≥L and log h≤4j. The same argument permits additional iterated logarithms whenever the corresponding sum of widths still diverges.

## 6. Sanity checks and limitations

For 1≤m≤80 and 1≤a,D<120, among the tuples with R_q<√q, direct integer enumeration found 9520 diagonal cases, 8546 off-diagonal cases with r=0, and 3978 off-diagonal cases with r>0 after orienting D>a. No other case occurred. The q>8p bound was also checked over m=1,…,29, a=1,…,99, b=1,…,24, D running through every divisor of a+b. Neither check substitutes for the proofs.

The theorem concerns a specific marker size and modular-inverse residue restriction. It does not imply anything like an effective uniform upper bound on the smallest marker, a complete proof of Erdős–Straus, or an unprecedented computational verification. In particular the use of increasingly large but fixed moduli in section 5c proves an almost-all statement, not a bound for a particular prime. The difference between a convergent and divergent window condition at all D is not settled here.
