> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# A mixed-direction obstruction for actual normalized splits (candidate, Dec16 ~02:49 IST)
Here W is the modulus of ONE genuine identity at the target prime p, not a CRT letter that might have no associated split. The obstruction below is to *positive* offsets pw−v, not to pw+v. It covers arbitrary mixing of primes from different offsets in one W and even limited adaptive menus. This advances the input-side question from the prior adaptive note, but is not a proof of ES or a counterexample. No novelty claim.

## Precise assertion
Write κ=1/100000. Every positive integral split of 4/p for p an odd prime gives one of the following markers W with all variables positive integers, allowing either ordering of the same-type pair:
* II: W=4mab−1, pb+a=Wt. Here the triple is (mat,p m a b,p m t b).
* I: W=4da, fg=4da²+1, p+f=Wu. Put b=ug−a=(pg+1)/W>0. Here the triple is (dua,dub,p d a b).

Admissible offsets at W have distinct reduced positive fractions vᵢ/wᵢ, 1≤i≤J, J≤(log W)^κ, ∏(2vᵢwᵢ)≤W^κ. W is marked if for some such offsets
      W | lcmᵢ |p wᵢ−vᵢ|.
Even the following wider product interpretation is included: W divides ∏(p wᵢ−vᵢ), provided in addition Δ=∏_{i<j}|vᵢ wⱼ−vⱼ wᵢ|≤W^κ. Treat ℓ-adic powers in the lcm rule as assigned wholly at ℓ, but use arbitrary different assignments at different primes. The list itself may depend on the input and the split.

For each sufficiently large fixed Y there is an explicit reduced progression p≡c mod L, L=8∏_{3≤ℓ≤Y prime}ℓ, with p≡1 mod840 and p a unit square at every ℓ≤Y, on which the lower relative density among primes of the following property is ≥1−O(Y^(−1/100)):
  **No positive integral split has even one marked W in either ordering.**
For any prescribed finite menu of positive slopes the product interpretation therefore applies to *all* W on this progression if Y is taken large enough. We may simultaneously require arbitrarily many distinct inert prime factors >Y in each of any finite list of pw−v with vw nonsquare, and that p has an actual ES split via a prime ℓ≡3 mod4 dividing p+1. Each additional property has relative density one. In particular these are real inputs admitting a solution but not by a transposition whose whole modulus is assembled this way. The elementary p+1 split uses W=ℓ, the unbounded positive letter (ℓ−1)/1, or equivalently the fixed NEGATIVE letter −1. The theorem concerns the marker W of an actual identity; it does not preclude isolated smaller divisors, unrelated auxiliary moduli, or negative/unbounded offsets.

For coverage of all splits: at least one and not all denominators are divisible by p. With one scaled write (D a,D b,p Z), gcd(a,b)=1. Then Dab(4Z−1)=pZ(a+b). Thus Z|Dab, writing Dab=hZ gives h|a+b since p∤h. So h|D, D=dh, Z=dab and 4dab−1=p g, g=(a+b)/h. Hence f=4dah−p=(4da²+1)/g and u=h, as in I. With two scaled write (Z,p D a,p D t), gcd(a,t)=1. Then Dat(4Z−p)=Z(a+t), hence Dat=bZ, b|a+t, b|D, D=mb and p=4mat−(a+t)/b, as in II. Conversely the marker equations give the displayed triples directly, without needing coprimality in our upper count.

This also covers both literal transfers of the previous square-source note. For an I source with index R, W=Rg at the II destination, where g|p−1. For a relaxed II source W=4msR at the I destination, where 4ms|p−1. Thus if R is assembled from a fixed finite list of positive offsets and the complementary factor is coprime to R, append the offset p−1 and use the lcm rule. A repeated p−1 need not be appended in the coprime setting.

## The progression and auxiliary estimates
For each odd prime ℓ>7 up to Y choose d₀ among 2,3,6 that is a square mod ℓ, then choose r²=d₀ with r≠−1. Take c≡(r+1)² mod ℓ. Elsewhere take 1 mod840. There is a fixed nonvanishing rational obstruction:
    Q(v,w)=∏_{s=2,3,6} ((v−(s+1)w)²−4s w²).
This never vanishes at rational v/w, and |Q(v,w)|≤(2vw)^20. Any ℓ>7 dividing both L and a marked W divides Q(vᵢ,wᵢ) for some i. Hence gcd(W,L)≤840 W^{20κ}. This is why we do not insist on c=1 at all primes: the allowed letter +1 would make that argument fail.

Every W exceeds Y. Indeed in II, p≡−4ma² mod W and W≡−1 mod4m give (p/W)=(−m/W)=−1 via the odd quadratic character of modulus 4m. In I, (−d/f)=1 since (2da)²≡−d mod f; 4d|p+f gives (−d/p)=−1. As p≡1 mod8 this requires some odd prime ℓ|d with (p/ℓ)=−1. Both conflict with local squareness if W has only primes ≤Y. Notice p is coprime to W in both charts.

In T<W≤2T the number of offset lists is O(T^{2κ}), even ordered: weight them by ∏(2vᵢwᵢ)^(−2) and sum a geometric series with ratio ζ(2)²/4<1. For any positive integer n with log n=O((log T)^{1+κ}), the number of divisors ≤C T^β is at most T^{βκ+o(1)} for fixed β,C>0. Indeed use (C T^β)^κ ∏_{ℓ|n}(1−ℓ^(−κ))^(−1); the product has logarithm O_κ((log T)^{(1+κ)(1−κ)})=o(log T) by bounding the jth prime by ≥j+1. This applies uniformly to the nonzero products below. Also ω(l)≤(1+o(1))log T/loglog T for l≤C T by ω(l)!≤l.

## A tangent packing lemma
For fixed d and l, both polynomially bounded in T, and one residue triple mod l, the number of integral points in that triple on
        fg−4d a²=1,      |f|,|g|,|a|≤Z
is O(T^{o(1)}(1+Z/l^{4/3})) when Z is polynomially bounded and l^{1/3}≫d with ratio tending to infinity. No gcd(l,2d) assumption is needed.

Take a base point x=(f,g,a). Every other point x+l y satisfies n·y≡0 mod l with n=(g,f,−8da), and n is primitive mod l since fg−4da²=1. The l points j n/l mod 1 are distinct. Pigeonhole in fewer than l equal boxes gives λ=j n/l mod 1 with 0<||λ||∞≪l^(−1/3) using representatives near zero. Then λ·y is an integer, taking O(1+Z/l^{4/3}) possible values. Write λ=c/e, e=l/gcd(j,l), so c≡j' n mod e for j' a unit mod e. Thus e≫l^{1/3}>16d for large T, and
        16d c₁ c₂−c₃²≡16d (j')² ≠0 mod e.
This is the dual quadratic form, so restriction to each resulting integer plane is a nondegenerate binary quadratic part: the orthogonal complement to that plane's direction is spanned by the inverse form matrix times c, and the displayed condition makes it nonisotropic.

Each plane cuts out O(T^{o(1)}) integral points. Here are details for uniformity. Eliminate a coordinate having nonzero plane coefficient and clear denominators; coefficients stay polynomially bounded in T. Choose an integral unimodular change, if necessary adding one coordinate to another, so the x² coefficient is nonzero. Completing the two squares and clearing denominators injects the points into X²−D Y²=K with D≠0 and coordinates and coefficients polynomially bounded. If D is positive square and K≠0, factor and use the divisor bound. If K=0, a positive-square D is impossible since fg−4da²=1 has no real line (write ((f+g)/2)²−((f−g)/2)²−4da²=1); other D give at most one point. For remaining K≠0 write D=D₀c₀² with D₀ squarefree signed and absorb c₀ into Y. Divide the pair by its gcd h, h²|K, leaving norm k=K/h². For a primitive pair Y is invertible mod |k|, and X/Y mod |k| is a root of D₀, giving ≤4·2^{ω(k)} classes by prime powers (at primes dividing D₀ no roots modulo their squares). For two solutions in a class the ratio of X+Y√D₀ lies in Z[√D₀] by multiplying by the conjugate and using that root congruence. The ratio has norm one. For D₀<0 only boundedly many such units exist; for D₀>0 consecutive distinct absolute real values grow at least by 2+√3 since the positive ratio plus its inverse is an even integer >2. Norm bounds absolute values above and below by powers of T. This gives the claim, including |k|=1 with the trivial residue class. The elementary bound τ(n)=n^{o(1)} follows by absorbing e+1≤ℓ^{εe} for large primes and using a constant at each of the finitely many remaining primes.


## Counting compressed markers at all scales
In a dyadic block T<W≤2T count (m,a,b) in II or (d,a,f,g) in I, including choices of offsets, but not p,t,u. Each specifies a single reduced p class mod W. We claim O(T^.981) in total.

II: W|∏(wᵢa+vᵢb) by pb≡−a mod W. Multiplying each factor by 4mb or by 4ma gives also
      W|∏(wᵢ+4m vᵢ b²),        W|∏(vᵢ+4m wᵢ a²).
Thus fixing any two of m,a,b gives at most T^{κ+o(1)} choices of W, determining the third. The smallest two have product O(T^{2/3}), giving ≤T^{2/3+3κ+o(1)}.

I: P(f)=∏(wᵢ f+vᵢ) and P*(g)=∏(vᵢ g+wᵢ) are both divisible by W, since fg≡1 and f≡−p mod W. If min(f,g)≤T^.98 then fixing that smaller variable gives at most T^{κ+o(1)} choices of W. Since a|W and 4da=W, the other parameters follow with a divisor loss T^{o(1)}. This gives ≤T^{.98+3κ+o(1)}.

Otherwise d≪T^.04 and f,g≪T^1.02 by fg=W²/(4d)+1. In particular a≫T^.96. Apportion a as ∏lᵢ with lᵢ|wᵢ f+vᵢ. We also have lᵢ|vᵢg+wᵢ. For U=(wᵢ f+vᵢ)/lᵢ and V=(vᵢ g+wᵢ)/lᵢ expansion gives
     lᵢ(UV−4d(a/lᵢ)²vᵢwᵢ)=wᵢU+vᵢV>0.
Consequently lᵢ²≤wᵢ² f+vᵢ² g+2vᵢwᵢ, so lᵢ≤T^.52 for large T. Form a partial product l just reaching T^.25; thus T^.25≤l≤T^.77, l|a, l|P(f).

For each l there are ≤T^{2κ+o(1)} possible residue triples (f,g,a) mod l. In the lcm case, assign the prime powers of a wholly in the preceding apportionment, so l is assembled from whole prime powers, and the number is at most J^{ω(l)}: f is determined at each such power by its assigned factor (wᵢ and vᵢ are then units), g is inverse, a zero. In the product case for each ℓ^e||l choose i maximizing ordℓ(wᵢ f+vᵢ). All other valuations sum to at most ordℓ(Δ) by taking pairwise determinants with i, so the root is fixed modulo ℓ^{max(e−ordℓ(Δ),0)}. The count is at most J^{ω(l)} gcd(l,Δ)≤T^{2κ+o(1)}. Since l^{1/3}/d→∞ the packing lemma applies. Summing over d,l,classes and lists gives
  ≪ T^{.04+4κ+o(1)} (T^.77 + T^1.02 / T^{1/12}) = O(T^.981).
This proves the compressed-marker bound.

## Large markers cannot be discarded; exact tail
For p≤X and W>X^1.01 the number of actual p in either chart with such a mark is O(X^.998). We need no primality here.

II: p=4mat−(a+t)/b≥2mat, and b|a+t implies b≤2at. Thus W≪X². Also a≥t since otherwise W≤8mat≤4p. The number of lists is ≤X^{4κ+o(1)}. If b≤X^.25, choose b and the smaller of m,a (≤√X); the remaining variable follows with ≤X^{2κ+o(1)} choices as before. Each W>X and associated parameters give at most one p. Otherwise write j=(a+t)/b; m t j≤2mat/b≤X^.75. For fixed m,t,j one has a=jb−t, and W divides
      ∏((j wᵢ+vᵢ)²+4m wᵢvᵢ t²).
Indeed (j wᵢ+vᵢ)b−wᵢt=wᵢa+vᵢb and reducing (j wᵢ+vᵢ)²W modulo this factor gives the negative of the corresponding displayed factor. Hence their product is divisible by W (use gcd with each factor separately). Given W the quadratic determines b up to two choices. These counts are ≤X^{.75+6κ+o(1)}.

I: let b=ug−a=(pg+1)/W and G=(4db²+1)/g. The latter is integral since b≡−a mod g. Now f=Wu−p>Wu/2, so ug≤2a+2/W and
      d u b≤(p+1)u g/(4a)≪X.
Also W=4d(ug−b)≤4dug≤20d² u b²≪X². There are ≤X^{4κ+o(1)} lists.
* If u≥X^{1/300}, choose d,b with product ≪X^{1−1/300}; then g|4db²+1 and W|P*(g) determine the rest with ≤X^{2κ+o(1)} choices.
* If d≥X^{1/300}, choose u,b likewise. Since a=ug−b divides P*(g), it divides ∏(vᵢ b+u wᵢ). This gives a, then g, then W|P*(g) and the rest, with ≤X^{4κ+o(1)} choices.
* Otherwise G≪(d b)b/g≪X²/(uW)≪X^.99/u. Choose d,u,G in ≪X^{.99+1/300+o(1)} ways. Now
      aG=4du b²−G b+u,      a|∏(vᵢ b+u wᵢ).
Reducing vᵢ² times the first expression modulo each linear factor yields
      a|∏(4du³ wᵢ²+G u vᵢwᵢ+u vᵢ²).
This gives a with ≤X^{2κ+o(1)} choices, then at most two b by the quadratic, and all remaining parameters.
Together these prove the tail estimate; the positivity of the directions prevents the resultant products from vanishing.

## Prime count and checks
For W≤√X, combine its p class with c mod L by CRT if compatible. Brun–Titchmarsh with L fixed before X grows gives at most
      O( X gcd(W,L) / (φ(W) φ(L) log X) )
per tuple. Use φ(W)≥W^{1−o(1)} and the compressed count: the sum over T from Y to √X dyadically is O(Y^{−.01} X/(φ(L)log X)). For √X<W≤X^1.01 the elementary bound X/W+1 per tuple summed by blocks is O(X^.996). Larger W were treated above. Compare with the prime number theorem in the fixed progression. For analytic inputs see [Elsholtz–Tao](https://arxiv.org/pdf/1107.1010) App. A (A.10), (A.13)–(A.14); the latter include fixed-modulus PNT. For any fixed nonsquare vw, primes ℓ>Y with (vw/ℓ)=−1 supply inert factors when p≡v/w mod ℓ. The reciprocal sum diverges by that PNT, and each finite list of events is independent in limiting primes p≡c mod L by CRT. Diverging mean and variance ≤mean, followed by taking arbitrarily large finite lists, imply any fixed number of hits almost surely in relative density. Likewise for ℓ≡3 mod4 and p≡−1 mod ℓ (restrict ℓ>Y). The corresponding triple uses m=(ℓ+1)/4,t=(p+1)/ℓ, namely (mt,pm,pmt). Finite intersections of these density-one conditions preserve the result.

Arithmetic sanity checks in JS/BigInt: 146,790 II and 18,864 I integral parameter examples with p≡1 mod8, including 1,460 I examples with W>2p. Verified identities by exact cross products, plus the substituted linear-factor divisibilities at v,w=1..3 (175,272 nontrivial II gcds; 65,839 I). No asymptotic claim relies on the finite checks.


Precision: the dual form for tangent packing is Q*(c)=16d c₁c₂−c₃², i.e. 4d times the inverse-matrix form. A point on Q=1 has positive Lorentz norm, so its Q-orthogonal complement is negative definite: for t²−||v||²=1, a perpendicular vector (s,w) satisfies |s|≤||v|| ||w||/|t|<||w|| unless zero. A line on Q=1 would require a nonzero perpendicular vector of norm zero. For every product-rule substitution at ℓ^e||W, the valuations νᵢ of the old linear factors satisfy ∑min(e,νᵢ)≥e. Thus if each new factor is divisible by gcd(W,old factor), the product remains divisible by W even when the old factors are not coprime.
