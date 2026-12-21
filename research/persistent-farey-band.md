# Closing the mixed transition band by a shifted lattice correlation (candidate)
16 December 2026, revision 2 (10:02 IST). The exact finite check caught and corrected a swapped a,c in the congruence of (6); use ax+cy, not its transpose, throughout the lattice argument. See the companion audit and executable check. This is a separate proof for review, not an Erdős–Straus proof, a priority claim, or a statement of independent referee approval. It is meant to accompany the rigidity, threshold and logarithmic-window notes. In particular it addresses the narrow M band explicitly left open in the logarithmic-window note. All logarithmic losses below have fixed, possibly enormous exponents. No ineffective lower bound on a prime factor of an individual coordinate is presumed.

## The counting result

Let L be large. Given fixed 0<θ<1, A>0 and κ≥0, consider **all** ordered positive integral data
  L² ≤ h=4mD < 4L²,    fQ=4mD²+1,    |Q−f|≤L,    D≥L^θ.
Then the proposed estimate is
  ∑ τ(h)^κ  ≪_{θ,A,κ} L² (log L)^(−A),                            (1)
where τ is the ordinary divisor function. The sum counts tuples with multiplicity. No primality, congruence on f or Q, or primitive condition is needed. The key issue is the range D,m≈L. At this size even the Weil bound on an individual modular hyperbola of modulus D² is insufficient by itself. The proof uses an integral positive binary form, shears chosen on average, and a second completion after a lattice shift.

We use only the prime-field Weil bound for additive sums of fixed-degree rational functions in one variable: away from the poles, a nonconstant rational phase with a simple pole has complete sum O(√p) with the constant depending on the degree. This follows also from the bounds in Cochrane–Pinner, “Using Stepanov's method for exponential sums involving rational functions”, https://www.sciencedirect.com/science/article/pii/S0022314X05000983 . The simple pole rules out an Artin–Schreier exception. In the applications there are at most two simple finite poles and possibly a linear part. Higher prime powers in relevant moduli are treated trivially after a separate exceptional-set count. Other standard inputs are CRT, Mertens, positive binary form reduction, Poisson summation and the elementary norm/divisor counts detailed below or in the companion notes.

### Removing divisor weights and the outer ranges

For any fixed power B, a small-divisor truncation is useful:
  τ(n)^B ≪_{B,δ} ∑_{d|n, d≤n^δ} τ(d)^{C(B,δ)}
for 0<δ<1. Split off the prime factors larger than n^δ, with multiplicity; their number is ≤1/δ. Group the rest successively into blocks of product at most n^δ, closing one when the next factor would exceed the bound. Each two successive blocks have combined product >n^δ, so there are ≤2/δ+2 blocks. Use submultiplicativity and the block of largest τ. Also ∑_{d≤Z}τ(d)^B/d is bounded by a fixed power of log(2Z) by the Euler product.

Consequently over all 4mD in our range, ∑_{m,D} τ(4mD²+1)^2 ≪ L²(log L)^C. Indeed in each dyadic rectangle at least one side has length ≫L, and 4mD²+1≪L⁴; truncate at d≤L^(1/2), taking δ small. For fixed D the linear congruence in m has at most one solution class per d. For fixed m the quadratic congruence in D has at most 2^ω(d) classes, since d must be odd and coprime to m. Sum the integer counts in the long side and then the O(log L) rectangles. Here ω counts distinct prime factors. Similarly ∑_{m,D} τ(4mD)^B ≪ L²(log L)^{C_B}, either by the same divisor argument or by multiplicativity bounds on the separate variables. Cauchy and the bound τ(4mD²+1) for the number of f show that the sum of τ(h)^{2κ} over all tuples, even without a gap condition, is ≪L²(log L)^{C_κ}. A second Cauchy therefore reduces (1) to the unweighted result with arbitrarily large saving in powers of log.

Put c=|Q−f|≤L, N=c²+4. The same truncation gives ∑_{c≤L} τ(N)^2 ≪ L(log L)^C: at odd prime powers the congruence has at most two roots, and for powers of two at most a fixed constant (divide c by 2 when necessary). Swap f,Q so f≤Q.
* For D∼T, f≪L√T. The number of roots of f(f+c)≡1 mod D² is ≪τ(D)√gcd(N,D²) by completing the square. This is section 3 of the rigidity note, retaining the divisor factor instead of replacing it by a small power. Majorize the square root by ∑_{g|N,g|D²}√g. If s is the smallest integer with g|s², then s≥√g, s|g and s|D. Summing τ(D) over D∼T divisible by s costs ≪τ(s)(T/s)log(2T). Thus for fixed c there are ≪τ(N)^2 log(2T)(T+L/√T) possibilities.
* For fixed c,m use (2f+c)²−m(4D)²=N. This costs O(τ(N)^2 log(2L)) by the rigidity note's norm argument: square m gives a factorization; otherwise the principal ideal divides (N), with at most τ(N)^2 possibilities, and positive generators of the same norm and ideal are separated by a fixed multiplicative factor. Their sizes are polynomial in L.

Choose an arbitrarily large desired logarithmic saving. After taking B large enough in terms of it, summing these two bounds disposes of L^θ≤D<L/(log L)^B and D>L(log L)^B, respectively. Thus it remains to treat m,D within fixed log powers of L.

### Parameter convention

Write H=√L and w=log H. In what follows “polylog” means ≤w^C for some fixed C, whose permissible dependencies are specified by the order of choices. Use X≲Y to mean X≤Y·polylog and X≈Y to mean both inequalities, for positive magnitudes. In the remaining range D,m≈H², f,Q≈H³ and |Q−f|≤H². The goal is O(H⁴w^(−A)) for any requested A>0, with constants allowed to depend on the initial outer-range exponents. The estimates below with freely chosen log savings are uniform for fixed earlier losses. No argument treats an arbitrarily late polylog loss as already absorbed by an earlier fixed saving.

## 1. A reduced lattice and the cost of exceptional coordinates

Every tuple has a representation
  F = [[f, 1],[1, Q]] = Nᵀ M N,    M=[[α,β],[β,γ]],   N=[U V],   U=(a,b)ᵀ, V=(c,d)ᵀ,
where M is a positive definite integral matrix, det M=4m, |det N|=D and U,V are primitive integer vectors. For example take M=[[4mf,−4mD],[−4mD,Q]], U=(D,f)ᵀ and V=(0,1)ᵀ, then reduce M by an integral unimodular change of basis. Primitivity holds since gcd(D,f)=1. We may assume |2β|≤α≤γ, so α≲H and γ≈H²/α. In this section c is now a coordinate, not the previous gap.

For a dyadic range of α write J=H/α up to a factor of two; 1/polylog≤J≲H. By M=N^(−ᵀ) F N^(−1),
  αD²=f d²+Q b²−2bd,   γD²=f c²+Q a²−2ac,
  βD²=−f c d−Q a b+ad+bc.
Consequently
  max(|a|,|c|)≈H√J,   max(|b|,|d|)≈H/√J,   |ab+cd|≲H²/J.             (2)
For the last inequality use |β|≤α/2, f≈H³ and |Q−f|≤H²; the error O(H·polylog) is also allowed by J≲H.

For each fixed N the number of possible M is
  ≲ 1 + gcd(D,b²+d²)/H.                                            (3)
Indeed the difference of two admissible forms sends U to an integer multiple of (d,−c)ᵀ, by primitivity of V and the equality of the cross terms; similarly for V. Thus the norm differences are Dt and Ds for integers |t|,|s|≲H with |t−s|≲1. The change in α shows D|d²t+b²s. For fixed t−s this bounds the count of t by 1+O(H·polylog·gcd(D,b²+d²)/D). The two norms and the cross term determine M.

The sum of gcd(D,b²+d²) over the N in (2) is O_ε(H^(4+ε)) per dyadic J. For fixed b,d not both zero and fixed signed determinant, the number of a,c in the box is ≲1+J·gcd(b,d), by the step size in the solutions of ad−bc=±D and the lower bound for max(|b|,|d|). Summing the gcd over D≲H² costs ≲H²τ(b²+d²), by expanding over divisors. Finally the sum of gcd(b,d) in a square of radius Z≥1, excluding the origin, is O(Z² log(2Z)) by grouping common divisors, also on the axes. This proves the estimate. Thus the second term of (3) costs only O_ε(H^(3+ε)) in total; small powers absorb all fixed logarithms.

When J is larger than a sufficiently large fixed log power, (2) counts at most
  ≲ H³√J + H⁴/J
matrices N. For instance if |c| is large fix a,b,c and count d in an interval of length ≲H/J^(3/2); the other case interchanges a,c. By (3) the entire skew range is negligible to the requested logarithmic order. We are left with |a|,|b|,|c|,|d|,α,|β|,γ ≲ H with fixed losses. We may now discard any exceptional family of N of size H⁴w^(−E) for sufficiently large fixed E, by (3). The same bound applies if a family is covered by an exceptional set of H²w^(−E) individual U or V, increasing E to pay for the other vector.
## 2. Choosing a good shear, not assuming a good prime

Use the shear (a,c)↦(a+rb,c+rd), leaving b,d fixed and changing M by the inverse basis transformation. All coefficients remain ≲H for 1≤r≤T=w^B₀ (integer cutoffs are understood), with B₀ fixed as below. We want a shear with:
  • both new first coordinates of magnitude ≈H and coprime;
  • their divisor functions and powerful parts bounded by fixed log powers;
  • a prime ℓ dividing the new a exactly once with w^B₁≤ℓ≤H^η.
Here the powerful part of n is ∏_{p^e∥n,e≥2}p^e. The exponent B₁ will be chosen arbitrarily late; η>0 is a sufficiently small fixed constant, independent of B₁. All other log losses up to selection of the shear are independent of B₁.

First, for **each** primitive pair of vectors, ≫T/log w shear choices make the first coordinates coprime if B₀ is large absolute. For each prime dividing D at most one residue of r is forbidden, by primitivity; other primes cannot divide both. For completeness, sieve first the primes ≤w². Put these primes with a forbidden class into bands w^(2·2^(−i−1))<p≤w^(2·2^(−i)), i≥0. Each band has sum of reciprocal primes bounded by an absolute constant C by Mertens, and its local surviving product is bounded below by an absolute c>0. Use the even Bonferroni upper polynomial P_i through degree b_i=B₂+2i (B₂ large even) and the lower polynomial L_i through degree b_i+1. Products use distinct forbidden indicators in the band. Writing I_i for actual survival, P_i≥I_i≥L_i, P_i≥0. Therefore
  ∏P_i − ∑_i(P_i−L_i)∏_{j≠i}P_j ≤ ∏I_i.
Under independent uniform residues at the primes, the relative mean of each error P_i−L_i versus P_i is ≤ C^(b_i+1)/(c·(b_i+1)!). Choose B₂ so their sum is <1/2. The independent mean of the displayed left side is ≫1/log w. Every monomial uses a squarefree modulus ≤w^C₀ for fixed C₀=∑_i 2·2^(−i)(b_i+1); the coefficient per modulus is O(1+log log w), as the primes and bands are specified. Replacing means by counts on r=1,…,T costs O(w^C₀(1+log log w)) by CRT. Choose B₀>C₀+3. There are O(w) primes dividing D, so those above w² exclude at most O(T/w+w) further r. This proves the claim.

Next, except at a negligible cost in N, for **every** r≤T the new a,c have magnitude ≈H, τ and powerful part bounded by fixed log powers. For fixed b,r the variable a+r b runs in an interval of length ≲H inside [−H·polylog,H·polylog]. The count of values of magnitude <H/w^C is O(1+H/w^C). For the divisor bound use ∑_{n≤Z}τ(n)≪Z log(2Z). A powerful part >w^C gives a square divisor s² with s>w^(C/3), since ⌊e/2⌋≥e/3 for e≥2; summing the multiples of s² in the enclosing range costs ≲H/w^(C/3). Count b and the other vector, and take a union over r≤T and both coordinates, increasing C sufficiently. By (3) the cost can be as small as required. We may choose B₁ larger than all these bounds' exponents so a prime ≥w^B₁ occurs only to the first power.

Finally almost all U, up to O(H²w^(−E)) exceptions for any specified E, have fewer than T/√w choices of r missing a prime in [w^B₁,H^η] dividing a+r b. This is uniform as to the exponent of the saving once B₁ is fixed and >B₀+3; the constant and starting H may depend on B₁. Here is the counting argument. Ignore b=0 at cost O(H·polylog). For any fixed k distinct shears from 1,…,T and fixed b≠0, each prime in the interval not dividing b forbids k distinct classes of a. Counting in the original enclosing a-interval, of length H times a fixed log power, the elementary upper sieve gives
  ≲ H (log w / w)^k,
where the loss in ≲ is just the original box-size loss, independent of k. Indeed Mertens bounds the local product by O_{B₁,k}((log w/w)^k), and omitting primes dividing b changes it by a bounded factor since there are O(w) such primes. The elementary upper sieve from section 2 of the threshold note applies with at most k classes per prime: take R=H^(1/12) for the squared divisor weights, and z=H^η with η<1/(100k). Then ∑ (k/p)log p≤k log z+O_k(1) leaves a fixed proportion in d≤R by Markov as before; |λ_d|≤d and the total counting error is O(R^6). We may also require η<1/100.

A U with at least T/√w misses supplies ≫_k (T/√w)^k ordered k-tuples of missed shears. Sum the upper bound over b and the at most T^k tuples and divide. This costs ≲H²(log w/√w)^k. Take k large according to E and the fixed initial losses, then η small. This proves the assertion. Since T/√w=o(T/log w), at least one of the coprime shears is good. The number of shears is itself a fixed log power; one may overcount transformed representations by this factor. Nothing here requires a moderate prime for each original vector or assumes independence of its shifted factors.

## 3. The balanced count after shearing

After changing column signs we can take a,c>0 and write σ=±1 for the cross term UᵀMV. Put q=ac, Δ=ad−bc=±D. Then a,c≈H, (a,c)=1 and τ(q) and its powerful part are polylog. We have ℓ∥a, w^B₁≤ℓ≤H^η. The transformed form obeys
  αac + β(ad+bc) + γbd=σ,
  β(a²+c²)+γ(ab+cd) = [(Q−f)ac+σ(a²−c²)]/Δ.
The second identity follows by writing M=N^(−ᵀ)F N^(−1) with the new σ. In particular
  |β+γ(ab+cd)/(a²+c²)| ≲ 1.                                        (4)
The first identity fixes α and requires
  cβ+γd ≡ σ b⁻¹ mod a,      aβ+γb ≡ σ d⁻¹ mod c,                   (5)
where the inverses exist by primitivity. All other restrictions can be discarded for an upper bound. For each fixed a,c we will bound the count of b,d,β,γ of magnitude ≲H satisfying (4),(5) by O(H² w^(−A′)) for any desired A′, once B₁ is chosen sufficiently large. A′ absorbs the number of a,c and any previous costs.

Partition the three ranges b,d,γ into boxes of side H/w^B₃. By (4) and the derivative bounds on its right-hand predictor, for each box β lies in an interval of length ≤H w^(−B₃+C) for a fixed C independent of B₃. There are at most w^(3B₃+C′) boxes, C′ fixed. Majorize each of the four intervals by smooth, nonnegative, compactly supported weights B(b), E(d), Z(β), G(γ) equal to 1 on it, of support lengths within a constant of those chosen (equal-length padded boxes may be used at the ends). All supports lie in [−H·polylog,H·polylog], with derivatives of order j bounded by H^(−j) times fixed log powers. The zero Fourier character of (5) costs at most the product of the four support lengths divided by q, summed over the boxes. This is ≤H² w^(−B₃+C″) with C″ independent of B₃. Fix B₃ large enough. For the other characters we are free to ask for an arbitrarily large further log saving per box; subsequent losses can depend on B₃.

### Exact dual identity

Use e_n(t)=exp(2πit/n), Fourier transform with negative sign, and
  K_n(u,v)=n^(−1/2) ∑_{z mod n}^* e_n(u z⁻¹+vz).
Expand (5) with characters u mod a, v mod c, using the left side minus the right side. The total weighted sum is exactly
  q^(−3/2) ∑_{t∈ℤ} Ẑ(−t/q)
    ∑_{γ,x,y∈ℤ : ax+cy+tγ≡0 mod q}
       G(γ) B̂(x/q) Ê(y/q)
       K_a(−σt c⁻²,c⁻¹x) K_c(−σt a⁻²,a⁻¹y).                     (6)
Inverses inside K are taken at its own modulus. To check the orientation, the β frequency is c²u+a²v mod q; Poisson there gives its integer lifts t. Thus u≡tc⁻² mod a, v≡ta⁻² mod c. For b, completion gives a^(−1/2)∑_r B̂(r/a−vγ/c)K_a(−σu,r); for d interchange a,c and u,v. Set x=cr−avγ, y=as−cuγ for the two completion indices r,s. Indeed ax+cy=q(r+s)−(a²v+c²u)γ, so their two congruences are precisely ax+cy+tγ≡0 mod q by CRT, and r≡c⁻¹x mod a, s≡a⁻¹y mod c. This proves (6), including the factor q^(−3/2).

The t=0 term belongs to the zero character already estimated (one can simply keep that character untransformed). Nonzero multiples of q are far in the tails. Smooth Fourier decay permits restriction to |t|,|x|,|y|≤H w^C with smooth cutoffs, to any prescribed logarithmic accuracy O(H²w^(−R)) for the remaining terms. Here and below C in a cutoff can depend on earlier weights and the requested accuracy, never on B₁. Details: for given t,γ, x lies in one class mod c, y in one class mod a. In dyadic ranges |x|≤X, |y|≤Y they have O((1+X/c)(1+Y/a)) choices. For all t≠0 the normalized product of K's is ≲√gcd(t,q), by prime CRT, the prime Weil bound when the first argument is a unit, and trivial bounds on powerful parts. Also ∑_{0<|t|≤T′}√gcd(t,q)≤2T′τ(q). The normalized weight in (6) is at most a fixed log power times the product of (1+|v|/(H w^C₁))^(−10) for v=t,x,y with C₁ fixed by the original supports and q; this uses the three Fourier transforms and q≈H². Summing the dyadic tails proves the truncation. In the retained ranges the weight normalized by q^(−3/2), and its fixed-order derivatives in x/H,y/H,γ/H, are bounded by polylog.

Exclude |t|<H/w^C₂ and gcd(t,q)>w^C₂ at any requested log saving by increasing C₂: the same estimates use ∑_{0<|t|≤T′, (t,q)>W}√gcd(t,q)≤2T′τ(q)/√W. Now |t|≈H and gcd(t,q) is polylog. Also discard t for which the lattice
  Λ_t={(x,y)∈ℤ²: ax+cy≡0 mod |t|}
has a nonzero vector of sup norm ≤H^(1/4). There are O_ε(H^(1/2+ε)) such t, since for each vector ax+cy≠0 by coprimality and a,c≈H, and its divisors cost H^ε. Each t costs at most H·polylog by the same bound. Hence this exceptional set has a power saving. The shortest-vector exception is important: it is not valid to assert that every dual lattice has a well-distributed supply of small shifts.
## 4. The two-dimensional correlation and its exceptional shifts

In (6) fix one remaining t. Separate ax+cy+tγ=j q, thus |j|≲1. Eliminate γ and write Λ for the coset ax+cy≡j q mod |t|. It has underlying lattice Λ_t of determinant |t| because gcd(a,c)=1. The weight now is a smooth W(x/H,y/H) supported in a square of polylog radius, with fixed-order derivatives bounded by polylog since a,c,|t|≈H. It includes the normalization in (6). The goal for this t,j is a bound H w^(−R) for any prescribed R after B₁ is chosen large enough.

Write a=ℓa₀. The first Kloosterman factor in (6) splits by CRT into a factor modulo ℓ, denoted P(x), and one modulo a₀. Since ℓ∤t the prime Weil bound gives |P|≤2 (any fixed bound would do). Denote the remaining product by
  F(x,y)=K_{a₀}(u₁,v₁x)K_c(u₂,v₂y),
where v₁,v₂ are units and (u₁,a₀)=(t,a₀), (u₂,c)=(t,c). All these gcds and |F| are polylog, with bounds independent of B₁.

### A small shift with two good gcds

Let M₀=w^B₄ be an integer length for differencing, where B₄ will be large in terms of R and preceding losses. We can find (r,s)∈Λ_t with
  ℓ|r,   0<|r|,|s|≤H/M₀,   (r,a₀),(s,c)≲1.                     (7)
We prove this without any assumption that t is prime. Put Z=H/M₀. In Λ_t, imposing ℓ|r cuts the lattice by index ℓ because the first projection is (c,t)ℤ and ℓ∤t. Call this sublattice Λ′, of determinant |t|ℓ. Its first projection is ℓ(c,t)ℤ and its second projection is (a,t)ℤ: the latter is unchanged since multiplication by ℓ is invertible mod |t|.

Every sublattice of Λ′ obtained by additionally imposing d|r or d|s for d≤H^(3η) has determinant ≤|t|ℓ H^(3η)≲H^(1+4η). Its shortest vector has length ≥H^(1/4) by the t exclusion. A reduced planar basis therefore has diameter O(det/shortest)≲H^(3/4+4η)=o(Z), since η<1/100. This last fact follows by taking a shortest primitive vector and reducing the second basis vector's parallel component to at most half the first length. Tiling by fundamental cells shows that the count of points in [−Z,Z]² is comparable, with absolute constants, to Z² divided by the determinant, both for Λ′ and for those sublattices. In particular the total is ≍Z²/(|t|ℓ). The portions on the axes are negligible: for r=0 the other coordinate is a multiple of |t|/(c,t), and for s=0 it is a multiple of |t|/(a,t), giving at most polylog points in these two cases.

For d|a₀, d≤H^(3η), the index of the r condition in Λ′ is d/gcd(d,ℓ(c,t)), and gcd(d,ℓ)=1. For d|c use the second projection. The combined proportion with such a divisor d>w^C in either coordinate is ≪[(c,t)τ(a₀)+(a,t)τ(c)]/w^C, as small as desired. For divisors d>H^(3η), count the nonzero multiples of d in one coordinate trivially by 2Z/d. Each lifts to at most O((1+Z/|t|)·gcd(t,q)) values of the other coordinate by the original congruence. Summing over divisors of a₀ or c and comparing with Z²/(|t|ℓ) costs ≲ℓ/H^(3η)=o(1). This proves (7). For 1≤|i|<M₀ the two gcds with i r and i s remain polylog, with exponents allowed to depend on B₄ but not B₁.

### Exact complete correlation input

If n=a₀ or c, v is a unit, (u,n) and (h,n) are polylog and the powerful part and τ(n) are polylog as above, then uniformly in ν,
  |∑_{x mod n} K_n(u,vx) overline{K_n(u,v(x+h))} e_n(ν x)| ≲ √n.   (8)
For clarity, overline means complex conjugation. Use CRT. At a prime p with p∤u h, opening and summing in x gives, with λ=ν/v mod p,
  ∑_{z≠0,z+λ≠0} e_p(u/z−u/(z+λ)−v h(z+λ)).
For λ=0 this is −1. Otherwise it has simple poles and the prime Weil bound is O(√p). CRT merely multiplies the coefficients by units. The constant per good prime is absorbed by a power of τ(n). At the remaining prime powers trivial bounds suffice: their product of moduli is at most the powerful part times gcd(u,n)gcd(h,n), a fixed log power. Translating both arguments of the product does not change the estimate.

### Completing on the coset

For 1≤i,i′≤M₀, i≠i′, and any weight V of the same smooth support and derivative type as W, we claim
  |∑_{(x,y)∈Λ} V(x/H,y/H) F(x+i r,y+i s) overline{F(x+i′r,y+i′s)}|
      ≲ H / √ℓ.                                                     (9)
The loss in ≲ here may depend on B₄ and earlier fixed cutoffs, but not on B₁ or the size of ℓ. By (8) every normalized Fourier coefficient of the periodic correlation on ℤ/a₀×ℤ/c has size ≲1/√(a₀ c). Express the single coset condition by additive characters l mod |t|. After Poisson summation on ℤ² the absolute bound is
  ≲ H²/(|t|√(a₀c)) · ∑_{l mod |t|} ∑_{u,v∈ℤ}
   (1+H |u/a₀+la/|t||)^(−4) (1+H |v/c+lc/|t||)^(−4).
Here u,v include the Fourier indices and all their integer lifts; the coset phase has modulus one. The repeated vertical bars denote ordinary absolute value of the expression, with |t| the positive modulus.

For each l the sum over v is ≪1+c/H≲1. In the remaining sum over l,u the fractions a₀ a l/|t| modulo 1 form a uniform grid of denominator |t|/g, each point repeated g=gcd(a₀a,t)≤gcd(a,t)². Therefore
  ∑_{l,u} (1+(H/a₀)|u+a₀ a l/|t||)^(−4)
      ≪ g+|t|a₀/H ≲ H/ℓ,
using g≲1, a₀≈H/ℓ, |t|≈H and ℓ≤H^η. Since H²/(|t|√(a₀c))≲√ℓ, this proves (9). In particular no equidistribution hypothesis on the dual aliases is being used.

### Differencing and choice of constants

Average the original sum of W F P over translations by i(r,s), 1≤i≤M₀, on Λ. This is an exact identity since the shift is in Λ_t; P is unchanged because ℓ|r. All translated supports stay in a square of side H·polylog. The number of points of Λ there is ≲H: for each x the congruence gives ≲1 choices of y because gcd(c,t)≲1 and |t|≈H. Apply Cauchy–Schwarz in these points. The diagonal of the squared shift average costs ≲H per shift, while the off-diagonal uses (9) with the product of two translated smooth weights. Thus
  |∑_Λ W F P|² ≤ H² [ w^C₃/M₀ + w^C₄/√ℓ ].
Here C₃ is independent of B₄ and B₁: all shifts fit in the original enlarged square and the undifferenced factors have bounds fixed before choosing M₀. C₄ can depend on B₄ but not B₁. First choose B₄ to obtain the desired diagonal saving; then choose the lower cutoff exponent B₁ for ℓ to obtain the off-diagonal saving. This proves the asserted H w^(−R) estimate for arbitrary R. We can take R large enough to cover the earlier number of t (≲H) and j (≲1) and every earlier loss, proving the per-box estimate. The choices of k and η in the shear sieve did not require any upper bound on B₁, which is fixed before H→∞.

Together the zero character, the discarded t, (9), the shear exception bound, (3), the outer-range estimate and the two Cauchy reductions prove (1).

## 5. Consequences for the original search and its limitations

In section 1 of the logarithmic-window note the only unresolved part was the unwrapped mixed M strip with large D. Apply (1) there with θ=1/20. For h≤√X the cost relative to the progression scale is ≪3^ω(h)/h per datum, so (1) with κ=2 gives a tail O(∑_{j≥J} j^(−A)) for L=2^j. For √X<h≤8X the trivial count of integers in a prescribed progression is O(X/h); L≫X^(1/4) and summation gives O(X(log X)^(1−A)), negligible even against X/(log X)^(3/2) for A>5/2. The mixed wrapped cases, all ordinary cases, and small-D strips remain exactly as in the logarithmic-window note.

Thus if this proof is upheld, the band exception there can be removed: for every fixed summable nonnegative sequence w_j there is a positive lower relative proportion in P of primes having **no** O or M marker of any level with R_h(p)≤w_j 2^j, 4^j≤h<4^(j+1). Combined with the divergent result this is the exact summability boundary for that density-one search, not a pointwise proof, a bound on every prime, or a proof of the original conjecture.

### Sanity and failure checks

There really are balanced forms where the original coordinate assumption fails. Take m=38, D=44, f=519, Q=567. A reduced form is M=[[7,3],[3,23]], U=(−8,−1), V=(−4,5). Its two first coordinates have gcd 4 and a has only a factor 2. The valid primitive mixed marker at p=2,173,081≡1 mod 840 has a_original=325, b_original=184231, with denominators (2275252850,543400,669383336908792). The prime and p+1=2·41·26501 were checked by trial division or integer factorization; the exact cross-product identity holds. The first coordinates after shear r=3 are −11 and 11, still not coprime; r=5 gives −13 and 21, now coprime. A sample scan of 20≤m,D≤600 with m/2≤D<2m, f≤Q, f≡3 mod4, Q−f≤2√(mD) checked 1,058 reduced forms, 58 with |a|>4, |c|>2, α≥√m, gcd(a,c)>1 and every prime of |a| in {2,3}. These directly refute taking a good factor or coprime coordinates for granted, not the exceptional-set argument.

### Dependency and weakest-step audit

The numerical count in (1) depends on reduction, the exceptional-vector multiplicity (3), elementary sieves for the shear, the prime-field rational Weil bound, and the two completions. It does not depend on the half-dimensional sieve for P, which is needed only for the prime consequence in §5. The delicate sequence of quantifiers is: pick the target logarithmic saving, absorb the skew and exceptional-vector counts, fix the number of shears, k and η, fix the box sizes, Fourier cutoffs, and differencing length, then choose B₁ (the lower log exponent on ℓ) **last**. The k-shear exception constant may grow with B₁; its saving exponent does not change. The weakest step to audit is (7)–(9): releasing ℓ from the first modulus saves only if dual aliases are counted on the correct grid. The correct grid is a₀a l/|t|, not a₀c l/|t|; its multiplicity is at most gcd(a,t)², and large gcd frequencies were removed separately. The companion audit includes exact executable finite Fourier, translated coset, autocorrelation, and grid tests and a separate counterexample to the naïve coordinate hypothesis. These check orientations, normalizations and finite identities, not the asymptotic estimates or analytic input.
