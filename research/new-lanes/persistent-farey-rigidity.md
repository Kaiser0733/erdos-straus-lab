# A sharp modular-inverse gap and a sparse-search barrier for mixed Farey certificates
2026-12-16, first checked at 09:12 IST. Candidate mathematical results, not a proof of Erdős–Straus or a priority claim. The derivation below is self-contained apart from standard number theory. No heuristic independence, GRH or prime-tuples conjecture is used.

## 1. Mixed parametrization

For a prime p ≡ 1 mod 4, call the following data a mixed certificate: positive integers m, D, f, Q with
  k = 4mD,     fQ = 4mD² + 1 = kD + 1,     p ≡ −f mod k.
Thus f,Q ≡ 3 mod 4 and p is a unit modulo k. Put a = (p+f)/k and b = (pQ+1)/k = Qa−D. Both are positive integers and p(b+D) = a(4mbD−1). Direct multiplication gives
  4/p = 1/(mab) + 1/(mDa) + 1/(pmDb).
These are the mixed/Type I data of the Farey note; no gcd restrictions are needed for this sufficient test. For completeness, every split at a prime p ≡ 1 mod 4 with exactly one denominator divisible by p gives such data. Write the two unmarked denominators as zD,zb where gcd(D,b)=1 and the marked one as pc. Clearing gives c[4zDb−p(D+b)] = zDb. The positive bracket L is coprime to Db (p ∤ Db), so L divides z. Writing m=z/L gives c=mDb and L(4mDb−1) = p(D+b). Since p ∤ L, put a=L=(D+b)/Q, Q=(4mDb−1)/p. The choice f=4mDa−p yields fQ=4mD²+1, as required. Both orders of b,D are permitted.

A useful sign, by quadratic reciprocity, is (m/p)=−1. Indeed (−m/f)=+1 because (2mD)² ≡ −m mod f, and gcd(m,f)=1. Since f ≡ 3 mod 4, (m/f)=−1. For each odd prime r dividing m, reciprocity and f ≡ −p mod 4r give (r/f)=(p/r)=(r/p). If 2 divides m then f ≡ −p mod 8 gives the same equality for 2. Multiplying gives the sign. In particular m≥2.

Write ||u||_k for the least absolute residue modulo k, and p⁻¹ for the modular inverse. The identity
   Q−f ≡ p−p⁻¹ mod k
will be central. It uses the actual reduced modulus k, not p or the denominator of the fraction.

## 2. Sharp gap, exact descent, and inverse lift

For any positive m,D,f,Q with f,Q ≡ 3 mod 4 and fQ = 4mD²+1, and ANY integer t ≠ 0,
   3 · |Q−f−4mDt| ≥ 12m|t|−4m+8.                                  (G)
This is sharp for every nonzero t and every m ≡ 2 mod 3, at arbitrarily large D. It needs no prime hypothesis. In particular f ≡ Q mod 4mD forces f=Q, and if a residue c ≡ p−p⁻¹ mod k has |c| < 8(m+1)/3 then the only possible difference is Q−f=c exactly. Hence in that range test whether c²+4+16mD² is a square, reconstruct f,Q, and check all original conditions. The square alone is not sufficient.

Proof. Swap f,Q and negate t if needed to assume t>0. Put c=Q−f−4mDt and R=D−tf. Then
   f(f+c) − 1 = 4mDR.
R=0 is impossible because f≥3. For R>0 let u=f+c−4mRt=(4mR²+1)/f. This is positive and u ≡ 3 mod 4. The new triple (u,f,R) has the same m,t and residual −c. This decreases D. At the terminal triple R<0, put J=−R. Now D+J=tf, D,J≥1, so DJ≥tf−1, and
   |c|=f+(4mDJ−1)/f ≥ 4mt+f−(4m+1)/f ≥ 4mt+(8−4m)/3.
The last function is increasing for f>0. Equality requires terminal f=3 and min(D,J)=1. Such a seed exists precisely for m ≡ 2 mod 3: take D=1, Q=(4m+1)/3. Conversely the inverse operation
   (u,v,R) ↦ (v, u+8mRt+4mvt², R+tv)
preserves the hypotheses and reverses the sign of c. Iterating gives arbitrarily large D, equality throughout. This also describes all solutions for fixed t by disjoint chains starting at the terminal seeds. For a sharper bound depending on m one can replace 3 in f−(4m+1)/f by the smallest prime r ≡ 3 mod 4 with (−m/r)=1, when the data exist: at least one such prime divides the terminal f.

Exact example attaining the least-residue threshold with a hard input: p=126001 is prime by trial division up to 354, p ≡ 1 mod 840. Take m=11, D=16, f=15, Q=751, k=704. Then a=179, b=134413 are integral, Q−f=736=704+32, and 32=8(m+1)/3. In particular gcd(D,b)=1. The denominators are 264659197, 31504, 2980766344688; the exact cross-product identity holds. In a finite check, m,D=1,…,200, every divisor f of 4mD²+1 with f≡3 mod 4 and f≤Q, t=1,…,4, gave 210972 tests and 655 equalities; the analytic proof does not rely on that enumeration.

## 3. Sparse congruence count

Let K≥2 and 0≤C≤K. Count all ordered data m,D,f,Q as in section 2, with K≤k<2K, ||Q−f||_k≤C. For every ε>0 their number is
   O_ε((C+1) K^(1/2+ε)).                                           (S)
Those for which the closest multiple in Q−f=kt+c, |c|≤C, is nonzero contribute only O_ε((C+1)^(1+ε) log(2K)). Multiplicities are allowed. Each datum prescribes only one reduced residue p≡−f mod k.

Wrapped part t≠0: swap if needed. At the terminal seed of the descent take E=min(D,J), so |c|=f−1/f+4mDJ/f ≥2mEt, since max(D,J)≥tf/2. Thus mEt≤C/2, and f is a divisor of 4mE²+1 because D≡−J mod f. Once m,E,t,f are given there are at most two choices D=E or tf−E and then Q is determined. Summing the elementary divisor bound τ(n)≪_ε n^ε over products mEt≤C/2 gives O_ε((C+1)^(1+ε)) seeds (absorb the logarithms by reducing ε). Every inverse lift multiplies the second component by at least 4. At k<2K, Q≤kD+1=O(K²), so each chain gives O(log(2K)) hits.

Unwrapped part t=0: swap to f≤Q and fix 0≤c=Q−f≤C. Then f(f+c)=4mD²+1 and f≪√(KD).
* For D≤√K, f(f+c)≡1 mod D² has at most O_ε(D^ε gcd(c²+4,D²)^(1/2)) roots modulo D². Complete the square (2f+c)²≡c²+4 mod 4D²: on each odd prime power the number of roots is at most twice the square root of the gcd, and on 2-powers at most four times, by removing the common even valuation or treating the zero right-hand side. Distinct f mod D² give distinct 2f+c mod 2D². Sum this bound times 1+√K/D^(3/2). Indeed, if N=c²+4 and d(g) is the smallest positive integer with g dividing d(g)², then d(g)≥√g and g|D² iff d(g)|D. Majorize the gcd factor by ∑_{g|N, g|D²}√g. For each g the unweighted count times √g is ≤√K; the weighted sum times √g is ≪√K√g/d(g)^(3/2)≪√K. As τ(N)≪_ε K^ε this part is O_ε(K^(1/2+ε)).
* For D>√K, m<√K. The equation (2f+c)²−m(4D)²=N has O_ε(K^ε) pairs per m, uniformly. If m is square use factorization. Otherwise write m=r²s with s>1 squarefree. In the maximal order of the real quadratic field of √s, the algebraic integer α=(2f+c)+4Dr√s has norm N. Its ideal divides (N), with at most τ(N)² possibilities by unique factorization of ideals and at most two prime ideals over each prime (in the ramified case 2e+1≤(e+1)²). For a fixed ideal any two such positive generators differ by a norm-one unit. Distinct values of α are separated multiplicatively by at least (3+√5)/2 because the larger ratio and its inverse sum to an integer >2. Since 1≤α≪K, this gives O(log(2K)) choices per ideal, uniformly in the field. Each determines f,D. This proves the bound.
Summing over c proves (S). In the unwrapped part its order of magnitude up to K^ε is best possible for C≤√K: take D=1, f,Q≡3 mod 4 near √K with K<fQ−1<2K and 0≤Q−f≤C; each gives m=(fQ−1)/4. For example choose 1.1√K≤f≤1.2√K and Q−f≤min(C,0.2√K), giving ≫(C+1)√K tuples for large K.

## 4. Prime consequence, including the analytic tail

Fix 0<δ<1/2 and A>0. There is a positive LOWER relative density among primes p≡1 mod 840 for which every mixed certificate, in either order, satisfies
   ||p−p⁻¹||_k > A k^(1/2−δ).                                      (B)
More precisely, the liminf of the count of such primes p≤X divided by π(X;840,1) is positive. This does not say that (B) holds for a density-one set, that every p has a certificate, or that the offset from √k is optimal. The argument proves the full analytic tail for (B). Later extensions to additional channels are separate.

First handle k>2p. Since a≥1, f=ka−p>k/2 and hence Q=(kD+1)/f≤2D≤k/4 by integrality and m≥2. Thus p+Q≤3k/4, and p+Q≥2√(k−1) from pQ+1=kb≥k. Since p−p⁻¹≡p+Q mod k, its distance is ≥min(2√(k−1),k/4), larger than A k^(1/2−δ) for all sufficiently large k. No large-k orientation is discarded.

For K≤k<2K with K large, (S) bounds bad data by O_{A,δ}(K^(1−δ/2)), using ε=δ/2. Use a large fixed cutoff Y. Put M=840 times the product of all primes 11≤r≤Y. Let S be the reduced classes modulo M equal to 1 mod 840 and square units mod each other prime factor. By the fixed-modulus prime number theorem in arithmetic progressions the number of such primes up to X is asymptotic to ρ X/log X, ρ=|S|/φ(M)>0. Every such prime larger than Y kills all m≤Y, by (m/p)=−1 and quadratic reciprocity (including the factors 2,3,5,7); hence in particular all k≤Y. Take Y large enough to cover the finite large-k threshold too.

For a bad class p≡−f mod k with Y<k≤√X, write g=gcd(M,k). Among classes in S the proportion compatible at g is ≤φ(840) · 2^ω(k)/φ(g). This follows directly by CRT: each prime r≥11 in g costs 2/(r−1), and the part on 840 costs at most one. Each compatible class prescribes a single reduced residue modulo lcm(M,k). Brun–Titchmarsh, for X sufficiently large in terms of fixed M so log(X/lcm(M,k))≥(log X)/3, bounds their total by
   O(ρ X/log X · 2^ω(k)/φ(k)),
with absolute constant independent of Y. Here φ(lcm(M,k))=φ(M)φ(k)/φ(g). Sum dyadically by (S), using 2^ω(k)/φ(k)≪_δ k^(−1+δ/4). The relative cost is O_{A,δ}(Y^(−δ/4)). Choose Y so that this is <1/3. For √X<k≤2X, count integers in each prescribed class by X/k+1≤3X/k and sum (S) dyadically. The result is O_{A,δ}(X^(1−δ/4)), negligible compared with ρ X/log X because Y is now fixed. This proves the assertion. The classical uniform Brun–Titchmarsh bound used here is stated, for example, at https://www.math.columbia.edu/~goldfeld/Brun-Titchmarsh.pdf, page 1.

Nonvacuity: for a relative-density-one set of primes p≡1 mod 840 there are at least T actual mixed certificates at D=1, for any fixed T. Each prime ℓ≥11, ℓ≡2 mod 3 dividing p+3 gives m=ℓ, k=4ℓ, f=3, Q=(4ℓ+1)/3. Indeed Q≡3 mod 4, and the congruence on p follows since p≡1 mod 4. For any fixed finite pool of such ℓ the divisibility events among the progression primes have limiting independent probabilities 1/(ℓ−1) by CRT and the fixed-modulus prime number theorem. Their mean tends to infinity by divergence of the reciprocal sum of the primes 2 mod 3. Their variance is at most the mean, so the limiting probability of fewer than T tends to zero as the pool grows. Thus (B) can hold simultaneously with any fixed number of actual mixed certificates. This concerns one search restriction, not a counterexample to the conjecture.
