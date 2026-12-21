> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Exact Farey formulation and quadratic orientation invariant (candidate), 2026-12-15 22:04 UTC

p prime ≡1 mod4. A complete elementary test is: some s≡3 mod4 and two positive divisors a,b either of K=(p+s)/4 (II) or of T=(ps+1)/4 (I), with s|a+b. In II s≤a+b≤2K implies s≤p and hence s<p, in I gcd(T,s)=1 automatically. Divide both divisors by their gcd h, coprime to s, and rename a,b. Then u=(a+b)/s and m=K/(ab) or d=T/(ab) integral. The corresponding triples are (mab,pmua,pmub) or (dua,dub,pdab). Conversely clear denominators: at least one, not all three, are multiples of p. For II write the two as pza,pzb with (a,b)=1; the third x gives (4x−p)zab=x(a+b). Hence ab|x, x=mab; then s=4x−p coprime to m, so s|a+b.

In I, let g=gcd(za,zb)=z, (a,b)=1, 4/p=1/(za)+1/(zb)+1/(pc), p∤zab. Then c(4zab−p(a+b))=zab, gcd(4zab−p(a+b),ab)=1, so L=4zab−p(a+b)>0 divides z. Put d=c/(ab)=z/L, hence p(a+b)=(4dab−1)L, p∤L since p∤z, so L|(a+b); s=(a+b)/L=(4dab−1)/p, ≡3 mod4 and T=dab. In II p∤m follows from x unmarked. 

Geometric form. A central reduced cusp C=4t/s with s>0 and gcd(4t,s)=1 has a left arm through a Farey neighbor y/b<C (4tb−sy=1), then an exterior point still further left; mirror on the right via x/a, sx−4ta=1. Type II exteriors are 4ℓ/p,4k/p and outer edges are Farey edges (py−4ℓb=4ka−px=1). Type I exteriors are 4ℓ/1,4k/1, outer determinants p (y−4ℓb=4ka−x=p). Two arms of one type on opposite sides at the same C give exactly the above test:
II: K=b(pt−sℓ)=a(ks−pt).
I: T=b(t−sℓ)=a(ks−t).
In particular s≡3 mod4 and a+b≡0 mod s automatically. Conversely given the divisors choose t≡(4b)^−1 mod s. y=(4tb−1)/s,x=(4ta+1)/s, ℓ=(P t−M/b)/s, k=(P t+M/a)/s, with (P,M)=(p,K) or (1,T), are integral by 4M≡P mod s. The II exterior labels are necessarily units modulo p.

Orientation invariant: Color a mediator by the Legendre symbol χ_p of its positive denominator. Every left arm at C has color (t/s) (Jacobi), every right arm has opposite color, independently of type. Indeed every divisor b of K or T coprime to p satisfies χ_p(b)=(b/s), since for odd prime q|b, (p/q)=(−s/q)=(q/s) by reciprocity, and 2|M implies s≡−p mod8. For II consider s<p as automatic for a double arm, or individual arms with p∤s; then χ_p(b)=χ_p(ℓ) too. For I always p∤b, even if p|s. Now 4tb≡1,4ta≡−1 mod s finish. Thus, for fixed type, absence of ES means at each cusp all incoming arms have the same mediator color. Not sufficient simply to find both colors at different cusps.

Generalization: the same conclusion of an ES (not the exact color law as written) holds if central numerator is ANY h coprime to s≡3 mod4. Then p+s=b(hp−4sℓ)=a(4ks−hp), or ps+1=b(h−4sℓ)=a(4ks−h). If h odd divide a,b by 4; if v₂(h)=1 divide both by 2. In the latter case v₂(a)=v₂(b)=v₂(4M)−1, so resulting divisors of M still satisfy sum 0 mod s. If p|s in II, the same upper bound after this elementary reduction rules it out. This removes the numerator constraint, not the denominator condition s≡3.

Sanity check independent of analytical estimates: direct V8 enumeration right from divisor pairs for all 329 p≡1 mod4 below 5000, s=3,7,...,119 (II restricted s<p). 108,334 I and 70,202 II left arms checked for exact identities and colors; 16,579 and 7,589 detected opposite entries with one representative per seen residue, every reduced triple verified by BigInt 4xyz=p(xy+xz+yz). No universal claim. Literature overlaps ordinary ceiling continued fractions, e.g. https://arxiv.org/pdf/2605.04551 §2, and divisor parametrizations, e.g. https://arxiv.org/pdf/1107.1010, so no novelty claim.

Gap: prove at least one left/right collision, not merely that some cusps are occupied. Lower spokes all point one way at their upper endpoint: p-grid point 4i/p has left/right Farey parents of denominators b and p−b, 4ib≡1 mod p; any monotone two-edge lower s<p must use the unique parent denominator <p/2, with p<4bj<2p, s=4bj−p (or mirrored). A j always exists. There are only O(p log p) such spokes, versus ≍p² lower cusps, making naive pigeonholing insufficient.


## Unified two-edge criterion and dilation law, 22:10 UTC

Keep only 0<s<p, s≡3, K=(p+s)/4 and C=4t/s. Put P=4ℓ/p. Besides an ordinary II arm (4tb−sy=1, py−4ℓb=1), use a **flipped** arm ending at pP=4ℓ with inner determinant p and outer determinant 1: 4tb−sy=p, y−4ℓb=1. Then K=b(t−sℓ), 4tb≡p mod s; gcd(y,b)=1. Conversely the flipped left arms, modulo translation by 4, are exactly **p times** the ordinary left arms, since the latter mediators y/b dilate to py/b (unit denominator b|K<p); similarly for right arms. Opposite arms are not required to have the same type. Two ordinary or two flipped give II. One ordinary and one flipped give I at the first unmarked denominator K: if the chosen signs give ordinary b and opposite flipped a then a+p b≡0 mod s. With u=(a+p b)/s and d=K b/a (integer as a|K) we have 4d≡−1 mod s (p≡4K), d|K² (b|K), and direct factorization of s/(pK) uses (sy−pK)(sz−pK)=(pK)². Since d≡−1/4 mod s and K≡p/4, take sy−pK=p²d, sz−pK=K²/d, i.e.
      4/p=1/K+1/[p(K+p d)/s]+1/[(p K+K²/d)/s].
Conversely every split has an unmarked K in p/4<K<p/2. In I by the normalization above writing e=(a+b)/L, with a≤b, 4K−p=f>0, e f=4d a²+1, p e=4d a b−1, hence f<p as b>a and a=b=1 impossible. In II K<p/2 directly. In I y,z are one marked and one unmarked, so p² divides exactly the factor sy−pK from marked y, giving a positive divisor d of K² with 4d≡−1 mod s. Split d=uv into divisors of K and take a=K/u, b=v. In II both factors have exactly one p (their product has valuation two), so the analogous d|K² satisfies d≡−K mod s and gives a+b≡0.

Thus if D is the ordinary left set of t mod s, D∪pD is disjoint from −(D∪pD) precisely on a double miss. D={1/(4b) : b|K} is invariant under t↦1/(4pt) by complementing divisors. Its enlarged set is invariant under t↦1/(4t). If (p/s)=−1, successive occupied centers along t,pt,p²t,… with the same orientation have alternating ordinary mediator colors until the first gap. This is an obstruction, not a proof of collision. Arbitrary exponents of p in place of one are NOT justified. The same-K divisor projection agrees with https://arxiv.org/abs/2609.09204 and earlier reciprocal charts.



## A sharp three-level Farey collision theorem (candidate), 22:20 UTC

A route toward existence: it now suffices to force **small determinant**, not determinant 1, between opposite-color mediators. This applies to BOTH channels, without fixing the central cusp or the shift. It is also clear exactly how the automatic local argument can fail at every determinant ≥4. This does not prove small determinant exists for all p. No novelty claim.

Let p be prime ≡1 mod4, χ=χ_p. Consider increasing rational paths
  II: 4ℓ/p < y/b < x/a < 4k/p,
  I:  4ℓ/p < y/b < x/a < 4k,
with the TWO OUTER edges ordinary Farey neighbors, i.e. py−4ℓb=1 in both cases and 4ka−px=1 (II), 4ka−x=1 (I). The positive middle determinant is D=b x−a y. Put d=k−ℓ (II), d=p k−ℓ (I), h=gcd(a,b).

**Exact local test.** In either channel, if D | d h² we have an ES solution. In fact h|D, A=a/h, B=b/h, U=D/h, m=d h²/D and
  II: pD=4dab−a−b  gives  4/p=1/(mAB)+1/(p m U A)+1/(p m U B).
  I:  pD=4dab−p b−a gives 4/p=1/(mAB)+1/(m U A)+1/(p m U B).
These are direct identities. A successful path always has the required color change: χ(b)≠χ(a) in II, χ(b)≠χ(D) in I, when the relevant labels are units. Conversely, in either channel a normalized solution produces such a path. For II take (a,b,D,d)=(A,B,U,mU) in the earlier normalization, choose ℓ so 4ℓb≡−1 mod p, and k=ℓ+d. Then 4k a≡1 mod p. For I use (mAB,mUA,p m U B) with gcd(U,B)=1 from the unmarked pair; A is the old u, coprime to B,U since A|(B+U). The split equation gives p(U+B)=A(4m U B−1), p∤A. Set (a,b,D,d)=(A,B,U,mU) and ℓ=p k−d for any k, giving py−4ℓ b=1 with y=4k b−(4d b−1)/p, x=4k a−1.

**Small determinant theorem.** Whenever D∈{1,2,3}, the color change alone implies D | d h². All unit requirements are automatic for those three determinants. In fact without any color requirement in I, if D=1 the path is exactly a negative length-three continuant: b=Q a−1, p=(f Q−1)a−f with f=(4d+1)/Q, f,Q≡3 mod4. D=2,3 also permit genuinely nontrivial h>1. The D=1 assertion in II corresponds to u=1.

Proof. In II put Q=4d b−1. Then pD+b=Q a. The outer edges give p∤ab, hence p∤Q. In I put Q=(4d b−1)/p, an integer since py−4ℓ b=1 and d=p k−ℓ. Then D+b=Q a. Both Q≡3 mod4, and
  II: χ(ab)=χ(Q)=(p/Q)=(−bD/Q)=−(D/Q).
  I:  χ(b)=(b/Q)=−(D/Q).
In II all divisors of d b are quadratic-symbol +1 modulo Q, since Q≡−1 mod 4d b; in I χ(b)=(b/Q) by pQ≡−1 mod4b as in the orientation lemma. These formulas use Jacobi symbols also for composite Q. For II gcd(D,Q)=1 follows from pD+b=Q a, gcd(b,Q)=1; I analogous. Thus χ(b)≠χ(a) or χ(b)≠χ(D), respectively, is exactly
   (D/Q)=1 (II),       (D/Q)=(D/p) (I, p∤D).
In I p|a would imply D≡−b mod p and no opposite colors. If D=2, these signs say Q≡−1 mod8 (II), Q≡−p mod8 (I). For D=3 the same holds mod12. In each case D|d b. If D|b then D|a by the equations above and D|h; otherwise D|d, proving the claim. More generally if D|d h² then χ changes: any prime ℓ with odd vℓ(D) divides d or h. This gives (D/Q)=1 for II or (D/Q)=(D/p) for I when p∤D, by reciprocity term by term.

**Local sharpness.** For each D≥4 there are increasing paths in each channel with χ changing but D∤d h², even for infinitely many hard primes p≡1 mod840 and h=1. Select a prime Q≡3 mod4 coprime to D, with (D/Q)=1 but Q≢−1 mod4D. There are at least φ(4D)/4>1 such classes before excluding −1: among units of sign 3 mod4 the quadratic character of D is either constant +1 or balanced, since −1 lies in this coset and has character +1. Take Q>840 by Dirichlet. In II take b=1,d=(Q+1)/4,p≡−1/D mod Q and p≡1 mod840 prime, a=(pD+1)/Q. In I choose b≡−D mod Q, coprime to 840D, and a=(b+D)/Q. Take p≡1 mod lcm(840,4D), p≡−1/Q mod4b prime (compatible since Q≡3 mod4), d=(pQ+1)/(4b). These data generate the paths by the formulas above, and have the promised colors and no direct collapse. They do NOT exclude any other paths or any other ES construction.

**Exact implementation checks.** Enumerated all b≤200 excluding p|b for p≡1 mod4 below 10,000 and D=1,2,3, enumerating a|pD+b with d=((pD+b)/a+1)/(4b) integral in II, and Q|D+b with d=(pQ+1)/(4b) integral in I. On retaining only the opposite colors: II counts (6478,4531,2601), of which (0,2628,1228) had h>1; I counts (3060,2361,894), of which (0,1195,345) had h>1. All outer vertices, middle determinants, m integrality and BigInt reciprocal identities checked directly. Every tested prime had a hit. Larger ordinary-only sieve independently hit all 811,623 primes in the six hard classes between 5,000,000 and 500,000,000. These finite checks are not a proof or a conjectural estimate.

**Remaining precise problem.** Force a path with D≤3 and the indicated color mismatch, or some path with D|d h² without requiring D small. Multiplying slopes by a color sign alone cannot replace the divisibility after level 3; the explicit sharpness construction rules that out.


## Exact bounded-denominator front end, 22:25 UTC

For each fixed p prime ≡1 mod4, detecting **all splits from all opposite-color paths at D≤3** needs only three families of ordinary factorizations at bounded shifts x:
  pD+x,  p+x,  p x+1,    x≤L=smallest positive integer with L³−6L≥9p.
For just D=1,2 take L³−4L≥4p. This is a deterministic criterion, not statistical, with L=O(p^⅓). The raw determinant may be 2 or 3 and h=D, in which case the previous proof already gives normalized U=1. The unified formulas below search U=D/h, so that case is covered in the D=1 list. In what follows D denotes this **normalized level**. Extra nonprimitive representations are harmless.

For a level D∈{1,2,3}, use the cutoffs
  L_O³−2D L_O≥D² p,   L_M³−(D+1)L_M≥D p
with the smallest admissible positive integers. Check the following at x≤L_O for O and at x≤L_M for M. A single hit suffices. All letters positive.
1. O1: q | pD+x, q≡−1 mod 4xD. Set a=x, b=(pD+x)/q, m=(q+1)/(4xD).
2. O2: 4D²|x, m=x/(4D²); q|p x+1, q≡−1 mod 4mD. Set a=(q+1)/(4mD), b=((p x+1)/q+1)/(4mD).
3. M1: f | pD+x, f≡−p mod 4xD. Set a=x, b=(pD+x)/f, m=(p+f)/(4xD).
4. M2: p+x≡0 mod 4D, a | (p+x)/(4D), a≡−pD mod x. Set b=(pD+a)/x, m=(p+x)/(4aD).
5. M3: p x+1≡0 mod 4D, b | (p x+1)/(4D), b≡−D mod x. Set a=(b+D)/x, m=(p x+1)/(4bD).

In O return (mab,p m D a,p m D b); in M return (mab,m D a,p m D b). Each is correct by substitution. Conversely for O the equation is
   pD=4m D a b−a−b,  (4mDa−1)(4mDb−1)=4m D² p+1.
At least one of a,b,4mD² is ≤L_O: otherwise D²p=(4mD²)ab−D(a+b)>L_O³−2D L_O by monotonicity in this range. In M write f=4mD a−p, Q=(4mD b−1)/p, so
   f b=pD+a, Q a=b+D, f Q=4mD²+1.
These are positive integers for the normalized paths; in particular the mixed p does not divide a by the opposite-color condition. Conversely any normalized mixed solution with p∤a gives the same relations. At least one of a,f,Q is ≤L_M since pD=a f Q−a−D f. These are precisely the first, second and third M cases.

The argument works for arbitrary D at its own two cutoffs; what is special about 1,2,3 is that a merely opposite-color raw path of any of those determinants normalizes without another divisibility check. Without a bound on D the overall search is NOT asserted to cost cube-root. Only the number and length of the factorization inputs are claimed, not a running-time theorem.

Checks: the sets of actual unordered triples from the five slices matched direct unrestricted m,a enumeration at each D=1,2,3 for all 329 primes ≡1 mod4 under 5000. O counts (1726,784,444) and M counts (2916,1744,672), deduplicated separately per level. As a nontrivial separation, p=8,813,281 prime ≡1 mod840 has no ordinary opposite-color D=1 or 2 paths, but exactly two O triples at D=3 (a,b,m)=(7,22502,14),(10,110627,2). The mixed D=1 test succeeds independently; e.g. M2 with x=3 yields (a,b,m)=(281,2937854,7841) and triple (2203321,6473035413134,203020213590395134). No claim that every prime admits any of these five small slices.
