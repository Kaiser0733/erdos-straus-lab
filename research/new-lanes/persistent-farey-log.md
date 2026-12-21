# Logarithmic windows: a convergence theorem and the remaining narrow determinant band
2026-12-16. Supplement to 2026-12-16-persistent-farey-threshold.md and 2026-12-16-persistent-farey-rigidity.md. This is a candidate search-barrier theorem, not a pointwise solution or a novelty claim.

Keep exactly the notation P, O, M, R_h, W and Φ in the threshold note. Here h is the marker, D its level, and L=2^j indexes the range L²≤h<4L². Let w_j be any nonnegative summable sequence. Fix η>0. For ≫_{w,η} X/(log X)^(3/2) primes p≤X in P, every O certificate at any level, and every M certificate outside
   h^(1/2−η)<D<h^(1/2+η),
satisfies R_h(p)>w_j L. One may always replace η by a smaller positive number. In particular for D=1 in both channels the divergent result of the threshold note has a matching summable-width obstruction. Constants and the threshold for X can depend on the whole sequence. At all M levels together this argument does not settle the band D≈√h. The earlier power-gap theorem has no such omission.

## 1. Reduction to strips

Let Y be a large fixed cutoff and use exactly the progression classes in section 4 of the threshold note. Let M₀=840∏_{11≤r≤Y, r prime}r, and let S be the classes modulo M₀ equal to 1 mod 840 and square units other than −1 at the remaining prime factors; set ρ=|S|/φ(M₀). By (L) of that note, the count of eligible primes is ≥cρW(M₀) X/(log X)^(3/2) with c absolute. Markers up to Y are impossible. Since w_j→0, any sufficiently large marker with R_h(p)≤w_j L must have h≤8p by the large-marker argument in the threshold note.

The following parts of the search have only O(L^(2−σ)) possible ordered data per box for some σ=σ(η)>0. As in section 4 there, any such family costs a vanishing fraction of the lower bound as Y→∞, by applying (U) for h≤√X and counting integers for larger h.
* For O, the r>0 case in section 1 of the threshold note, with O_ε((1+w_j L)L^(2/3+ε)) data. The r<0 case is impossible for large j, and diagonal cases do not occur for p∈P.
* For M, all wrapped cases cost O_ε((1+w_j L)^(1+ε) log(2L)), by (G) and its terminal seed bound.
* For M, the unwrapped cases with D≥L^(1/20) and D≤h^(1/2−η). For fixed c=Q−f, the small-D argument of the companion note bounds their count by
     O_ε(L^ε (L^(1−2η) + L·L^(−1/40))).
  Indeed in its weighted sum, restricting D≥H saves H^(−1/2) since for every g|c²+4,
     ∑_{D≥H,d(g)|D} √g D^(−3/2) ≪ H^(−1/2),
  by splitting at d(g)=H and using √g≤d(g). The unweighted term counts only D≪L^(1−2η). There are O(L) possible c.
* For M, if D≥h^(1/2+η), then m≪L^(1−2η); for each m,c the Pell argument costs O_ε(L^ε) possibilities.

All remaining forbidden classes can be overcounted as follows, with 1≤D≤L^(1/20):
   h=(fQ−1)/D,    D² | fQ−1,    p ≡ −f mod h,
   2≤f≤4√D L,    |u|=|Q−f|≤w_j L.
For M this follows from the unwrapped equations. For O the r=0 case after orienting has h=ut−1, u=4ma², D_old=ta. Depending on the original order, p is −u or −t mod h, and |u−t|≤w_j L. Here use D=1 and (f,Q)=(u,t) or (t,u); we are not claiming the original level had to be one. The symbol u in this exception paragraph denotes the earlier variable, not the strip coordinate.

Boxes w_j<L^(−1/5) are already negligible by the power bound in the threshold note. In the rest take W₀=⌊w_j L⌋≫L^(4/5). Eventually w_j≤1. For each D and each of at most D² allowed pairs of residues (f,u) mod D², write each coordinate in its residue class. The rectangle in the two new coordinates has side lengths ≫L^(7/10): the original side lengths are of orders √D L and W₀. Counting every residue pair costs at most
   O(w_j L²/D^(3/2))
points for a given D. The problem is to preserve this bound on average with the weights of the progression sieve, not to multiply by an unbounded divisor-function loss.

## 2. A bounded-average local product

For h≤√X, use (U) at lcm(h,M₀) exactly as in the threshold note. Relative to ρ W(M₀) X/(log X)^(3/2), a datum with g=gcd(M₀,h) costs at most an absolute constant times
   [Φ(g)/Φ(h)] · |{v∈S: v≡−f mod g}|/|S|.
This equals at most a constant times 1/h times a local product. Primes dividing 840 cost an absolute constant. At any r≥11 dividing h the factor is
   r/s_r · 1_{−f ∈ S_r},       r≤Y,
   r/Φ(r),                     r>Y,
where S_r is the set of s_r permitted square residues at r. For r∤h take 1. Powers do not change these factors. Factors at primes dividing D cost at most 3^ω(D). For r∤D the test r|h is exactly f(f+u)≡1 mod r. Denote the corresponding nonnegative factor by F_r∈[0,3]. It is 1 outside that congruence. For uniform independent f,u mod r,
   E F_r = 1+O(1/r²),   E|F_r−1|≪1/r.
Indeed the congruence has r−1 pairs, and at r≤Y the contribution on those pairs has sum r. The rectangle coordinates from section 1 still give independent uniform residues in this model because r∤D.

We need the following uniform bound for the actual rectangle, without regarding its residues as independent:
   average ∏_{r≥11, r∤D} F_r ≪ 1.                                  (A)
Throughout the enlarged rectangle |f(f+u)−1| is nonzero (f≥2) and at most L³ for large L, so only a bounded number of primes >L^α can affect the product, for any fixed α>0. Choose α=1/1024 and B=128. For i≥0 group the primes from 11 through L^α, omitting those dividing D, in bands
   L^(α·2^(−i−1)) < r ≤ L^(α·2^(−i)).
Each has ∑1/r≤C₁ for a fixed constant by Mertens. Ignore empty bands. Write I_r for the congruence indicator, n_i=∑ I_r in the band, and b_i=i+1. Thus ∑ α·2^(−i)n_i≤6 pointwise. Put G_r=F_r−1.

In each band use either of these polynomials:
   P_i = ∑_{|A|≤b_i} ∏_{r∈A} G_r
           + 4^(b_i+1) ∑_{|A|=b_i+1} ∏_{r∈A} I_r,
   H_{i,s} = 3^(Bs) ∑_{|A|=s} ∏_{r∈A} I_r,       s≥⌈(b_i+1)/B⌉.
All sets A are subsets of that band. P_i equals the local product when n_i≤b_i, and is nonnegative always. In fact for n_i>b_i the absolute value of its first sum is at most 3^(b_i+1) times the binomial coefficient (n_i choose b_i+1), by |G_r|≤2 I_r and the binomial theorem. For n_i>b_i the choice s=⌈n_i/B⌉ makes H_{i,s} dominate the local product.

Use the sum of the products of these band polynomials over all choices satisfying
   ∑ α·2^(−i) degree_i ≤ 1/8,
with degrees b_i+1 or s. This sum dominates the required small-prime product pointwise: the choices just described cost at most α∑(i+2)2^(−i)+6/B+2α<1/8. Every product in the sum is nonnegative. In the independent CRT model, discard the degree constraint for the upper bound on the mean. Independence across bands gives the product of the individual sums of means. It is bounded because
   E P_i ≤ ∏_{r in band}(1+C₂/r²) + (4C₁)^(b_i+1)/(b_i+1)!,
   E H_{i,s} ≤ (3^B C₁)^s/s!,
and ∑_i ∑_{s≥⌈(i+2)/B⌉}(3^B C₁)^s/s! converges. These enormous constants are fixed.

To transfer this estimate to the actual rectangle keep the degree constraint. After expansion each term depends on a squarefree product d of primes with d≤L^(1/8). For fixed d the total of coefficient magnitudes times the suprema of the local products is ≤C₃^ω(d): the subset of primes in each band is already determined, at most two polynomial choices can contribute per nonempty selected subset, and an empty subset forces the constant term of P_i. Both side lengths are ≫L^(7/10), so the error in replacing the residue average modulo d by its uniform value is O(d/L^(7/10)) times the supremum of each term, by counting residue classes in intervals. Summing over d≤L^(1/8) gives O_ε(L^(1/4+ε−7/10))=o(1). This proves (A).

Thus all h≤√X in a retained box cost at most O(w_j ∑_D 3^ω(D)/D^(3/2))=O(w_j) relative to the base lower-bound scale, with a constant independent of Y. Restricting to admissible points within a rectangle is harmless because the weights are nonnegative. The convergent tail can be made arbitrarily small by the choice of Y.

## 3. Large markers: use the other variable

For √X<h≤8X one must not discard the logarithmic savings by counting integers in the marker progression. Here L≫X^(1/4), and for fixed f and D any actual prime is
   p=A h−f,    1≤A≪X/L².
The positive parameter range follows from p≤X and f≤4√D L=o(L²). Also p≥L²−4√D L is large. In u=Q−f the condition D²|fQ−1 specifies just one progression of step D² when gcd(f,D)=1, and no possibilities otherwise. The expression for p on that progression is integral affine, with coefficient A f D. The progression has parameter length of order W₀/D²≫L^(7/10). Apply the elementary sieve of section 2 of the threshold note to p and p+1 on this parameter interval, ignoring every prime dividing 2A f D. The count for fixed A,f,D is
   ≪ [W₀/(D²(log X)^(3/2))] J(2A f D),
where J(n)=n/Φ(n). Indeed outside the ignored primes the excluded residues are one for primality and an additional one for each prime 3 mod4; Mertens gives precisely this upper bound, with the costs of omitted primes. There is no issue with small primes p because p≫L². As J is submultiplicative and ∑_{n≤Z}J(n)≪Z by the Euler product expansion in section 5b of the threshold note, summing over A,f,D gives
   ≪ w_j X/(log X)^(3/2) · ∑_D J(D)/D^(3/2) ≪ w_j X/(log X)^(3/2).
Here we do not insist on the extra progression classes. The sum of w_j over boxes with L≫X^(1/4) tends to zero, which suffices after fixing Y. This proves the stated convergence obstruction with the indicated open band.

The constants in this supplement are ineffective for practical searches. In particular the large coefficients introduced for (A) are only for a qualitative boundedness argument, and no estimate for the first prime in the surviving set is asserted.
