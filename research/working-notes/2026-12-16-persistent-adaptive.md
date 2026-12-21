> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Positive-direction descent and an unbounded Pell transfer (candidate, Dec16 ~02:26 IST)
The earlier seven universal slopes concern negative letters −v/w. Here the target is the opposite, +v/w, from divisors of pw−v. These are genuinely different: for fixed positive v,w, the entire supply of matching indices in either normalized source chart is subpolynomial, yet an explicit adaptive family at +2 reaches primes beyond every prescribed least-nonresidue threshold. No novelty or global claim.

## The sparse-selector theorem
Let v,w,N be positive integers and D=vw. A matched index N has positive a,b,m,s,g,k with a+b=sg and aw+bv=kN and one of
     I: 4mab−1=N g,   or    II: 4mab−g=N.
No primality or coprimality assumed. At units this means the selector −a/b at N equals +v/w. In II necessarily N≤6D⁴. In I,
    m k s ≤ (2D)^18 exp(2 √[log(2D) log(DN)]).
For fixed v,w the number of matched indices N≤X, even counted with all these parameter tuples, is exp(O_{v,w}(√log(2X))). In particular the reciprocal sum over these indices converges. This is pointwise nonavailability of most indices, not a statement that an individual p has no eligible divisor.

II: swap the ordered (a,w),(b,v) if necessary so a≥b. Since N≥2mab, we have m k b≤(w+v)/2≤D. Then a(4mk b−w)=k g+v b>0. Put C=4mk b−w. We have a(sC−k)=b(k+sv). As sC−k≥1 and s/(sC−k)≤k+1, this gives a≤b(k+v(k+1))≤3D³ and N≤6D⁴. All parameters are bounded in terms of D.

I: now swap if needed so b≥a. Put L=ks, H=mL, C=4H−w−v. The exact quadratic is
     w a²−C a b+ v b²=−L.
Define X₀=b, X₁=w a, X_{j+1}=C X_j−D X_{j−1}. Writing B_j=w D^{j−1} for j≥1, we have by induction
     X_j²−C X_j X_{j−1}+D X_{j−1}²=−B_j L,
     X_{j+1} X_{j−1}=X_j²+B_j L.
Hence all X_j are positive integers. Assume H≥16D so C≥3H. Then X₁<X₀: otherwise C=X₁/X₀+D X₀/X₁+L/(ab)≤2D+H. Let j≥1 be first with X_{j+1}≥X_j; it exists. For i=1,...,j−1 we have X_i<D X_{i−1}/(C−1). Put x=X_j, y=X_{j−1}. Since y,X_{j+1}≥x and D y+X_{j+1}=C x, their product is ≥C x²/(D+1). Therefore m x²≤H B_j (D+1)/(C−D−1)≤D^{j+1}. Now
    Z L=(x+w y)(x+v y),   Z=4m x y−B_j>0.
Multiplying by (4m x)² shows Z divides (4m x²+w B_j)(4m x²+v B_j)≤25D^{2j+2}. Consequently m y≤7D^{2j+2}, and H=mL≤m(2D y)²≤196D^{4j+6}.

On the other hand (2H/D)^{j−1}≤X₀≤k N≤H N. Put u=log(2H/D), e=log(2D). Then (j−2)u≤log(DN), u≤(4j+9)e, hence (u/e−17)u≤4 log(DN), giving the claimed bound, immediate also for H<16D.

Counting: write M for that bound at X. There are at most 2M³ parameter and order choices m,k,s. For each choice C>2√D and
      (2X₁−C X₀)²−(C²−4D)X₀²=−4wL.
Both coordinates are bounded by fixed powers of 2DMX (X₀≤kX). For square discriminant factor the nonzero right side to obtain O(DM) possibilities. Otherwise group integer pairs by both residues modulo 4wL. For two elements x+y√Δ of that norm in the same class their ratio belongs to Z[√Δ] by multiplication by the conjugate, since both numerator coordinates vanish modulo 4wL. Thus consecutive distinct absolute real values in the class have ratio ≥2+√3 (the positive ratio and inverse sum to an even integer >2). All absolute values are bounded above and below by fixed powers of 2DMX, by the norm. At most two elements share an absolute value. This gives O((DM)² log(2DMX)) possibilities per choice. Each determines a,b,N,g. This proves the count without any nonuniform Pell estimates.

## Constructive exit: +2 from p−2 at arbitrarily high nonresidue depth
Start (a₀,b₀)=(1,2), and advance by
       (a',b')=(−7a+32b,−16a+73b).
Then a²−5ab+2b²=−1, 0<a<b, b grows by at least 57 each time (factor), and gcd(a,b)=1. Put q=a+2b, g=a+b. Then qg=8ab−1, gcd(q,g)=1. Thus q is a genuine I selector at +2 with m=2,k=s=1, with q=5,317,20917,1380205,... . The following choice is not a fixed finite congruence menu.

Fix any Y≥7. For each prime ℓ≤Y equal to 5 mod8, set dℓ=(ℓ−1)/4 if 17 is a square mod ℓ and dℓ=(ℓ+1)/2 otherwise. These are odd. Choose 2n+1 any positive common multiple of them that is odd. Then no such ℓ divides q_n. Indeed the advance matrix T is R², R=[−1,4;−2,9], eigenvalues 4±√17, distinct mod ℓ, product −1. In the split case T^{dℓ} has eigenvalues ±1 with product 1, hence is scalar. In the nonsplit case R^{ℓ+1}=−I by the norm, again T^{dℓ} is scalar. Consequently (a_n,b_n) is proportional to (a_{−n−1},b_{−n−1}) modulo ℓ. Reflection J(a,b)=(5b−a,b) takes the former to the latter: J T J=T^{-1} and J(a₀,b₀)=T^{-1}(a₀,b₀). If ℓ divided q_n it would also divide q_{−n−1}, whose sum with q_n is 9 b_n; impossible by coprimality.

All prime factors ℓ of q_n are 1 mod4: a≡−2b and 8ab≡1 give (4b)²≡−1. Thus those ≤Y are 1 mod8, at which 2 is a square; q_n as a whole is 5 mod8 by the recurrence (or q_{n+2}=66q_{n+1}−q_n). In particular an inert factor beyond Y is present.

Take any sufficiently large prime p with
       p≡2 mod q_n,    p≡1 mod g_n,
and additionally p≡1 at any requested prime powers up to Y whose primes do not divide q_n (include 8). These constraints are compatible and reduced, so give infinitely many p by Dirichlet. For every ℓ≤Y the resulting p is locally a unit square even modulo all powers (at odd ℓ use simple root lifting); in particular p≡1 mod840 and the least positive quadratic nonresidue exceeds Y by reciprocity. Explicitly put B=(p b+a)/(q_n g_n). Both factors divide the numerator and are coprime. Then b|a+B since q_n g_n≡−1 mod b, and 8aB=p+(a+B)/b. Therefore
             (2aB, 2pab, 2pbB)
is an integral positive solution. This works even with q_n composite and g_n composite. Any fixed finite list of positive polynomial congruence certificates is defeated by taking Y beyond all its prime divisors (the local square obstruction), but the construction still works. This does not solve every prime: p is constrained by the adaptively generated q_n,g_n rather than a proof that a given p admits such a pair.



## Opposite sign: a hierarchy of odd-degree exceptions, candidate (02:28 IST)
This strengthens the previous signed-direction note, 2026-12-16-persistent-rational.md. For fixed coprime v,w and Type I matched N via a w−b v=k N>0, gcd(a,b)=1 (swap the ordered (a,w),(b,v) to orient a nonliteral solution), after the explicit linear classes I-A and I-B in that note and their reverses there are O_{v,w}(X^(1/3)) possible indices N≤X, an improvement on the earlier O(X^(1/2+ε)). More generally, after a finite list of rational polynomial families of odd degrees 1,3,...,2J−1 there are O_{v,w,J}(X^(1/(2J+1))) tuples for each fixed J≥1. These are upper bounds: different families may have overlapping residue classes and are not claimed necessary individually.

Keep D=vw, L=ks,H=mL but now C=4H+v−w. The conic is w a²−C a b−v b²=−L. Put x₀=a, x₁=−v b, x_{j+1}=C x_j+D x_{j−1}; B_j=−v(−D)^{j−1}, U_j=x_j+w x_{j−1}, V_j=x_j−v x_{j−1}. Then
    x_{j+1} x_{j−1}=x_j²+B_j L,      (4m x_j x_{j−1}−B_j)L=U_j V_j,
    U_{j+1}=4H x_j+v U_j,           V_{j+1}=4H x_j−w V_j,
    U_j V_{j+1}=L(4m x_j²+w B_j),   V_j U_{j+1}=L(4m x_j²−v B_j).
Initially U₁=k N, V₁=−v s g; thus k|U_i and v s|V_i for every i≥1 (v|x_i).
For H≥16D, C≥3H and w a/b=C+v b/a−L/(ab)≥2H. Thus |x₁|<x₀≤2k N. Let j≥1 be first with x_j=0 or |x_{j+1}|≥|x_j|. Earlier each |x_i|<D|x_{i−1}|/(C−1). Consequently (2H/D)^{j−1}≤2H N.
If x_j≠0 then m x_j²≤D^{j+1} by the same product estimate as before, now taking absolute values. Neither U_j nor V_j vanishes since |x_j|<|x_{j−1}|. The integer Z=4m x_j x_{j−1}−B_j divides (4m x_j²+wB_j)(4m x_j²−vB_j), by multiplying ZL=U_j V_j by (4m x_j)² as before. If both factors are nonzero, the same bounds for H and thus the same exp(O_{v,w}(√log(2X))) count apply (replace (j−2)u≤log(DN) by (j−2)u≤log(2DN)). For fixed m,k,s, complete the square at i=1, discriminant C²+4D, nonzero right side. Also for small H all initial coordinates are polynomially bounded in X because N≥(3/2)ms min(a,b) and aw−bv=kN.

The exceptions are exactly the following possible terminal events:
1. x_j=0 requires even j, B_j L=D x_{j−1}². Since gcd(x_i,x_{i−1}) divides D times the previous gcd and gcd(x₁,x₀)≤v, we have |x_{j−1}|≤v D^{j−1}, L≤v D^j, hence finitely many choices x_{j−1},k,s for fixed j. Reverse recurrence x_{i−1}=(x_{i+1}−C x_i)/D recovers x₀,x₁ and N=U₁/k as a polynomial of degree j−1 in m.
2. V_{j+1}=0 requires odd j, 4m x_j²=D^j. Thus m,x_j are bounded for fixed j and k|(v+w)x_j. Reverse from x_{j+1}=v x_j: N has degree j in s.
3. U_{j+1}=0 requires even j, 4m x_j²=v² D^{j−1}, and v s|(v+w)x_j. Reverse from x_{j+1}=−w x_j: N has degree j−1 in k. There is no pole at k=0 since U_{j+1}=0 and U_{i+1}=4H x_i+v U_i show U₁ has zero constant coefficient.
In every case the leading coefficient is nonzero because at each reverse step the degree strictly increases and w>0. Retain only parameters giving a valid source, not every polynomial value. For j fixed degree d, each family contributes O(X^(1/d)). For j>J′, the earlier bound gives H≪_{v,w,J′} X^(1/(J′−2)), so all such tuples together are O(X^(5/(J′−2)) log(2X)) by the Pell count. Take J′>5(2J+1)+2. This proves the hierarchy. For the linear cases: in the earlier rational-direction notation, V₂=v s h, x₂=v L_old, U₃=v k J_old; hence the exceptions j=1 in (2), j=2 in (1),(3) give precisely h=0, L_old=0, J_old=0 already handled there. Literal matches aw=bv were excluded at the outset.

These bounds on source availability alone do not guarantee any required divisor at a given destination. The immediate research question remains what can force an adaptive rescue if fixed small slopes are exhausted.



## Relaxed Type II: the square determinant argument (candidate, Dec16 ~02:40 IST)
This is needed because the inverse transfer can use a letter at only a divisor R of the source index N, where N still divides R². It is not enough to count exact full-index matches. For orientation in the previous signed descent, at a nonzero minimum put x=|x_j|, y=|x_{j−1}|, z=|x_{j+1}|. Then y,z≥x and D y+z≥C x by triangle inequality, so yz≥C x²/(D+1) without requiring matching signs.

Let v,w be coprime positive integers, D=vw. A relaxed II index R has
  R=r t,  N=r t²,  4mab−g=N,  a+b=s g,  aw+bv=k R,
where a,b are coprime positive integers and m,g,s,r,t,k positive. One can restrict to indices with gcd(ab,R)=1, as is needed for a selector letter. If the source originally had a common factor h=gcd(a,b), gcd(h,R)=1 implies gcd(h,g)=1 by the displayed equation; thus h|s and h|k and one can divide a,b,s,k by h and multiply m by h². No extra cofactor requirement for the destination is imposed in this upper count.

**Claim.** Put H=m r k². Then
   H ≤ (2D)^99 exp(4 √(log(2D) log(D²R))).
Consequently the number of such R≤X is exp(O_{v,w}(√log(2X))) for a fixed direction, even counting normalized tuples. This applies also at t=R formally, regardless of the separate odd-square obstruction.

**Proof.** Swap (a,w),(b,v) to take a≥b. Squaring aw+bv=k r t gives
   w²a²−C a b+v² b²=−r k²g,    C=4H−2D.
In particular H>D. Reducing modulo g, since a≡−b and gcd(b,g)=1, gives
   g G=4H+(v−w)²
for some positive integer G. Put x₀=a,x₁=v² b,x_{j+1}=C x_j−D² x_{j−1}. Then for j≥1 and B₀(j)=v² D^{2j−2},
   x_{j+1} x_{j−1}=x_j²+B₀(j) r k² g.
Thus all x_j are positive integers. Moreover x_j+v² x_{j−1}≡0 mod g always: true initially, and C≡−(v²+w²) mod g propagates it.

Suppose H≥16D² so C≥3H. Then x₁<x₀, as otherwise C=x₁/x₀+D² x₀/x₁+r k²g/(ab)≤2D²+2H using g≤a+b. Stop at first j≥1 with x_{j+1}≥x_j. Earlier x_i<D² x_{i−1}/(C−1), so (2H/D²)^{j−1}≤x₀≤kR≤HR. Set x=x_j,y=x_{j−1},z=x_{j+1},B₀=B₀(j). From y,z≥x and D²y+z=Cx, we have yz≥C x²/(D²+1), so
   m x²≤ H B₀ (D²+1)g/(C−D²−1) ≤D² B₀ g.
The two integers A=(x+v² y)/g, B=(z+v² x)/g are positive and satisfy
   w² A+B=G x,
   g AB=G x²+(v²−w²)x A+v² B₀ r k².
The second follows by expanding and substituting yz and z=Cx−D²y. Since A≤Gx and gG≥4H, m A B≤3D⁴ B₀ G. Also max(A,B)≥Gx/(2D²), hence both m x and m min(A,B) are ≤T=6D⁶ B₀.

Here the factor g in the minimum estimate can be eliminated, not treated as a constant. Use the first row if A≤B, the second otherwise:
~~~
     V  W      T₀         U          Q             R₀
     v  w    4m x A      v² B₀       4m w² A²      4m x²
     w  v    4m x B      D² B₀       4m B²         4m v² x²
~~~
Write P=T₀−U and S=(V²−W²)T₀−(W−V)²U. Substitute B=Gx−w²A or w²A=Gx−B respectively into gAB above and use 4mr k²=gG−(v−w)². This gives
   (PG−Q)g=R₀G+S,
   (PG−Q)(Pg−R₀)=PS+QR₀=(V T₀+(W−V)U)².
If the square vanished we would have T₀=(1−W/V)U<U and P<0, so both factors on the left would be negative, impossible. The absolute values of P,Q,R₀,S and the expression being squared are bounded by 10D⁴ T². If P=0 the first equation bounds g,G since Q,R₀≥1; otherwise the second bounds each integer factor separately. In both cases g,G≤200D⁸T⁴. Hence H≤gG/4≤(2D)^{16j+64} using B₀≤D^{2j}.

Put u=log(2H/D²), e=log(2D). Then (j−2)u≤log(D²R), u≤(16j+65)e. Thus u≤97e+4√(e log(D²R)), proving the bound; small H is immediate.

**Uniform count.** Write M=(2D)^99 exp(4√(log(2D)log(D²X))). In either the full I chart above or relaxed II, the number of possible R≤X is at most
       O(D^10 M^8 log(2DMX))
with an absolute constant. For II take at most 2 M³ choices m,r,k and swap, and at most 4M+D² choices g. For each choice the conic with x₀,x₁ gives norm equation (2x₁−C x₀)²−(C²−4D²)x₀²=−4v² r k²g. The right side has size O(D⁴M²), and both coordinates are bounded by fixed powers of 2DMX from aw+bv=kR. The elementary residue-pair argument used in the I proof gives O(D⁸ M⁴ log(2DMX)) solutions even without optimizing the dependence. Remaining variables are determined. The I bound is smaller. As a cross-check, enumerated a≥b over odd N≤5000, all t²|N, gcd(a,b)=1, all coprime vw≤20 satisfying the positive letter test; 606 ordered relaxed verifier tuples (471 proper relaxations). Checked the two neighbor identities and both versions of the square determinant in exact integers at j=1,2,3 on all 606.



## An actual input obstruction at every bounded positive direction, including arbitrary divisors inside each direction (candidate)
Take δ=1/10000. For all sufficiently large fixed Y let L=8∏_{3≤ℓ≤Y prime}ℓ. Among primes p≡1 mod L the lower relative density of the following property is at least 1−O(Y^{−1/2}), with an absolute implied constant:

There is NO reduced positive direction v/w and odd R>1, gcd(R,vw)=1, with
     pw>v,    R | pw−v,    vw≤R^δ
such that the letter +v/w comes from either a normalized I source at R or a normalized II source at ANY N with R|N|R². This is uniform over R, not only R≤Y. In particular this excludes every fixed finite set of positive directions simultaneously once Y is large enough and p is not itself a direction value. Within one direction this excludes arbitrary pooling of divisors, including composite and powered moduli. It does **not** yet cover mixing factors from different slopes into one modulus with different local letters.

Additionally for any fixed finite list of reduced positive directions with vw nonsquare, and any prescribed number J, we can require each pw−v to have at least J distinct inert prime factors (>Y), still with the same lower relative density. Inert here means (ℓ/p)=−1. No particular such factor is preselected. Meanwhile almost every p in this progression has an unbounded positive-direction escape: take the least odd prime ℓ≡3 mod4 dividing p+1; it exceeds Y, and gives the letter +(ℓ−1)/1 at ℓ, via a=b=g=1, s=2, m=(ℓ+1)/4 in Type I. The actual triple is (mB,pm,pmB) with B=(p+1)/ℓ. This is the ordinary p+1 rescue expressed positively; it does not address the harder p where p+1 has no such divisor.

**Proof.** Sources have gcd(ab,R)=1. The odd character χ(n)=(−ab/n) (Jacobi) factors modulo 4ab. In I, Ng≡−1 mod4ab; in II, Ng≡−g² mod4ab, with N and g odd. In either gcd(g,ab)=1, and χ(g)=+1 because g|a+b; hence χ(N)=−1. Since the letter −a/b agrees with p at primes of R and N has the same prime support as R, any R all of whose primes are ≤Y is impossible. Thus R>Y. In the case v=w=1 a putative R|p−1 is impossible for the same reason, so v≠w.

For T≥Y, in a dyadic block T<R≤2T there are at most T^{δ+o(1)} ordered pairs with D=vw≤(2T)^δ by divisor summation. For each, the explicit bound above gives
    log M/log T ≤99δ+4√(δ(1+2δ))+o(1).
Thus the number of possible triples (R,v,w) is ≤T^0.42 for all sufficiently large T, since 11δ+8(99δ+4√(δ(1+2δ)))<0.401. For p≤X, R≤pw≤X R^δ implies R≤X^{1/(1−δ)}. If R≤√X, combine p≡v/w mod R with p≡1 mod L: their gcd d=gcd(R,L) divides w−v, so d≤(2T)^δ. Brun–Titchmarsh at modulus lcm(R,L) (L fixed before X→∞) bounds the count per triple by
    ≪ X φ(d)/(φ(L) φ(R) log X).
Use φ(R)≥R^{1−o(1)} (or the standard divisor bound for R/φ(R)). Summing the blocks gives ≪Y^{−1/2} X/(φ(L) log X). For √X<R≤X^{1/(1−δ)} the elementary bound X/R+1 per triple totals O(X^0.72), negligible. Compare with the prime number theorem in this fixed progression. Inputs: e.g. https://arxiv.org/pdf/1107.1010 App. A, (A.10), (A.13)–(A.14); the latter include the fixed-modulus prime number theorem.

For any fixed nonsquare D=vw, primes ℓ>Y not dividing vw with (D/ℓ)=−1 have divergent reciprocal sum by the prime number theorem in the corresponding fixed classes modulo 4D (a nonprincipal quadratic character). Each event p≡v/w mod ℓ then supplies an inert factor, by reciprocity since p≡1 mod4. For every finite set of these ℓ the events are independent in the limiting prime distribution on p≡1 mod L by CRT and the same prime number theorem; each has probability 1/(ℓ−1). Let the set grow after taking the prime limit: the mean diverges and variance is ≤mean, so the probability of fewer than J tends to zero. The same proof for p≡−1 mod ℓ at primes ℓ>Y equal to 3 mod4 supplies the unbounded escape. Take a finite union of these null exceptions. For fixed directions in the statement, to exclude every R including those with R^δ<vw, take Y≥max(vw)^{1/δ}.

This forbids forcing even a single matched divisor from bounded positive offsets by merely knowing they have many compatible prime factors. It is **not** a counterexample to ES, nor a prohibition on CRT mixing across directions, large adaptive directions, or a different method.
