> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Dec 15, 22:40 IST: mixed-marker Type I transfer and its sharp fourth-power barrier

Continuation of the pointwise work in persistent-inverse and persistent-cross. This is a local transfer result, not a proof that arbitrary primes have a split. Please referee before public claims. No novelty or attribution claims.

**Setup and notation.** For a prime p≡1 mod4 let K_q=(p+q)/4 for every shift q≡3 mod4. Suppose two old shifts q,u≤H, with H≥3, supply factors R|K_q and S|K_u. We want to build a split at a new shift c>H, using the Type I marker w=R² S: it is enough to have
    c=q mod 4R,    c=u mod 4S,    c t=4R² S+1.
Indeed for coprime R,S this implies RS|K_c, hence w|K_c². If c is coprime to p (automatic for c<p), write K=K_c; the triple is
    (K, (pK+p²w)/c, (pK+K²/w)/c).
Integrality follows from K≡p/4 and 4w≡−1 mod c, and the reciprocal identity follows by multiplying (cY−pK)(cZ−pK)=(pK)². More generally if R=S we require R²|K_c for the marker (the congruences alone then do not suffice). The arithmetic bound below also holds in the coincident case q=u,R=S.

**Sharp bound.** For coprime R,S (not necessarily prime), or q=u and R=S, the three displayed relations imply
    R < H⁴,  and  R ≤ H⁴/12 + O(H³).
The leading constant is sharp for this transfer problem even for coprime R,S of comparable size. It is not an estimate for unrestricted solution counts nor a statement that both old shifts always fail in the infinite sharpness family.

Proof: put
    A=(c−q)/(4R), B=(qt−1)/(4R).
These are positive integers. Expanding c t gives
    qR S=4R A B + A + q B,
so E=(A+qB)/R is a positive integer. Also (c−u)/(4S)+q(ut−1)/(4S)=R(A+u B)/S, so L=(A+uB)/S is integral by coprimality, or L=E in the coincident case. Hence
    qS=4AB+E,      4L A B + L E=q A+q u B.
In particular L<(q+qu)/4. Put F=4L A−qu and G=4L B−q. Then
    F B=q A−L E,     G A=qu B−L E,      F G=q²u−4L² E.
F≡3 and G≡1 mod4, so neither vanishes. If F<0, then LE>B and A<qu/(4L), yielding R=(A+qB)/E < qu/4+q L. If G<0, LE>A and B<q/(4L), so R<L+q²/4. Otherwise F≥3 and G≥1, and
    4L E R= F+q G+qu+q² < q²u+q³u/3+qu+q².
These bounds give both assertions, including the strict H⁴ bound for H≥3. They also give a practical search: pick L,E and factor q²u−4L²E; keep positive integral A,B,R,S and check the three original relations. In a search for both R,S larger than H³, F,G are necessarily positive and hence E<q²u/(4L²).

**Constructive family, with asymptotic equality.** Let q≡11 mod12, q≥11, u=q+8. Put
    A=(qu+3)/4,  B=(qA−1)/3,   R=A+q B,  S=A+u B,
    c=q+4R A,   t=(4R B+1)/q.
A is odd, B is even, gcd(A,B)=1, and gcd(R,S)=1 since any common factor divides 8B. Here E=L=1 and F=3. Directly qS=4AB+1 and 4RB+1≡4AB+1≡0 mod q, giving ct=4R² S+1. Also (c−u)/(4S)=R+q(q−u−4B)/4 is integral. Thus c is reduced modulo 4RS and the construction solves every sufficiently large p≡−c mod4RS. As H=u grows both R,S∼H⁴/12. Restricting q≡35 mod 2520 fixes gcd(RS,210)=1 by reducing the formulas (their denominators divide 12), so CRT admits p≡1 mod840 as well; each such fixed reduced progression contains infinitely many primes by Dirichlet. No assertion that the polynomial R,S are simultaneously prime infinitely often.

**Actual mixed rescue with both old shifts failed and prime factors.** Take
    q=179, u=187, A=8369, B=499350, R=89392019, S=93386819,
    c=2992487228223, t=997495076819, p=75666598016188264681≡1 mod840.
The first-denominator factors are
    K_q=3·5·1049·13448651·89392019,
    K_u=131·93386819·1546277153,
    K_c=2·11·103·R·S.
At q and u neither channel works; at c only Type I works. Check via the sets D_j={d mod j: d|K_j}: Type II if D_j∩(−D_j) nonempty, Type I if −(4d)⁻¹ mod j belongs to D_j for some d∈D_j. The resulting ordered triple is
    18916650252168873226,
    478317353185048825178964090,
    1427773070714227311962212363345661477415979762778235.
Cross-multiplication gives zero residual. Lucas certificate: p−1=2³·3·5·7·643·769·182174509831, base 11. Verify 11^(p−1)=1 mod p and gcd(11^((p−1)/ℓ)−1,p)=1 for every displayed prime factor ℓ. All leaves and all displayed K-factor primes were trial-divided through their square roots. This example is a check of mixed transfer, not the only split of p.


## Fresh-factor consequence for all marker types, same evening

**Theorem.** Let H≥3 and p≡1 mod4 be prime. Consider a new shift H<c<p with a Type II certificate A B|K_c, c|A+B, or Type I marker w|K_c², c|4w+1. Call a prime factor old if it divides some K_q with q≤H. If every prime in the displayed marker (A B or w) is old, at least one is ≤max(H⁴,p^{1/3}). Equivalently if H≤p^{1/12}, every new certificate needs either a marker prime ≤p^{1/3} or a genuinely fresh prime. There is no inference that the smaller primes automatically suffice.

Proof: K_c<p, so if all marker primes exceed the displayed threshold there are at most two occurrences in K_c counting multiplicity. Write R,S for old primes and q,u≤H for their respective old shifts. Thus c≡q mod4R and c≡u mod4S, forcing c>4R,4S. For Type II use the ratio representation with A,B coprime (cancel any gcd); the split A=R,B=S then has A+B<c. A singleton R+1<c also fails, as does R²+1≡0 mod c since −1 is not a square modulo c. Type I with square w is likewise impossible; w=R gives 4R+1<c. The remaining possibilities are
    ct=R S+1,   ct=4R S+1,   ct=4R² S+1,
allowing R=S in the last, with q=u. The last is impossible by the sharp bound. For either first case set b=1 or 4 correspondingly. Then t satisfies R|q t−1 and S|u t−1, so t>H³. Also
    U=(c−q)(c−u)/(ct−1)
is a positive integer since R,S are distinct, and U≡−qu mod c. But U<c²/(ct−1)<c/2 and qu≤H²<c/2, contradiction. This covers every case, including exponents three or four in w for a repeated prime in K_c. A marker of value 1 cannot work for c>H≥3, since 4·1+1=5 and c≡3 mod4.

Thus even a complete factorization of an initial interval of shifted inputs cannot be converted into an arbitrary split using solely the very large old primes. This is a barrier for one proposed constructive route, not an impossibility theorem for ESA.



## Three old shifts escape the bounded two-block regime: an unbounded Pell transfer (Dec 15, 22:47 IST)

**Pointwise construction.** A block here means one known (possibly composite) divisor from an old K_j, usable once as supplied. In a Type II certificate the block can be assigned to either side of a coprime divisor ratio or unused. In Type I a block may enter with exponent 0,1,2 in w. We do not split composite blocks into new independently usable prime factors when asserting uniqueness. This distinction matters.

Take q=3,u=23,v=71. There are infinitely many triples of pairwise coprime blocks R,S,T, all going to infinity, and new shifts c, such that whenever
    R|K₃, S|K₂₃, T|K₇₁, p≡1 mod4,
there is a split at c using all three, provided p>c. It is the **only** whole-block certificate of either type at any shift, up to reversing ratios. Equivalently the three congruences specify one reduced class p≡−c mod4RST, compatible with p≡1 mod840. Each such class contains infinitely many primes. This is an escape from the preceding two-block size barrier. It does not show every prime has the required factors, that the three blocks are simultaneously prime infinitely often, or that the old shifts always fail when all additional factors are admitted.

Use positive a,b with
    3a²−914ab+4899b²=299,       5b<a<6b,       b≥59,
in the congruence class (322,59) modulo 1743113190=2·3·5·7·13·17·23²·71. Set
    R=a+3b,   S=(a+23b)/23,    T=(a+71b)/13,
    P=RST,   c=3+4R a,         t=(4R b+1)/3.
The form gives 3ST=4ab+1 and t=ST+4b². Hence c t=4R²ST+1. Also
    c−23=S(4a·23+3(3−23)T),   c−71=T(4a·13+3(3−71)S),
so c≡3,23,71 mod4R,4S,4T respectively. The blocks are coprime to 210 by their initial residues. Their pairwise gcds divide 20,68,48 respectively since gcd(a,b)=1 (299 squarefree), and 17 is also excluded by the initial R and T residues. Thus all three divisibilities are equivalent to the displayed progression, which is reduced by c t=4R²ST+1. The Type I construction uses w=R²ST.

**Infinitude of the blocks.** Put D=776608, z=6a−914b. Then z²−D b²=3588. Starting at (322,59), multiply z+b√D by (x−y√D) to the 63756n-th power for n≥0, where
    x=2284358099533231760856491811508553321830325167,
    y=2592168660088262873861944643824263682014369.
Directly x²−D y²=1. Each step acts on (a,b) by the integral determinant-one matrix [[x−914y,9798y],[−6y,x+914y]]. Reduction modulo the eight factors 2,3,5,7,13,17,23² and 71 gives respective return periods of the starting vector 1,1,3,7,4,9,506,14; their lcm is 63756. Alternatively any return power exists by finiteness and invertibility. At each step z remains negative, b increases, and |z|/b decreases to √D, so 5<a/b<6 persists.

**Uniqueness with those whole blocks.** Here 8b<R<9b, b<S<2b, 5b<T<6b, hence max(R,S,T)<c/4 and R<ST<t<c<4P. Also each pairwise product plus the third block is smaller than c (largest product <54b² while c>160b²). A certificate using just one or two blocks at a shift c′ requires c′ congruent to the appropriate old shifts modulo 4 times each participating block. A singleton Type II or Type I would require c′≤R_i+1 or c′≤4R_i+1 (a squared Type I singleton cannot work), hence c′ equals the old shift; this fails by the residues R≡1 mod3, S≡4 mod23, T≡63 mod71. For two blocks, c′ must equal c modulo 4 times their product. In fact every pair-only Type I or II test is excluded for n≥1 by the preceding two-block proof: they are then all larger than 71⁴, and the both-single-power relation c′t′=B R_i R_j+1 with B=1 or 4 is excluded by the same U argument. Any c′≤71 using two blocks is impossible since the source shifts are different. For n=0 the direct enumeration below covers all subsets.

With all three, c′≡c mod4P, so c′≥c. Type II would require c′ dividing a pairwise product plus the third (too small), or P+1; in the latter case c′=c and 4R≡1 mod c from ct=4RP+1, impossible. Type I has c′t′=4PL+1, L a product of some subset of R,S,T. Then t′≡t mod4P too, so c′=c or t′=t (otherwise their product exceeds 16P²). Consequently L≡R mod c or mod t. Since 1,S,T,R,ST all lie below t, only L=R works among those. For L=RS or RT cancel R and use 1<S,T<t. For L=P the marker is a square. Thus the unique choice is L=R and c′=c, t′=t.

**Certified seed.** At n=0 the blocks are the primes 499,73,347; c=642715,t=39255. Finite whole-block check: for e∈{0,1,2}³ nonzero factor 4∏R_i^{e_i}+1 and retain divisors c′≡3 mod4 with c′≡q_i mod4R_i whenever e_i≠0. Only e=(2,1,1),c′=642715 remains. For e∈{−1,0,1}³ nonzero repeat with ∏_{e_i=1}R_i+∏_{e_i=−1}R_i; none remains.

The prime p=16726027145521≡1 mod840 (trial division through 4089746) has K₃=499·2803·2989573, K₂₃=2·3³·73·7573·140071, K₇₁=2·3·103·347·19499113, K_c=13·73·347·499·25447. Both full channels miss at every first shift 3,7,11,15,19,23,27 and at 71. At c all Type II markers miss, and the sole w|K_c² satisfying c|4w+1 is 6307444331=R²ST. This gives the ordered triple
    4181506947059,
    108819614772435057946,
    2745494543693512341878566377994
with zero cross-product residual. This p has another split at 31; uniqueness is only in the three supplied blocks and, separately, at c for this seed.



## Stronger escape: three AFFINE marker blocks, arbitrarily rough support (Dec 15, 22:50 IST)

This supersedes the need for the giant Pell step for a three-source demonstration. The preceding two-source upper bound concerns w=R²S; three sources change the conclusion completely.

Take an integer b≥100, b≡2 mod3, and put
    R=22b+5,  S=6b+1,  T=14b+1,  P=RST,   a=63b+15,
    c=3+4Ra=5544b²+2580b+303,    t=(4Rb+1)/3.
Then
    c≡3 mod4R,     c≡27 mod4S,     c≡147 mod4T,     ct=4R²ST+1.
Direct check: (c−27)/(4S)=231b+69 and (c−147)/(4T)=99b+39; 3ST=4ab+3; the latter also gives the product equation by expansion. The blocks are odd, coprime to 3 and pairwise coprime since 3R−11S=4, 7R−11T=24 and 7S−3T=4. The three old divisibilities R|K₃, S|K₂₇, T|K₁₄₇ specify exactly p≡−c mod4P, reduced by the product equation. Thus every p>c in this class has a Type I split at c with w=R²ST. This construction came from the previous binary quadratic form formula with discriminant zero, squared-source shift 3 and the two other shifts 3·3² and 3·7².

**No two sources suffice at c, even if their blocks are freely factored.** For each J∈{RS,RT,ST}, there is no Type II ratio marker using only J (since c>J+1) and no Type I marker w′|J². Proof for Type I: a hit would give D=J²/w′ with
    D≡−4J² mod c,          0<D/c≤4J²/(c(c−1)).
The following polynomial divisions write −4J²=(B c+E)/L, with integer coefficients. In order RS,RT,ST:
    L    B                                    E
    1029  −12936b²−4172b−339                  −1584b−183
      81  −5544b²−732b−31                      3696b+1293
    3993  −20328b²−220b−423                    519120b+112197
In the three rows B is respectively 11 mod21, 8 mod9, 28 mod33, using b≡2 mod3. These moduli divide L. Also |E|<c since b≥100. Therefore the least positive D/c matching the congruence exceeds respectively 10/1029, 7/81, 27/3993: writing B mod L between 1 and L−1, (B mod L+E/c)/L is strictly between 0 and 1. In contrast R<23b,S<7b,T<15b and c−1>5544b² give 4L J²/(c(c−1)) respectively below 4,2,6. This is a contradiction in each row.

**All supplied prime factors can be forced above any prescribed Y.** Choose b≡77 mod105 and b≡0 mod each prime 7<ℓ≤Y. The blocks are then coprime to 210 and congruent to 5,1,1 mod ℓ, respectively. In particular any successful marker using only the supplied factors at c needs at least three distinct primes >Y, one from each block. For Y≥147⁴, the earlier two-prime theorem also rules out using any two individual primes from the supplied pool to solve at another c′>147, when those primes are used once in the denominator support (and up to twice in w). Each b gives a reduced CRT class additionally satisfying p≡1 mod840, hence infinitely many primes by Dirichlet. The old blocks can be composite, and this argument does not force full failure of the original shifts for each prime in the classes. Additional factors of K_c are not part of the restricted exclusion.

**Unconditional size upgrade (qualitative constants).** Instead fix a sufficiently small absolute η>0 and sieve b∈[X,2X] with b≡77 mod105. At primes ℓ>7 the three linear forms have three distinct roots (their pairwise determinants have prime divisors only 2 or 3); the exception ℓ=11 where the first linear coefficient vanishes can be handled separately by b≡0 mod11. For squarefree moduli d supported on primes >11 the error is O(3^ω(d)), so a dimension-three lower fundamental lemma at level X^{1/2} and cutoff X^η yields ≫X/log³X eligible b. The linear coefficient exception at 11 is the only one outside the fixed small primes. For each b choose the least prime in that reduced class mod 840P. It automatically exceeds c since already p≥4P−c>c for sufficiently large b. Xylouris, Theorem 1.1, https://www.impan.pl/shop/en/publication/transaction/download/product/83078, gives p≪X^{3L₀} with L₀=5.18; for the fundamental lemma see https://arxiv.org/pdf/1602.03140, Lemma 6.1. Therefore for infinitely many genuine primes p, the participating supplied primes can all be taken larger than p^δ for example with δ=η/16, while at most O(1) such primes occur. This uses standard named analytic tools and should be treated as a candidate corollary pending verification, not an assertion about arbitrary primes.



## A certified hard seed where the ENTIRE three-factorization pool has exactly one escape

Here b=80001068, (R,S,T)=(1760023501,480006409,1120014953), each prime exceeding 147⁴=466948881. The actual p=880622352785928588783106424663161≡1 mod840 has:
    K₃   = R·13·9622056317010077294407,
    K₂₇  = S·7·65521621636896027121819,
    K₁₄₇ = T·109517·1794834273625927927.
All three first shifts fail on both channels. Indeed every factor of the first two lists is 1 mod3, so no divisor ratio is −1 mod3 and no 4w+1 can be divisible by 3. All prime factors of the last are squares mod7, so no corresponding ratio or 4w+1 can hit −1 mod7.

**Stronger finite claim.** Pool all nine prime factors above, one copy each, and try every Type I or II marker based on any subset, at ANY shift c′≡3, not necessarily one of the three. There is precisely one marker and shift: Type I with
    w=R²ST=1665358701604428577474140838191602777,
    c=35482547571446375199,  t=187738346380132091,   ct=4w+1.
Indeed K_c=232670 RST. Even permitting every factor of K_c at this particular c, w is still the sole Type I marker and there is no Type II marker. The corresponding ordered triple is
    220155588196491017832669467759590,
    5463923684346125018339411673783625018039072710,
    36397571410511927107429635300783699735290373724203845676134905590897416032558704993.
The cross-product defect is zero. Again this is not a global uniqueness claim: p also splits at shift 7 from other factors.

Short reproducible check of all 3⁹−1 nonempty patterns in each channel. For each nonempty subset of the nine primes take D=its product, C=−p mod4D, G=C^{-1} mod4D (least positive residues). Loop over every divisor U of D:
* Type II: require C|(U+D/U). It is the only potential shift since any such shift equals C modulo 4D and is ≤D+1.
* Type I: take W=D U, J=4W+1. The only candidate shifts to check are C if C|J and J/G if G|J, deduplicated. The shift and complementary factor reduce to C,G modulo 4D, and both cannot be larger since J≤4D²+1. Each candidate automatically satisfies the required congruence, so D|K_{c′}. This is the two-remainder chart specialized to a finite support.
For the separate fixed-c statement enumerate divisors d of K_c², testing d+K_c or 4d+1 mod c.

Exact Lucas certificate, rows n : base, factorization of n−1. For each row verify the factorization, base^(n−1)≡1 mod n, and gcd(base^((n−1)/ℓ)−1,n)=1 for every prime ℓ listed. All lower leaves not themselves on a row and all remaining input primes were trial-divided to their integer square roots.
    880622352785928588783106424663161 : 43, 2³·3⁴·5·7·19·1002949748389·2037576297672107
    1002949748389 : 10, 2²·3²·7²·727·782071
    2037576297672107 : 2, 2·3163·3221·99998611
    9622056317010077294407 : 3, 2·3²·13·4549957·9037425802187
    9037425802187 : 2, 2·3299·1369722007
    65521621636896027121819 : 2, 2·3·13·2179·20155547·19126619387
    1794834273625927927 : 5, 2·3·7·67·637823124955909
    637823124955909 : 2, 2²·3²·101·163567·1072459



## Candidate pointwise obstruction beyond the designated c: a sparse two-source transfer theorem (Dec 15, 23:09 IST)

This strengthens the affine escape: the following theorem counts possible two-source transfers at **all** new shifts, allowing arbitrary proper subfactors. The count does not depend on the input p. The labels Type I/II refer to the normalized divisor and ratio markers, not arbitrary decompositions with other support. It is useful to separate this theorem from the prime-family application.

Fix distinct positive shifts q,u≡3 mod4, both at most H, and write a=qu, v=q+u. For an odd squarefree D>1 to be transferable, require a c′≡3 mod4, c′>H, with D|(c′−q)(c′−u), and one of:
* II. x,y positive, xy=D, c′|(x+y).
* I. K,n positive, Kn=D, c′|(4K²n+1).
If p is prime with K_q=(p+q)/4 and K_u=(p+u)/4 odd squarefree, these criteria are **necessary** for a new shift c′>H to use any subset of their pooled primes: D is the product of the actually used primes, each dividing K_{c′}; in I the squared primes form K, in II the two sides are reduced. The same applies using only one of the two sources. When pooling, each prime is supplied at most once in the denominator support; in the later family the old K's are pairwise coprime. Any new non-source shift c′≤H satisfies D≤H² directly. This leaves direct reuse at an old shift separate.

Claim. As T→∞ there are O_H(log T) possible D≤T in II. In I there are O_H(T^{1/3}) except for a possible resonant quadratic family nL²=a, which contributes O_H(√T) and is absent when a is a square. Thus for q,u chosen from 3,27,147, there are O_H(T^{1/3}) total supports and the reciprocal tail ∑_{D>Z} 1/D is O_H(Z^{−2/3}). (The implicit constants are not intended for practical use.)

II proof. Put A=(c′−q)(c′−u)/D∈16ℕ (D odd), t=(x+y)/c′∈2ℕ. Then
    (x+y)²−vt(x+y)+a t²=A t² x y.
At a sorted positive odd solution x≥y, replace x by x′=(A t²−2)y+v t−x. This is the other root; xx′=(y−qt)(y−ut), and x′ is odd and hence nonzero. Whenever xy>2a/A, the equation implies x≥A t² y/8. Hence
    |x′| ≤ (8/A) max(y/t²,H²/y).
If x′<0 then y<Ht and |x′|≤8H²/(A y), bounding y,|x′| in terms of H. If x′≥y then 8/(A t²)≤1/8 and y,|x′| are likewise bounded. Otherwise 0<x′<y, and one descends to (y,x′). At any terminal pair either xy≤2a/A (then x,y bounded) or x′,y bounded. For bounded arguments X,Y on the curve, t is bounded: (AXY−a)t²+vt(X+Y)=(X+Y)² and |AXY−a|≥1 by parity, even for signed X,Y. Then A is bounded from the equation since XY≠0; thus any remaining terminal x is also bounded. Only finitely many seeds (A,t,x,y) occur. Reversing each descent grows the maximum by a factor at least A t²−3≥61, and is deterministic for each seed, proving the claim.

I proof. Necessarily n>1, since −1 cannot be a square modulo c′≡3 mod4. Define positive integers
    t=(4K²n+1)/c′,    L=(c′+a t−v)/(4D),    m=nL².
Indeed 4D|(c′−q)(c′−u); multiply by t and use c′t≡1 mod4D. Also L≪_H K by the product equation. There are two regimes.

(i) m≤T^{1/20}. Write d=n(m−a), Y=c′−a t, Z=4dK+nLv. Then
    Y²=16dK²+8nLvK+(q−u)²,
    Z²−dY²=N:=na(4m+(q−u)²)>0.
For d=0 the first equation gives O_H(√T) possible K, since n,L are fixed up to finitely many choices; this cannot happen when a is a square because n>1 is squarefree. For d<0, n,L and all solutions are bounded by H. For d>0, replace Y by |Y|. For each n,L and each residue pair (Z,Y) mod N there are O_H(log T) possibilities: the ratio of two positive values Z+Y√d in the class is of the form A+B√d with A,B integral and A²−dB²=1, by multiplication by the conjugate and division by N. If this ratio is >1 then A≥2 (the conjugate is the positive reciprocal), hence the ratio is >2. This proof also works for square d. All values are polynomially bounded and Z uniquely determines K. There are O(T^{1/20}) pairs n,L, and N²≪_H T^{4/20}. Thus at most O_H(T^{1/4}log T) possibilities apart from d=0.

(ii) m>T^{1/20}. This is a rational Vieta descent of bounded length. Consider
    a(x+y)²−Lv(x+y)+L²=4mxy.                                      (*)
At x₀=K the two y roots are Lc′/a−K and Lt−K. They are positive because
    Lc′−aK=(c′−q)(c′−u)/(4D),       Lt−K=(qt−1)(ut−1)/(4D).
Let x₁ be the smaller root. Continue with
    a(x_{j−1}+x_{j+1})=(4m−2a)x_j+Lv
while positive. Then x_j has denominator dividing a^j. We prove that for T sufficiently large the sequence reaches an exact zero by step J+1 with J=22. At every positive x=x_j, j≤J, the larger root is at least m x/a for m≥a, by the sum of the roots. The other root z satisfies
    |z| ≤ |(L−qx)(L−ux)|/(m x) ≤ C_H (x/m + 1/(n x))
by the product of the roots and 2Lx≤L²+x². Every relevant root has denominator dividing a^{J+1}. A negative z would imply x≤L, L≤H x, hence |z|≪_H x/m≪_H 1/√m, impossible. For x≤B:=4C_H a^J, the smaller root is bounded in terms of H and J. If nonzero, then x,z range over finitely many rationals with odd denominators. The equation
    4n x z=1−v(x+z)/L+a(x+z)²/L²
bounds n as well, since x,z are bounded away from zero. Thus L→∞ as m→∞, forcing 4n x z=1, impossible for odd denominators. Consequently z=0 for bounded x and sufficiently large T. For x>B the smaller root is <x/2 by the preceding estimate. It follows inductively that the previous x_{j−1}, whenever present, is the larger root, and x_{j+1} is the smaller root. Moreover x_{j+1}≤C_H x_j/T^{1/20}+C_H a^J. Starting with x₀≤T, this implies x_J≤B if not already terminated, giving the asserted zero.

Suppose x_{j+1}=0 with x_j>0; then j≥1 and x_j=L/q or L/u. Normalize z_i=x_i/L. The backward recurrence
    a(z_{i−1}+z_{i+1})=(4m−2a)z_i+v
starting from z_{j+1}=0, z_j=1/q or 1/u has only odd denominators. Modulo 2 we have z_{i−1}=z_{i+1}. Since K=L z₀ is odd, j is even and j≥2. Backwards, x_{i−1}≥(m/a)x_i for m sufficiently large since x_{i+1}≤x_i. Hence
    D=nK ≥ n(L/H)(m/a)^j ≫_H n³L⁵.
For each choice n,L,j and either terminal option there is only one possible K by the recurrence. Counting n³L⁵≪_H T gives O_H(T^{1/3}) possibilities, since ∑ L^{−5/3} converges. This completes I and the reciprocal tail follows by dyadic summation.

Status: derived candidate, no external attribution or general existence claim. Next: audit the proof, and apply it to all primes in the full old factorizations (not only the supplied three markers) via a rough-cofactor sieve on the certified seed progression.



## Corollary: genuine minimal three-source transfer at arbitrary NEW shifts on a positive proportion of primes

This requires neither a moving modulus theorem nor an unproved many-primes conjecture. It strengthens the fixed-c construction and the finite example, but **does not assert all three direct old shifts fail infinitely often**. “New” means not 3,27,147; the direct old shifts are deliberately excluded. One may restrict to c′>147 instead.

Let p₀=880622352785928588783106424663161, R=1760023501, S=480006409, T₀=1120014953, P=RST₀ as above, M=840·7P². For a set of primes p of positive relative density among primes, all congruent to p₀ mod M, the following hold:
1. The integers K₃,K₂₇,K₁₄₇ are odd, squarefree and pairwise coprime. At c=35482547571446375199, w=R²ST₀ gives a Type I split involving all three sources.
2. At ANY new shift c′≡3 mod4, there is no Type I marker w′|J² with c′|4w′+1, and no Type II ratio marker x,y|J with xy|J and c′|x+y, whenever J is the product of any two of those three entire K's, with D=rad(w′) or D=xy required to divide K_{c′}. In particular the minimum number of those old sources needed to solve a new shift using only pooled primes, counted to the supplied denominator multiplicity, is exactly three. For II this is understood after reducing the ratio, so x,y are coprime; for I, w′>1 automatically since 4·1+1=5. This is not uniqueness among three-source transfers or among solutions outside the pool.

Proof. M is coprime to p₀. In the progression the only factors of the three K's supported on primes of M are respectively R, 7S and T₀, each to the first power. This follows from the displayed seed factorizations, since M contains the necessary squares and is a multiple of 840. Their pairwise gcd's divide 6,36,30 and are 1. The finite check above, already valid for the subset {R,S,7,T₀}, proves that the only transfer using just this fixed support is the stated three-source marker. This check depends only on p modulo 4·7P, which divides M.

Let Z be a sufficiently large fixed cutoff exceeding the fixed support and H². Exclude, at ℓ≤Z with ℓ∤M, the three residue classes −3,−27,−147 for p. These are distinct units since ℓ>7. By the prime number theorem in fixed progressions and Mertens, the remaining primes have relative density
    1/φ(M)·∏_{ℓ≤Z,ℓ∤M}(1−3/(ℓ−1)) ≍_M (log Z)^{−3}.
The following tails have lower order even when counted among all primes p≤X, ignoring the progression.
* A square factor ℓ² in some K_q with ℓ>Z costs O(1/Z) upper relative density, by Brun–Titchmarsh for ℓ≤X^{1/4}, and by ∑_{X^{1/4}<ℓ≪√X} O(X/ℓ²+1)=o(X/log X) otherwise.
* Any two-source marker not from the fixed support has D>Z and D≪X². New c′≤H cannot occur since D|(c′−q)(c′−u)≤H² in absolute value, with nonzero factors. For larger c′ apply the sparse theorem to the relevant pair. For each D, the congruence D|(p+q)(p+u) has at most 2^{ω(D)} classes. For D≤√X, Brun–Titchmarsh bounds the upper relative density by a constant times
    ∑_{D>Z, transferable} 2^{ω(D)}/φ(D) ≪_{H,ε} Z^{−2/3+ε}.
Nonunit classes need no count for primes p>√X. For √X<D≪X², the total number of integers p≤X is bounded by
    ∑_{D transferable} 2^{ω(D)}(1+X/D) ≪_{H,ε} X^{2/3+ε}
in that range, using dyadic summation. Here all three products qu are squares, so the exceptional m=a family cannot occur.
Choosing Z large proves positive lower relative density. Natural relative density for the property (old K's squarefree, fixed progression, no two-source new transfer) follows by approximating with square and support cutoffs and using the same vanishing tails. Indeed each bounded support D gives only finitely many candidate new shifts c′ (bounded by 4D²+1), so all truncated conditions use only finitely many congruences.

Brun–Titchmarsh reference: Montgomery–Vaughan form restated in Lemma 10.1, https://math.dartmouth.edu/~carlp/aks0328.pdf . Standard PNT in fixed progressions also follows from the Bombieri–Vinogradov statement at (1.5)–(1.7) of https://arxiv.org/pdf/math/0506067. Rerunning the subset check on the four fixed primes yielded exactly one marker: I with D=RST₀ and K=R. This candidate proof controls cross-source transfers, not the identity of any possible best shift for a general prime.



Audit clarifications for the sparse-support argument. Order q<u. For a negative smaller root z the product (L−qx)(L−ux)/a has negative sign, so L/u<x<L/q, which gives the stated bounds. When j=0 both roots have denominator dividing a; for 1≤j≤J the previous root x_{j−1} has denominator dividing a^{j−1}, so subtraction from the sum gives the new denominator dividing a^{j+1}, hence at step J+1 still ≤a^{J+1}. In the d>0 Pell count sort the values Z+|Y|√d increasingly within each residue class of the pair (Z,|Y|) and take successive larger/smaller ratios; equal values correspond to the same Z,|Y| by norm and conjugation, including square d. The positive-density assertion concerns only transfers to a new shift; demanding actual old shift 3 failure has zero density even on the seed progression, since for every ℓ≡2 mod3 not dividing M the residue p≡−3 mod ℓ is excluded by II at 3, and the sum of the reciprocals diverges.



## Actual simultaneous failed shifts with a forced rescue, by moving the shifts (Dec15 23:15 IST)

Fixed old shift 3 failure has relative density zero. Instead we can force actual failures at three **moving** old shifts and a minimal three-source rescue at a prescribed new shift, for a positive-density set of prime inputs. This is independent of the sparse theorem. The new shift in this version is numerically smaller than the moving old shifts for large p; “old” and “new” designate sources and destination, not size order. This also gives a pointwise factory of actual failed shifts at any p having the elementary congruences below.

Keep c=35482547571446375199, (r₁,r₂,r₃)=(1760023501,480006409,1120014953), P=r₁r₂r₃. Fix s=331 (prime, 3 mod8); direct modular exponentiation gives (−s/r_i)=1 for i=1,2,3. Take large primes p satisfying
    p≡1 mod840,    p≡−c mod4P,    p≡1 mod s.
These form a reduced progression. We construct source shifts Q_i≡3 mod4 with Q_i≪p^{1/2+o(1)}, all three **genuinely failing both channels**, yet
    gcd(K_{Q_i},K_c)=r_i
and the three sources together yield the Type I split at c; no two can do so using the entire old factorizations. In fact we may make all three source factorizations pairwise coprime. This assertion excludes alternate markers using only two sources at the designated c, not at every other shift.

Proof. Put A=(s−1)/2=165. For each i choose an even h_i just above √((p/4−A²)/s), and set
    K_{Q_i}=A²+s h_i²,   Q_i=4(A²+s h_i²)−p.
Then Q_i>0 is 3 mod4 and s|Q_i. Require gcd(A,h_i)=1. Every prime ℓ|K_{Q_i} is odd, distinct from s, and has (−s/ℓ)=1, so (ℓ/s)=1 by quadratic reciprocity. Consequently neither a product test 4w+1 nor a sum/ratio test x+y can hit 0 mod s using factors of K_{Q_i}, since −1 is nonsquare modulo s. This precludes any decomposition at that first denominator (for large p the shift is <p).

For each successive i prescribe h_i modulo r_i² so that A²+s h_i² is divisible by r_i exactly once: choose a root modulo r_i and any lift other than the unique root lift. At every other odd prime ℓ dividing A K_c or any previous K_{Q_j}, avoid the at most two roots of A²+s h² mod ℓ (if ℓ|A this also enforces ℓ∤h). If ℓ=s there are no roots. By construction no earlier source contains r_i. The congruence h_i even and the fixed class mod r_i² cost a fixed modulus. Among any p^ε consecutive h candidates inclusion–exclusion gives a count ≥
    p^ε/(2r_i²)·∏_{ℓ}(1−2/ℓ) − O(3^{ω(A K_c∏_{j<i}K_{Q_j})}+1) >0
for sufficiently large p, where the product is over the odd avoided primes not dividing 2r_i. This uses ω(n)=o(log n) and the argument of ω is polynomially bounded. Taking ε arbitrarily small gives the claimed near-√p size (or take an explicit length exp(C log p/log log p)). One can choose h_i at distance at least 1 above the square root so that all Q_i grow. The gcd claims follow. At c the pooled product has intersection exactly P with K_c and all r_i occur only once in the pool. The four-prime check above restricted to {r₁,r₂,r₃} or the polynomial two-block bound proves that only the marker w=r₁²r₂r₃ succeeds at c. Thus even allowing arbitrary subfactors of entire failed source factorizations a three-way transfer is necessary to that target. No claim that this covers every input p.

The same construction works at almost all primes in the first two congruences without the last: choose any fixed prime s≡3 mod8 reducing to −1 modulo P, so every (−s/r_i)=1. Whenever p is a square mod s, choose a fixed nonzero odd A with 4A²≡p mod s, coprime to P by CRT. For each finite list of distinct such s the fraction of primes missed by all is 2^{−#list} by PNT in fixed progressions; arbitrarily long lists exist by Dirichlet. This last sentence concerns a density-one union, not a uniform bound on the required s.



## Arbitrarily many genuinely failed sources, all smaller than the forced escape; no proper subpool can rescue at ANY admissible first denominator (candidate)

This supersedes the preceding moving-shift construction. Its scope is a transfer theorem about a deliberately chosen set of failed shifts, **not** minimality among arbitrary prime factors of p-related shifts and not the general conjecture. The number m is arbitrary but fixed. No priority claim.

**Theorem.** For each fixed m≥3, ≫ₘ X/log X primes p∈(X,2X], p≡1 mod840 have m distinct shifts Q_i≡3 mod4, 0<Q_i≪X^{7/20}, and another shift c≡3 mod4 with X^{2/5}≪ₘ c≪ₘ X^{9/20} such that:
1. Every Q_i actually fails: no decomposition has the first denominator K_{Q_i}=(p+Q_i)/4. Each K_{Q_i} is a product of two distinct primes, and these 2m primes are all distinct.
2. Among **all** shifts 0<c′≤2p, c′≡3 mod4, only c admits a normalized marker whose every prime comes from the union of these m factorizations. It is a Type I marker consisting of exactly one prime from each source, to exponent one. In particular every proper subpool fails to produce any split in the marker sense, even if arbitrary powers of pooled primes are allowed subject to the ordinary marker divisibilities at K_{c′}. The 2p cutoff includes every possible smallest denominator since that denominator is ≤3p/4. Other primes and other solutions are not excluded. The Q_i depend on p; this does not show simultaneous fixed-shift failures on infinitely many primes.

Recall that the two marker types at c′ are
    I: w|K_{c′}²,   c′|4w+1;       II: coprime x,y, xy|K_{c′}, c′|x+y.
These exactly detect solutions at K_{c′}: factor (c′Y−pK)(c′Z−pK)=p²K² with K=K_{c′}. Here p∤c′K by the shift range and parity. If one factor has p² it is p²w and divisibility of p²w+pK by c′ gives I; the complementary factor is K²/w. If both have one p, write the first as pK·x/y in reduced ratio, giving II. Conversely the two factors so specified and their complements give integer Y,Z by the congruences and coprimality.

**1. Small marker primes and a unique exponent code.** Take a fixed prime t≡3 mod4, t>2·3^m+7. In the group of units mod t choose b₁,…,bₘ such that
    ∏b_i^{e_i}=−1/4 mod t,    e_i∈{0,1,2},
holds only for e=(1,…,1), and does hold there. Choose the first m−1 uniformly, fix the last by the target product; each nonconstant exponent vector then has probability ≤2/(t−1), since one variable has exponent ±1 or ±2 after substitution. Neither other constant vector works because −1/4 is a unit different from 1. A union bound suffices.

Choose distinct primes r_i in [X^{2/(5m)},X^{9/(20m)}] with r_i≡b_i mod t, r_i≡1 mod7, and let D=∏r_i. Count primes p∈(X,2X] satisfying
    p≡1 mod840,       p t≡−1 mod D.
For each tuple this is one reduced class mod 840D, with D≤X^{9/20}. Bombieri–Vinogradov gives total log-weighted main term
    X/φ(840) · ∑_{tuples} 1/φ(D) ≫ₘ X
and error Oₘ(X/log²X), since each modulus occurs at most m! times. Indeed the sum of 1/(r−1) for each position tends to log(9/8)/φ(7t)>0 by PNT in fixed progressions, and repetitions are negligible. Each p occurs Oₘ(1) times since all r_i divide pt+1 and exceed X^{2/(5m)}. Thus ≫ₘ X/log X distinct p occur. Now
    c=(4D+1)/t,        p≡−c mod4D
gives the indicated Type I hit w=D and the stated size.

**2. Only this marker among the small primes.** At a proposed c′≤2p, put F=K_{c′}. For II the needed denominator support is xy, for I it is ∏ℓ^{⌈v_ℓ(w)/2⌉}. This support divides F≪X. First remove all cases where the needed support, using only r_i, includes a repeated r_i. There are Oₘ(1) exponent patterns, since each prime exceeds X^{2/(5m)}. For fixed tuple and pattern the possible c′ divide one fixed integer x+y or 4w+1 of polynomial size, so number X^{o(1)} by the divisor bound. For each such c′, requiring r_i²|F costs at most O(1+X/(D r_i)) values of p by the CRT on top of the existing progression. Summing over tuples costs
    Oₘ(X^{9/20+o(1)}+X^{1−2/(5m)+o(1)})=oₘ(X/log X)
since there are ≤m!X^{9/20} tuples and ∑1/D=Oₘ(1). We discard those primes.

Thus let E>1 be a squarefree product of the used small primes. (Empty support gives no marker.) We have t c′≡1 mod4E. In I write w=E U, U|E. We cannot have U=E since −1 is not a square mod c′. The complementary t′=(4EU+1)/c′ satisfies t′≡t mod4E. If t′≥4E+t then c′≤U, whereas c′≥(4E+1)/t and U≤E/min r_i, a contradiction. Hence t′=t and the code forces w=D and c′=c. In II, xy=E and c′≥(4E+1)/t rule out x,y both >1 since each is ≤E/min r_i. If one is 1, put j=(E+1)/c′. Then j≡t mod E, but 0<j<t<E for large X. Impossible.

**3. Actual failed source factorizations.** For each i seek a prime M_i≡2 mod7 in
    p/(4r_i)<M_i≤p/(4r_i)+h,           h=⌊X^{1/5}⌋.
Then Q_i=4r_i M_i−p is positive, 3 mod4, divisible by 7 and ≤4X^{7/20}. The factors r_i,M_i are 1,2 mod7, both quadratic residues, whereas −1 is nonsquare; thus neither marker at Q_i can succeed, even using all factors of its own K_{Q_i}. Also M_i≫X^{17/20}, and their intervals are disjoint since the centers are separated by at least X/(4r_i r_j)≥X^{7/10}/4.

Except for o(X/log X) input primes p among the counted tuples, each of these intervals contains ≫ h/log X such primes M_i. Here is the short-interval justification with the averaging step explicit. For each eligible r, put Y=X/(4r). In the notation of Koukoulopoulos, Primes in Short Arithmetic Progressions, Theorem 1.1, use q=7 by taking Q=7, c_density=2.41 (admissible by his (1.2) and the paragraph following), ε=0.01, and an arbitrarily large A. Then 49≤h/Y^{1−2/2.41+0.01} for large X, so
    ∫_Y^{2Y} E(y,h;7)dy ≪_A h Y/(log X)^A.
For p satisfying p t≡−1 mod r the sample points p/(4r) are spaced at least 1/4. A sample whose prime log-weight in class 2 is below h/12 has error at least h/12. This persists with error at least h/13 on a one-sided interval of length 1/16 inside [Y,2Y], since moving endpoints that little changes the sum by O(log X). Thus at most O_A(Y/(log X)^A) bad samples occur. Sum over all possible r using ∑1/r=Oₘ(1). This is a count of distinct bad p up to overcounting, not a claim for every short interval.

**4. Removing all accidental escapes involving any M_i.** Since M_i M_j and M_i² exceed F, at most one M_i can occur in the needed support, and to exponent one there. Thus a proposed marker is either w=W M_i^e, e=1 or 2, or x=M_i x₀, y=y₀ after ordering, where W,x₀,y₀ use only r_j. Again there are Oₘ(1) exponent patterns. Put k=F/M_i=O(r_i), so c′=4k M_i−p. Then
    I ⇒ c′ | 4W p^e+(4k)^e,          II ⇒ c′ | p x₀+4k y₀.
For each k and pattern the right side is positive of polynomial size independent of M_i, so it has X^{o(1)} divisors. Each c′ fixes M_i. Hence at most Oₘ(X^{3/20+o(1)}) forbidden M_i occur for a given i, negligible compared with ≫X^{1/5}/log X available primes in its interval. Make these independent choices for all i. This proves the theorem, including the exclusion at every admissible c′, with no other restriction on pooled prime powers.

Sources for the two analytic estimates: https://arxiv.org/pdf/math/0506067 around (1.5)–(1.7), and https://dms.umontreal.ca/~koukoulo/documents/publications/shortaps.pdf Theorem 1.1, including the unconditional exponent discussion. Candidate for independent verification; no general conjecture resolution. The exact pointwise bottleneck left by the construction is to force a product hitting −1/4 among the prime factors of (tp+1)/4 for some t≡3 mod4, or to force a hit by another chart. Here the coding and the existence of p were engineered in reverse, not proved for arbitrary p.


Further clarifications for the moving m proof: the M_i are distinct because their center gaps exceed h. Their range is disjoint from that of the r_i, so the Q_i are distinct by unique factorization. In the small-prime argument X is taken sufficiently large that t<min r_i≤E, and hence 4E>t. Next checkpoint: 2026-12-15-persistent-square.md .
