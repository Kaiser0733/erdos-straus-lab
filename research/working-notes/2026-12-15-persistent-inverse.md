> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Dec 15 20:52 IST: pointwise two-remainder chart (continuation of persistent-cross)

The purpose here is to seek a direct mechanism for an arbitrary hard prime, not to count almost-all exceptions. The following exact chart is elementary; it repackages the standard Elsholtz–Tao parametrizations (https://arxiv.org/pdf/1107.1010 §§1–2). No novelty claim.

**Exact criterion.** For p prime ≡1 mod4, run over integers 1≤n<p/2. Let c and v be the least positive residues of −p and −1/p modulo 4n. Then c,v≡3 mod4 and
    t=(p+c)/(4n)=⌈p/(4n)⌉,    j=(cv−1)/(4n),    0<j<min(c,v).
A split exists if and only if, for some n, some positive divisor d|n satisfies **one** of
    d≡−t mod c  [II],      d≡j mod c  [I],      d≡j mod v  [I].
No divisor of (p+c)² or of a separate polynomial is needed in this chart. The hard part is proving a hit.

Construction: write m=n/d. In II, s=(d+t)/c and the triple is (nt, p m s d, p m s t). In I, respectively put (f,g)=(c,(4nd+1)/c) or ((4nd+1)/v,v); these are integral by the displayed congruences. In either case f≡−p, g≡−1/p mod4n. Put s=(p+f)/(4n), b=(p g+1)/(4n); then d+b=s g, and (n s,m s b,p n b) works.

Completeness: a Type I solution can be written (m s a,m s b,p m a b) with a<b, gcd(a,b)=1, s|(a+b) and 4mab=1+p(a+b)/s. To see it, write the unscaled denominators as G a,G b and the scaled as p C. Then (4C−1)G ab=p C(a+b), so p|4C−1, ab|C, m=C/(ab), and G=m s with s=(a+b)/((4C−1)/p). Put f=4m s a−p, g=(a+b)/s, so f g=4m a²+1. Now 0<f<p since a<b and (p−f)g=4ma(b−a)−2>0. Thus n=ma<p/2. One of f,g is <4n since their product is ≤4n²+1. So f=c or g=v at this n, and d=a hits the stated j residue. Equality a=b would force a=b=1 and g|(1+1), impossible as g≡3 mod4. Similarly a Type II solution is (m a b,p m s a,p m s b) with a≤b, gcd(a,b)=1, s|(a+b), 4mab=p+(a+b)/s by factoring out the gcd from the two scaled denominators. Here n=m b, (a+b)/s≤2b≤2n, so c=(a+b)/s is the *least* residue, t=a and d=b. Also m a b<p/2 since 4mab−2(a+b)/s≥0, with equality only in the excluded p=2 case. If all three denominators were multiples of p the sum would be ≤3/p, and at least one is a multiple since p is prime.

**A stripped-down sufficient test:** j|n. This uses d=j and makes both f and g the least residues. It is equivalent to the existence of positive f,g≡3 mod4, s≥1, a<min(f,g), with
    a(p+f)=s(fg−1),      4a² | fg−1.
Here conversely n=(fg−1)/(4a), and f,g<4n. To see the bound on n, b=s g−a is positive. If a>b one may not get n<p/2 directly, but when s≥2, b>a follows from g>a; when s=1, n=(p+f)/4 can exceed p/2 if f>p. The converse therefore requires n<p/2 if one insists on the bounded search interval. The unbounded test is still sufficient with no such restriction.

**Even simpler j=1:** exactly a negative length-three continuant
    p=f g s−f−s,    f,g≡3 mod4, s≥1.
Here n=(fg−1)/4 automatically <p/2 since p≥2f−1. This is equivalent to a Type I solution in which one *unscaled* denominator divides the other (a=1), and to an ordinary divisor w of (p+f)/4 with f|4w+1. In fact w=n. The mirror version is an ordinary divisor of (p g+1)/4 that is −1 mod g. This restricted problem is sufficient, not known here to be necessary.

Other good continuants: if p=c v t−c−t with any one digit a multiple of four, then Type II works as well. For v=4m use (m c t,p m c,p m t); for t=4m use (m(cv−1),p m v,p m v(cv−1)), and interchange c,t if necessary. When p≡1 mod4, up to reversing c,t, the only parity patterns (c,t,v) not covered by these rules or j=1 are (1,1,3), (1,2,2) and (2,3,1) mod4. Trivial representations in those three patterns exist and do not settle anything.

Checks: comparing the complete sets of unordered triples from the three divisor tests against the original equation via (w y−p x)(w z−p x)=(p x)² with w=4x−p, p/4<x≤3p/4, matched all 4,963 triples for the 147 primes p<2000, p≡1 mod4. Exactly 1,031 had divisible unscaled denominators, and these matched the j=d=1 construction. Searching j=1 alone found a hit for all 618 primes 97≤p<50,000, p≡1 mod24; this is a debugging check only, not evidence of novelty or a global proof.


## Bichromatic forest criterion, 21:00 IST

Let p≡1 mod8 be prime. Draw an undirected edge x—y for every positive mutual pair x|p+y, y|p+x. Equivalently p=x y v−x−y for a positive integer v: indeed gcd(x,y)|p and divisibility by p of either endpoint forces the other, but then the mutual test alone would also permit x=y=p (and other p-multiple pairs). **Require gcd(x,y)=1 throughout**, so the equivalence holds. The loop 1—1 is harmless. Ignoring it this is a finite forest: (x−1)(y−1)≤p+1, a neighbor of 1 divides p+1, and X>1 has at most one smaller neighbor, the least positive residue of −p mod X. Thus a cycle is impossible by its maximum. The smaller endpoint is ≤1+√(p+1).

**Criterion.** Color x by the Legendre symbol χ_p(x). Exactly the bichromatic edges are covered by the good continuant rules above. In particular a single bichromatic edge suffices for a split. Equivalently search for x≥1 and an inert divisor D|p+x such that D≡−1 mod x: y=(p+x)/D, v=(D+1)/x, and χ_p(D)=χ_p(x y). Here x is coprime to p, and in a bichromatic edge one may take x≤1+√(p+1). An arbitrary positive x coprime to p with such a D also gives the desired edge.

Verification: for x,y odd use quadratic reciprocity and p≡−y mod x, p≡−x mod y. Writing u=(x−1)/2, w=(y−1)/2, this gives χ_p(xy)=(−1)^(u+w+uw), positive exactly if x,y≡1 mod4, the bad pattern (1,1,3). If x=2^e X is even with X odd, y odd, use u=(X−1)/2 instead and multiply that sign by (2/y)^e. For e≥2, y≡3 mod4 and also y≡7 mod8 when e≥3, hence the product is negative. For e=1, y≡3 mod4 entails v odd, and y≡3 or 7 mod8 as v≡1 or 3 mod4 respectively; this gives positive, negative respectively. Finally for e=1, y≡1 mod4 entails v even, and y≡3−2X or −1−2X mod8 as v≡2 or 0 mod4 respectively, giving positive, negative respectively. The positive cases are just the two remaining bad patterns. This uses p≡1 mod8.

Implementation check: 6,130 triples including loops over 186 primes p≡1 mod8 below 6000; all 3,250 good cases were bichromatic and none else. This is an exact reformulation of the restricted sufficient method, not all ES splits. Forest sparsity makes a connectivity-only proof unlikely. The open step is to force a bichromatic edge or a split external to this graph under global monochromaticity.



## Candidate: pointwise Type I upper bound 7/12 from the reciprocal chart, 21:14 IST

**Candidate, needs independent referee and overlap check.** This does NOT imply existence, but bounds an individual prime's full solution count rather than the size of a prime exceptional set. For every large prime p the number of Type I solutions is O(p^(7/12+o(1))). Compare 3/5 in Elsholtz–Tao, Prop. 1.7, §3 (https://arxiv.org/pdf/1107.1010); their Type II bound 2/5 then gives the same 7/12 for all solutions. No claim of priority.

Use Type I variables (m s a,m s b,p m a b), a≤b, and write
    g=(a+b)/s,    f=4m a s−p,    q=4m a.
Then
    q s=p+f,    q b=p g+1,    f b=p a+s,    f g=4m a²+1.
The last two follow by substitution. All variables are positive, f=O(p), m a s ≍ p: indeed (p−f)g=4ma(b−a)−2≥−2. Equality a=b is harmless. Multiplicities due to ordered solutions are bounded. Fixed f or fixed g gives p^o(1) possibilities by factoring p+f or p g+1 respectively. Fixed a s gives p^o(1) since f | p a+s. Fixed m s also gives p^o(1) since f | p²+4m s², by multiplying f b=p a+s by 4m s. Thus we may assume
    f, g, a s, m s > p^(7/12).

Dyadically localize a,m,s,f,g at A,M,S,F,G respectively. Then A,M ≪ p^(5/12), p^(1/6) ≪ S ≪ p^(1/4), F S ≪ p^(5/6), F ≪ p^(2/3). Indeed A M S ≍ p, F G ≍ p A/S, both F,G ≫ p^(7/12). Put
    H=F/S,   L=p A/F,   U=p/H=p S/F,   V=p/L=F/A.
Then q=p/s+O(H), b≪L and q b≡1 mod p. Each triple (s,q,b) determines g=(q b−1)/p, a=s g−b, m=q/(4a), so there is no multiplicity. Here p^(1/3)≪H≪p^(1/2), p^(1/6)≪V≪p^(2/3), and U≫S² (since FS≪p^(5/6)). The constants in these inequalities are absolute.

Let W be a fixed nonnegative smooth compactly supported function ≥1 on a sufficiently large interval about zero. Count a superset by
    Σ_{S≤s<2S} Σ_{q,b integers: qb≡1 mod p} W((q−p/s)/H) W(b/L).
Double Poisson summation on residue classes gives
    (HL/p²) Σ_{h,k∈ℤ} Ŵ(h/U) Ŵ(k/V) α_h K(h,k)
where α_h=Σ_{s∼S} exp(−2πi h/s), K(h,k)=Σ_{x mod p}* e_p(hx+k/x). The smooth tails outside |h|≤p^ε U, |k|≤p^ε V are O(p^−10) for any fixed sufficiently small ε>0 by choosing enough decay; all retained frequencies have absolute value <p. The double zero term is O(SHL/p)=O(A), the single zero terms are O_ε(p^ε S(1/U+1/V)) since K=−1 there.

For h in the retained interval, Σ|α_h|² ≪ p^ε U S: expand the square and bound each off-diagonal progression by O(S²/|s−t|), using U≫S². For β_k=Ŵ(k/V), k nonzero and retained, one has
    Σ_{|h|≤p^ε U} |Σ_k β_k K(h,k)|² ≪ p^(1+O(ε)) (U V + √p V²).
Indeed the diagonal uses the classical Weil bound |K(h,k)|≤2√p. For k≠l the complete t-twisted correlation in h is
    Σ_{h mod p} K(h,k) conjugate(K(h,l)) e_p(t h)
      = p Σ_{x≠0,−t} e_p(k/x−l/(x+t)).
At t=0 it is −p. For t≠0 put z=(x+t)/x; then x=t/(z−1) and the phase is (k z + l/z−k−l)/t with z≠0,1. This is one complete Kloosterman sum minus a single term, giving O(p^(3/2)) by Weil. Completing the h interval costs O(log p), proving the second moment. Weil reference e.g. https://arxiv.org/pdf/1609.06740 §5, classical bound (or any standard prime Kloosterman sum reference).

Cauchy, including the factor HL/p²=1/(UV), now bounds the nonzero frequencies by
    ≪ p^O(ε) ( p^(1/2) √(S/V)+p^(3/4) √(S/U) )
     = p^O(ε) ( p^(1/2) √(S A/F)+p^(1/4) √F )
     ≪ p^O(ε) ( p^(13/24)+p^(7/12) ).
Absorb logarithmically many dyadic boxes and let ε→0. The saving over 3/5 appears because the q intervals have **rationally separated centers p/s**, so the h coefficient square root costs only √S, and their dual h range admits nontrivial bilinear cancellation by completion. No density hypothesis on p. A crucial limitation: this smooth superset forgets the essential exact divisibility a|q and hence a lower count here would not prove ES.



## Exact two-language test in negative continued fractions; Dec 15 21:25 IST

Here is the cleaner pointwise use of the forest. A negative continued fraction [u₁,…,u_n] means u₁−1/(u₂−1/(…)); H(x,y) denotes the canonical expansion of x/y by successive ceilings, with digits ≥2 when x>y>0 are coprime. Let K be its numerator continuant, K(∅)=1, K(singleton)=its digit, K(h,t)=t K(h)−K(h with last digit removed). It is symmetric under reversal. For a word W of length ≥2,
    product_{d in W} [[d,−1],[1,0]] = [[q,−g],[f,−a]],
    q=K(W), f=K(drop first), g=K(drop last), a=K(drop both), f g−q a=1.
Here and below p is a prime ≡1 mod4. No proof yet that a word of either required shape must always occur.

**Full Type II, including every weighted case.** For 3≤q<p, q≡3 mod4, examine H(p,q)=[A,W]. A certificate exists exactly at a tail W of either of the forms
1. [q]; or
2. [B,Ω] or its reversal with B≥2, where Ω is either [4m] or the following *folded* string:
    Ω=H(u,v), 4m+1, reverse H(u,u−v),    m≥1, 1≤v<u, gcd(u,v)=1.
Every Type II solution occurs, possibly more than once. In particular a canonical word of total length four NEVER gives a Type II at that q, since Ω has length one or at least three. This does not imply that p has no other witness. The folded strings are related to dual Wahl/T-type strings in continued fraction theory; the needed identity is proved directly below so no classification or novelty assumption is used.

**Proof.** In both cases for Ω use u=1,v=0 for [4m]. Its numerator and denominator are Y=4m u² and D=4m u v+1. Indeed for u≥2 write the matrix of H(u,v) as [[u,−r],[v,−d]], rv−du=1. Then reverse H(u,u−v) has first column (u,u−r) since (u−v)(u−r)≡1 mod u. Multiplication through the middle digit yields (Y,D). For [B,Ω] put a=u, s=B u−v. Its numerator is q=B Y−D=4m a s−1, its denominator is 4m a², and if W is its reversal instead, interchange a and s: since (4m u²)(4m(Bu−v)²)≡1 mod q, the denominator of W is 4m a² modulo q in either case. Thus p≡−4m a² mod q, b=(p s+a)/q is a positive integer, s|(a+b), and p=4m a b−(a+b)/s. This gives exactly (m a b,p m s a,p m s b). For [q] use a=s=1,m=(q+1)/4,b=(p+1)/q.

Conversely take primitive Type II data p=4m a b−(a+b)/s with gcd(a,b)=1, a≤b and s|(a+b). Since c=(a+b)/s≡3 mod4, s<b, a<b and p≥4ab−a−b>a. Thus 3≤q=4m a s−1=(p s+a)/b<p. Then p≡−4m a² mod q. Since gcd(a,s)=1, a=s means a=s=1 and W=[q]. Otherwise put u=min(a,s), B=ceil(max(a,s)/u), v=B u−max(a,s) so either (u,v)=(1,0) or 0<v<u coprime. Now 4m u²<q and the preceding fold produces the canonical expansion of q/(4m u²), which is W or its reverse because reversing a negative expansion replaces its denominator by its multiplicative inverse mod q. This proves exactness.

An arithmetic shortcut to the same full Type II test at q: take y equal to either of the least positive residues −p, −1/p mod q. If y=1 use [q]. Otherwise require 4|y and 4y|(q+1)². Indeed with Y=y, D=−q mod y, D≡1 mod4, this says 4Y|(D−1)². Let h=gcd(Y,D−1), u=Y/h, v=(D−1)/h; then 4u|h by coprimality and m=h/(4u) gives the folded string exactly.

**Full Type I.** Search words [s,W] with positive entries, length(W)≥2, [s,W]=p/q and the matrix entries q,f,g,a above all positive. The certificate is just
    4 K(drop both) | K(W).
For W one may take H(q,f₀), where f₀=−p mod q in (0,q), and allow expansions at one end. Replacing a terminal digit d by d+1,1 increases g by q and a by f, keeping q,f fixed. The mirror operation on the initial digit raises f by q and a by g; then increase s by 1. This suffices since at most one of f,g is ≥q if 4a|q and fg=qa+1. The first digit s may equal 1; a complete search uses q<2p from the smaller unscaled denominator as in the initial chart.

In fact 4a|q gives m=q/(4a), b=s g−a=(p g+1)/q>0, and the Type I triple (m s a,m s b,p m a b). Conversely one has q=4ma, f=qs−p, g=(a+b)/s with fg=qa+1, so taking the canonical tail and the end expansions realizes every Type I. Its canonical tail has length ≥2 because f₀≡3 mod4.

Independent enumeration of the folded Type II generator against the complete earlier chart matched all 3,700 unordered Type II triples over 269 primes ≡1 mod4 below 4,000. The non-unique generating tails were 641 singletons, 2,003 forward and 2,112 reverse. This reorganizes exactly the target: find a positive word of numerator p with a favorable middle-quotient test (I) or prescribed terminal fold (II). A route now is to exploit overlap of continued-fraction words with the same numerator p. A claim that any single inert denominator necessarily supports a fold is already false at length four.



Type I word check: independently generating from canonical and end-expanded HJ tails for q=4,8,…,<2p matched all 8,030 unordered Type I triples over the same 269 primes. Canonical, right-expanded and left-expanded generators counted with multiplicity were 7,221, 2,377, 2,485 respectively.



## The minimum reciprocity defect; 21:43 IST

For hard p≡1 mod8, and an inert integer D (χ_p(D)=−1), put
    y=−p mod D, z=−1/p mod D, k(D)=(y z−1)/D, A=(p+y)/D, B=(p z+1)/D=A z−k(D).
All remainders are least positive. Define κ=min k(D) over inert D. The minimum exists by well-ordering. κ≤1 iff the bichromatic forest criterion succeeds: k=0 means D|p+1 and k=1 gives y z=D+1; conversely for an inert divisor D|p+x with x|D+1 either x=1 or D+1 (then k=0), or 1<x<D and k=1. With r the least quadratic nonresidue, κ≤k(r)<r.

Suppose κ≥2 and take any minimizer D. Then gcd(A,κ)=gcd(B,κ)=1. Otherwise a prime ℓ in this gcd is <r, hence QR; ℓD is inert, has the same y,z and defect κ/ℓ. (A≡0 mod ℓ iff B≡0, since z is a unit mod κ.) In particular if κ is even then A is odd and, since y z is odd, D is even. If 4κ|D then the direct chart j=κ already solves with n=D/4 even without any graph hit.

A uniform constraint: **for every x≥1 and every inert divisor L|p+x or L|p x+1, the least nonnegative h with x|h L+1 satisfies h≥κ.** For L|p+x, z'=(1+h L)/x is the least positive −1/p mod L when x>1 (and is 1 when x=1), and k(L)=h−⌊x/L⌋ z'. For L|p x+1 interchange y,z. Hence both p+x and p x+1 have only QR prime factors for every x≤κ. At x=κ+1, the presence of an inert prime forces *every* prime factor in that integer to be 1 mod x: the inert divisors have h=x−1, hence residue 1; multiplying one by any QR prime factor shows the same for QR factors. Therefore this cannot happen for odd x>1 (factor 2 present), or in p+x unless p≡1 mod x. The theorem fuses the two directions, not just a single shifted test.

Two additional exact exclusion rules for a minimizer:
* For every QR divisor d|A one has (κ/d mod y)≥κ, and for d|B the same modulo z. Here d is coprime to y or z respectively since A divides p+y and B divides p z+1; in the y case assume y is coprime to p. Apply the previous constraint with L=Dd.
* For every QR divisor d|D one has (d y mod D)≥y and (d z mod D)≥z. Indeed the least positive residues y',z' for D/d are y,z reduced modulo D/d; y' z'≥κ D/d+1. As z'≤z, this implies d y'≥y and likewise d z'≥z. Thus, for example, if 2|D then y,z<D/2. More generally no divisor d can create a smaller positive fractional multiple {d y/D} or {d z/D} when d is QR. For d>1 equality is impossible since y,z are units modulo D.

For any D, not necessarily a minimizer, the exact shared Type I test keeping y,z is also simple when y,z≡3 mod4: with h=gcd(k(D),A), a positive k(D) works iff 4 k(D)|D h². Indeed one needs k(D)|a A and 4a²|D k(D), so choose the least possible a=k(D)/h. Then m=D k(D)/(4a²), s=a A/k(D), b=s z−a, as in the chart. This identity accounts for common-factor scaling rather than treating its near misses as hits.

In particular if κ=2 but ES fails, every minimizer must satisfy D≡6 mod8, {y mod8,z mod8}={1,5}, and A,B odd. To see this, 4κ∤D and A odd, D even. For 4|D one would have D≡4 mod8, y≡3 mod8 from p+y=DA, and z≡3 mod8. Write D=4D′. Then χ_p(D)=(−y/D′)=(D′/y)=(−8/y)=+1 using 8D′≡−1 mod y, contradiction. Thus D=2T with T odd and y,z≡1 mod4. Now χ_p(D)=(−y/T)=(−1/T)(T/y)=(−1/T), since 4T≡−1 mod y. Hence T≡3 mod4 and yz=4T+1≡5 mod8. This is not vacuous: p=193, D=22 gives y=5,z=9,A=9; it is an inert defect-2 placement but not a global minimum, since 193 already has good edges.

This κ-framework does not assert κ≤1 in general. The open problem is to force a descent across independent inert divisors or extract a weighted hit if descent stops.



## Added minimum-defect consequences, 21:46 IST

The minimum is always achieved strictly below p (this settles the earlier tentative cutoff). Indeed D>p forces A=1, hence B=z−κ and B y=p κ+1. But D=y+p has χ_p(y)=−1, impossible since all prime divisors of p κ+1 are QR at p when κ≥1. For κ=0 choose an inert factor of p+1, necessarily smaller than p. Thus at a minimizer 1≤y,z<D<p and A,B≥2; both y,z are units mod p. Its inverse partner B is also an inert integer <p with B>z and k(B)=κ^−1 mod z for κ>0, since B D=p z+1 and B≡−κ mod z. This least positive inverse must be ≥κ.

**Mirror gap theorem.** If κ≥2, put W=x−κ for x>κ. If p x+1 has an inert divisor D then its complement is inert too (the whole number is 1 mod p). The uniform constraint above applied to both shows the actual least positive residues d,e mod x of the two divisors satisfy
    1≤d,e≤W,        d e=1+ℓ x,        ℓ≥0.
Indeed each is the inverse residue of its complement. If W²<x+1 then d=e=1, forcing every prime factor to be 1 mod x by multiplying inert divisors by QR factors. This is impossible for x odd>1 (factor 2) or x divisible by 4. In the latter case the character χ_p(D)=(−x/D) is a character modulo x: write x=4t, then (−x/D)=(−t/D), whose fundamental conductor divides 4t. Thus χ_p(D)=(−x/d); d=1 is impossible, and if ℓ≥1 then (−x/d)=(ℓ/d)=−1 since ℓ x≡−1 mod d. In particular ℓ cannot be a square. So:

* For odd x>1 and (x−κ)²<x+1, p x+1 has only QR prime factors.
* For 4|x and (x−κ)²<2x+1, p x+1 has only QR prime factors. More generally every candidate ℓ≤((x−κ)²−1)/x must be nonsquare and permit a factorization 1+ℓ x=d e with both d,e≤x−κ and both Jacobi symbols (ℓ/d),(ℓ/e) negative. These are constraints depending only on the small x, independent of the size of p.
* If x−κ<t<x/(x−κ) and a QR integer t|p x+1 is coprime to an inert divisor D (e.g. t<r is a prime and D a different inert prime), then D t is inert but its residue d t lies strictly between W and x, contradiction. Thus even a single such small prime factor forces the entire mirror shift to have only QR primes.

The direct variant p+x has complementary residue product p instead of 1; applying the inverse-residue constraint on both sides shows p^−1 mod x must be a product of two integers ≤W when x<r (so the full product has positive sign). At 4|x the character still evaluates on either inverse residue, excluding 1. No claim these continued forbidden-shift windows force κ=1.



## Odd and EVEN shift catalogue from the forest, Dec15 21:57 IST

The graph criterion furnishes genuine splits even using shifts x not ≡3 mod4, unlike the usual first denominator. For p≡1 mod24 prime and either N=p+x (direct) or N=p x+1 (mirror), call a graph hit an inert divisor L|N with L≡−1 mod x. In the direct case the edge is x—(p+x)/L; in the mirror case use the edge (L+1)/x—(N/L+1)/x, with middle digit x, since N/L≡−1 mod x. In both constructions L determines the sign. At x=1 the direct formula suffices, so the mirror conversion at x=1 need not be invoked (the mirror formula itself still works). The following are equivalences for absence of that graph hit, not statements about all ways to solve ES.

Write Q_d(T) if every odd prime r|T has (−d/r)=+1. For odd prime r|N the sign χ_p(r)=(−x/r) is the same on either side, except when p=r, which cannot occur here. Factor 2 is always QR. Then:

* x=1,2,3,4,7,8,15: absence iff Q_d(N) with d respectively 1,2,3,1,7,2,15.
* x=6: absence iff Q_6(N) or Q_3(N).
* x=12: absence iff Q_3(N) or Q_1(N).
* x=24: absence iff at least one of Q_1(N), Q_2(N), Q_3(N), Q_6(N).
* x=5: N=6T. Absence iff Q_5(T) or every prime factor of T is 1 mod5.
* x=20, provided p≡1 mod7: N=21T. Absence iff Q_5(T) or every prime factor of T is 1 mod5.

Proof: x=1,2 are immediate as N is odd at x=2. At 3,4 an inert odd prime is already −1. At 7 and 15 the residues of 2^j for 0≤j≤2 and 0≤j≤3 respectively exhaust the kernel of the corresponding odd Jacobi character. Since N contains the required power of two, any inert prime times a suitable power of two hits. At x=8 the inert residues 5 and 7 both hit using 3|N. At 6 record the two signs (−3/r),(−6/r) on every prime divisor. Products over divisors fill the F₂-span; hitting means both negative, and failing means one sign always positive. At 12, −1 is characterized by both (−1/r),(−3/r) negative, the latter also being the inert test. At 24 the units form an elementary 2-group and −1 is automatically inert. The subgroup generated by the factors equals all divisor residues, so absence is equivalent to an odd character vanishing (taking +1) on every prime factor; the four odd characters are exactly those displayed. For 5, inert primes with residue 2,3,4 can be multiplied by 2,3,1 respectively from 6 to give a hit; the only possible inert residue left is 1. If present every QR prime in T must also be 1, since adjoining it to an inert prime must leave an allowed inert residue. Conversely all prime factors 1 leave only divisor residues {1,2,3} from the forced 6. For 20 the inert residues are 11,13,17,19; the factor block 21 lets all but 11 hit, and multiplying the latter by any QR factor forces it to be 1 mod20. This gives the same alternative, and its sufficiency follows from {1,3,7}·{1,11} avoiding 19.

Application to a simultaneous pointed residue (no isolation of one particular p). Suppose p≡1 mod840 and p≡2 modulo both 11 and 13. The primes 11 and 13 are inert at p. Then absent all hits:
  (p+20)/21 and (5p+1)/6 have every prime factor 1 mod5 (both contain 11);
  6p+1 has every prime factor 1 mod3 (contains inert 13);
  p+24 has every prime factor 1 mod4 (13 excludes Q_6, 5 excludes Q_2 and Q_3).
And the earlier full c=11 two-channel test strengthens this to: every prime divisor of (p+11)/156 is 1 mod11 because 13 supplies the unique exceptional factor. These are simultaneous constraints on five affine forms, not a contradiction. The signed circle classification is related to the standard quadratic-obstruction method (HexagonMath 2612.00589v2); no novelty claim.



## Centered lift theorem for exact shift failure, Dec15 22:08 IST

**Setup.** Prime p≡1 mod4, shift c≡3 mod4, p>c, t=(c+1)/4, suppose p≡1 mod 4t. Write K=(p+c)/4=tN. Let H=ker χ be the kernel on units mod c of χ=(−c/·), an odd character, so −1 supplies a complementary order-two factor. Suppose H=⟨h⟩ cyclic of order s, with
    Div(t)/Div(t)={h^j: −L≤j≤L},   0≤L<s/2,   R=s/2−L−1≥0,   4R≤s.
The factors of t have positive character (or check the displayed equality). List the prime factors of N with multiplicity, and **append N itself once more**. For each listed r write r=(−1)^e h^u, e∈{0,1}, and let δ be the centered representative of u−es/2 mod s in [−s/2,s/2). Call e=1 inert. Let S=Σ|δ|, d=min_{inert}|δ|.

**Conclusion.** No split at the first denominator K (neither Type I nor II) iff:
1. no inert factor occurs; or
2. S−d≤R; or
3. 4R=s and all inert |δ|=R while all noninert |δ| are 0 or s/2.

This is an exact scalar condition, not a heuristic. Proof: in the earlier direct-shift test, success means a divisor ratio of N or a product of two divisors of N falls in −Div(t)/Div(t). Signed subproducts of our extended list (exponents −1,0,+1) realize precisely the union of these two sets and inverses, by varying the exponent on the appended N and using individual prime occurrences. Thus failure says every odd-inert signed sum of δ's has circular distance ≤R from 0. The appended N makes the number of inert entries even. A single inert entry therefore has absolute weight ≤R, and every other entry has weight ≤2R (difference of two permitted sums by adjoining it to a singleton). Form an arbitrary odd sum starting with one inert, then append arbitrary inert pairs and noninert singletons. Each increment has size ≤2R. If 4R<s no step can jump between different translates of [−R,R] by s, so every such sum lies in that same interval on the real line. The largest possible absolute real sum is S−d, by taking all signs to agree and omitting a least-weight inert entry. This also proves sufficiency.

At 4R=s, if every inert is extremal, comparison with both +R and −R forces each other weight to be 0 or s/2; conversely every odd sum then lands at ±R on the circle. Otherwise one interior inert exists, so no noninert increment can have size 2R and two distinct extremal inert entries cannot coexist (add both as +R to the interior one). Again no jump between translates is possible. This proves the boundary case.

Examples (c,t,h,s,L,R):
  (11,3,3,5,1,1/2), (23,6,2,11,4,1/2), (39,10,2,12,4,1),
  (47,12,2,23,6,9/2), (95,24,2,36,8,9).
All equalities can be checked by powering and listing t's divisors. At c=95 the extra case is exactly support in {1,39,58,77} mod95, i.e. primes 1 mod19. It is genuine: N=457², S−d=27>9 but both channels fail (an arithmetic test of N, no primality assertion on 96N−95).

**Pointwise consequence at c=39.** At p≡1 mod120 and p a nonsquare mod13, failure requires p≡2 or 7 mod13 and all prime factors of (p+39)/40 equal 1 mod39 except precisely one inert prime ≡p mod39 (=28 or 7 respectively), multiplicity one. Indeed the appended N is inert since p≡1 mod3, hence N≡p mod39. The possible inert weights −1,0,1 correspond to residues 7,14,28. The middle residue is excluded by mod3. Since S−d≤1 and N contributes 1, if d=0 then S=1, impossible because the nonzero centered weights of the original factors must sum to δ(N)=±1 mod12. So d≥1, S≤2, proving the assertion, and conversely these patterns fail. In particular p≡1 mod16 is then forced by v₂(p+39)=3, enabling the next c=47 test. In the pointed class p≡1 mod840, p≡2 mod11,13, the earlier norm and 11 restrictions now require one new inert prime r≡28 mod39, r≥67, r|(p+39)/40 and **all** cofactor primes ≡1 mod39. This is a genuine forced external vertex, not yet a split at it.

Checks: for each of the five rows and all 1≤N≤25,000 coprime to c, direct enumeration of divisor residues of K=tN and their products/ratios matched the predicted two-channel failure, including 105,444 arithmetic instances in total. Separately all 25,177 direct/mirror tests in the preceding odd/even norm catalogue on p≡1 mod24 below 10^5 matched explicit divisor enumeration. No assertion that any of these criteria solves every prime, and no novelty claim.



## Two-arc or four-arc extension, Dec 15 22:25 IST

The scalar theorem extends beyond 4R≤s. Retain the cyclic interval hypotheses but omit that inequality and let h₀=L+1. Now append N^{-1} instead of N (the signed test is unchanged). Ordinary subset sums of the exponents u live on the circle of circumference s, colored by parity of their inert factors. The total is zero, with even parity, so each color class is symmetric under negation. Failure is equivalent to separation of opposite colors by distance at least h₀: any signed subproduct is the quotient of ordinary subsets.

**If s<6h₀**, failure with at least one inert factor is equivalent to passing one of these two tiny tests, m=2 or m=4. For each item choose its nearest center j s/m of parity j≡e mod2 (j mod m), taking the signed residual δ in the centered interval. For ordinary subsets, track the minimum and maximum total real δ in each grade (sum of j modulo m) by the elementary two-choice update. Require all grades nonempty and
    s/m + minδ(grade j+1) − maxδ(grade j) ≥ h₀
for every cyclically consecutive pair. This uses only m states and linear time after factorization. Passing either test suffices even if s≥6h₀ by the real separation of the grade ranges; the converse is the assertion.

Proof: if failure, around the circle the number of color changes is even and each consumes a gap of at least h₀, so equals 2 or 4. If two, the same-color runs lie in arcs around 0 and s/2 of half-widths a,b, with a+b≤s/2−h₀<s/3, by symmetry and the ordinary empty subset at 0. Individual residuals have the indicated lifts in these arcs, and no addition of two disjoint subsets can jump to a different lift: the difference of the two addend residuals' sum and the resulting residual is a multiple of s smaller in magnitude than s. Thus the two-state test passes.

If four, the even runs are again about 0 and s/2 with half-widths a,b. The odd runs are [u,v] and [−v,−u] where a+h₀≤u≤v≤s/2−b−h₀. In particular a+b+v−u≤s/2−2h₀<h₀. The grade centers are now 0,s/4,s/2,3s/4. Adding two disjoint subsets respects grades: for two even arcs this follows because any sum has deviation ≤2max(a,b)<s/2−max(a,b) (indeed 3max(a,b)<s/2); even near 0 preserves the odd orientation and even near s/2 reverses it. Two odd terms of opposite orientation sum within v−u of 0; two of the same orientation sum between 2u and 2v up to sign, hence cannot reach the 0 arc. Every individual or subset residual has size <s/6, since max(a,b)<s/6 and |u−s/4|,|v−s/4|≤s/4−h₀<s/12. Thus again real addition has no jumps. All four grades appear. The narrower 4R≤s criterion above is recovered by resolving the possible boundary configurations. Random comparison of direct signed sums against this test on 42,600 synthetic zero-total lists (3≤s<80) matched exactly.

At c=19 with p≡1 mod20, h=4,s=9,L=1, h₀=2, this gives an additional exact test outside the former scalar range. For p nonsquare mod19 and N=(p+19)/20, the following are the only failures with residue p=2,3,8 respectively, displaying non-1 prime residues of N with multiplicity:
 2: (2), (4,10), (5,8), (2,4,5), (8,10,10), (2,2,10), (2,4,10,10), (2,2,2,5), (2,2,2,10,10).
 3: (3), (9,13), (3,3,13).
 8: (8), (2,4), (2,2,2).
The inverse classes p=10,13,12 use the termwise inverse lists. All other nonsquares hit already from the appended item. The finite enumeration can be checked directly by growing signed subset-residue sets: start with one inert item, discard a list whenever −1 is reached after adjoining the forbidden interval {1,4,5}, and stop when no surviving extension. The exact cutoff calculation: for S a set of signed products set G(S,b)=S ∪ bS ∪ b⁻¹S mod19. Grow sorted multisets P starting at single nonsquares r, retaining only those whose signed products S_P (iterate G from {1}) avoid {18,15,14}; adjoin each b=2,…,18 without further restrictions and deduplicate sorted lists. Numbers surviving at lengths 1,…,7 are 6,37,52,35,16,7,0. For each retained P with product Z nonsquare, check G(S_P,Z) once more against {18,15,14} to get the displayed table. Every possible failure arises because it contains an inert prime and deleting factors only shrinks signed products. This calculation is finite, not an empirical cutoff on N.



## A general inverse obstruction by signed subset spectra (candidate, Dec15 22:27 IST)

This applies to **every** shift c≡3 mod4 below p, without smoothness or c+1|p−1. Let K=(p+c)/4. In the finite group G=(ℤ/c)^× list the n prime factors of K with multiplicity and append p (so n counts p as well). Write A for their ordinary subset-product set. Then failure of both channels at K is exactly A∩(−A)=∅: the ratios A/A include Div(K)/Div(K) and p^{±1} times that set. Since K≡p/4, the latter tests are equivalent to −1/(4K) in Div(K)/Div(K), as required. This is an elementary starting identity; no priority claim.

**Inverse bound.** If both channels fail, some odd multiplicative character χ mod c satisfies
    Σ_i ‖argχ(g_i)/(2π)‖ ≤ (4/π²) Σ_i d_i(2+log(1/d_i))
      ≤ (4/π²) T(2+log(n/T)),
where g_i are the listed entries, M=|A|, d_i=1−|A_{−i}|/M, A_{−i} formed by deleting item i, T=min(log M,n/2); logs are natural, ‖·‖ distance to the nearest integer and zero terms by continuity. In particular the right side is O(log²(2M)) independently of n, since d_i=0 or d_i≥1/M. One may first quotient by the stabilizer H of A, replacing M by M/|H|, n by the number of entries outside H, and the d_i by the corresponding reduced quantities. The resulting χ is trivial on H.

Proof: order items and choose the lexicographically earliest binary word representing each element of A. The projection of these M words deleting index i is injective as a set of distinct strings under the reduced-product map: if two different projections gave the same product, replacing the lex-larger by the smaller while keeping the deleted coordinate fixed would improve its full representative. Thus the projection has size ≤|A_{−i}|. Loomis–Whitney or ordinary entropy subadditivity on projections gives M^(n−1)≤∏|A_{−i}| (compare Gyarmati–Matolcsi–Ruzsa https://arxiv.org/abs/0707.2707). Hence Σ d_i≤log M, also d_i≤1/2. Jensen proves the last inequality.

Draw a character χ with probability proportional to |Σ_{a∈A}χ(a)|². Orthogonality gives E Reχ(v)=|A∩vA|/M. Half the mass lies on odd characters since −1 translates A disjointly. Also |A∩g_i A|≥|A_{−i}|, so by the symmetric-difference triangle inequality
    E_odd[1−Reχ(g_i)^j] ≤ 2 min(j d_i,1), j≥1,
where Reχ(g_i)^j means the real part of the j-th power. Now Σ_{j≥1}(1−cos(2πj x))/j²=π²‖x‖(1−‖x‖)≥π²‖x‖/2. Sum over i, using Σ min(jd,1)/j²≤d(2+log(1/d)) by integral comparison. Some odd χ attains at most the stated mean. If d_i=0 this χ is identically 1 there, and taking the stabilizer quotient is legitimate since −1 survives in the quotient.

This is a concrete necessary condition **simultaneously on the actual multiplicities** if both channels miss at an arbitrary c. The proof uses uniform measure on A, not the multiplicity-weighted subset-sum distribution; a character taking −1 on an entry need not have zero Fourier mass here. This concentration result by itself does not force ES. Proof idea to strengthen: replace log² M by O(log M) if a stronger entropy inequality for the d_i holds. That stronger inequality is unproved; the argument above does not assume it.


Next checkpoint: 2026-12-15-persistent-mixed.md (mixed-marker Type I constructive transfer, sharp bound and barrier).
