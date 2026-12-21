# Many prescribed nonresidues: a mixed polynomial-menu obstruction
16 December 2026. Candidate method-limit theorem, not a solution or counterexample to Erdős–Straus. No priority claim. Independent review requested, especially of the two matrix counts in §§3–4.

The single-prime dictionary is in `2026-12-16-persistent-farey-nonsquare-obstruction.md`. A separate research lane has a related mixed-support count from denominator valuations. The proof here is an alternative, via the seven congruence families in [Elsholtz–Tao, Proposition 1.9 and §10](https://arxiv.org/pdf/1107.1010). It uses **no** cubic/quintic equidistribution estimate, no high-level classification for a single prime, and no unproved cancellation assumption. The rounded precision at every prime matters to the exponent below.

## 1. Statement

A menu is any fixed finite list of triples of rational functions of p over Q. A valid entry at p has no poles there, takes positive integer values x,y,z, and satisfies 4/p=1/x+1/y+1/z. Which entry to use can be chosen arbitrarily.

Take a nonempty finite set S of odd primes. At each ℓ∈S choose a nonzero quadratic nonresidue v_ℓ mod ℓ. Call the vector **eligible** if for some fixed positive integer M coprime to all of S, and some fixed menu, every sufficiently large prime satisfying
  p≡v_ℓ mod ℓ for every ℓ∈S,     p≡1 mod M
admits a valid entry. M and the menu can depend on S and the vector. Both are fixed before p is chosen. Then for 0<δ<1/5 the eligible fraction among the ∏_{ℓ∈S} ((ℓ−1)/2) vectors satisfies
  eligible fraction ≪_δ min(1, ∑_{ℓ∈S} ℓ^(−1/5+δ)).                (1)
The implicit constant is independent of the primes and the size of S. For every vector excluded by the proof, each proposed M and menu misses **an entire further reduced progression of primes**, except at most finitely many primes.

More strongly, choose integers 1≤h_ℓ≤(ℓ−1)/2. Independently at each ℓ pick a uniformly random h_ℓ-element subset V_ℓ of the nonsquare residues. The probability that **some** nonempty subset S'⊆S and some vector in ∏_{ℓ∈S'} V_ℓ is eligible for S' is
  ≪_δ min(1, ∑_{ℓ∈S} h_ℓ ℓ^(−1/5+δ)).                            (2)
Here the extra modulus for S' may include primes in S outside S'. No union factor 2^|S| is needed.

For example let S be any k primes in [R,2R], k≤R^(1/5−η), 0<η<1/5. With h_ℓ=1, δ=η/2, the exceptional fraction is O_η(R^(−η/2)). More generally if k≤R^β, h_ℓ=⌊R^α⌋ with α,β≥0 and α+β<1/5, (2) gives a simultaneous Cartesian box of excluded choices for large R. These are asymptotic statements; they assert no small numerical threshold.

For such S, force p≡1 mod 840 and mod every prime outside S up to 2R, by enlarging M. For p>2R this makes the **first k positive quadratic nonresidues modulo p exactly the primes in S**, in increasing order. Indeed by reciprocity every other prime up to 2R is a residue, while each member of S is a nonresidue. A composite positive integer divisible by any member of S is at least 2 min S, strictly greater than max S for odd primes in this interval. Thus even fixing those k first nonresidues and all the chosen values p mod ℓ need not give a finite menu. This does not address arbitrary algorithms choosing parameters from unbounded sets.

## 2. Profiles and the seven input families

A profile P assigns compatible unit residues at each prime power, specifying P modulo any integer by CRT. We take P=1 at every prime off an active subset S'⊆S; at each prime of S' take one compatible lift of a chosen nonsquare. This need not be a natural number.

If the vector on S' is eligible, **every** such lift must lie in one of the classes below. To see this, discard menu entries valid on only finitely many primes. Each other entry consists of polynomials, by polynomial division: after a common denominator is cleared the proper part is an integer infinitely often and tends to zero. The identity holds identically by clearing denominators, and positivity is eventual. Refine the input class to agree with P on a common modulus including the coefficient denominators. This is a reduced progression, so Dirichlet gives infinitely many primes. If a remaining entry is valid there for an arbitrarily large prime, integrality holds throughout and it gives a polynomial solution on all sufficiently large integers in that class. Prop. 1.9 of Elsholtz–Tao then places all sufficiently large primes there in a finite union of classes of the seven listed types. Refining the progression again to agree with P on all their moduli and invoking Dirichlet shows P itself must lie in one. In particular a profile missing all seven types supplies the asserted further progression missed by any given menu.

Here are the seven conditions, grouped by the count they require. All parameters are positive integers; (x,y) in a coprimality condition denotes gcd.

**Group L**
* I2: P≡−f mod 4ab and aP+b≡0 mod f, (4ab,f)=1.
* II1: P≡−g mod 4ab, g | a+b, (4ab,g)=1. I4 is this condition for the inverse profile.
* II2: P≡−4a²d mod f with 4ad | f+1.

**Group Z**
* I3 and II3: P≡−f mod 4ad, P^j≡−4a²d mod f, (4ad,f)=1, where j=2 and j=1 respectively. In II3 the two congruences together are equivalent to P≡−4a²d−f mod 4adf.
* I1: P≡−f mod 4ad, f | 4a²d+1.

A positive integer is S-smooth here if all its prime divisors belong to S; 1 is allowed. All counts below allow extra tuples, deliberately dropping constraints such as certain coprimalities or membership of remaining factors in the complement of S'. This makes the same upper bounds work simultaneously for every S'⊆S.

## 3. Group L: full precision on both parts

In I2 write
  f=A g,     a=B₁ u,     b=B₂ w,     B=B₁ B₂,
where A,B₁,B₂ are the full S'-parts of f,a,b respectively. Then (A,B)=1. Since P=1 elsewhere,
  A g=4u w t−1,     g c=B₁ u+B₂ w                                  (3)
for positive integers t,c. Indeed 4uw | f+1 and g | a+b. The parameters determine one residue of P mod A from aP+b≡0, and one mod B from P≡−f. We use only records where a is invertible mod A for that assertion. In II1 and I4 take A=1, f=g and the same B₁,B₂; (3) still holds even if g contains primes from S' not dividing B. Inversion does not change the number of possibilities.

For II2 put D=(f+1)/(4ad). Then DP+a≡0 mod f. Taking A the S'-part of f gives (3) with B₁=B₂=1, u=D, w=a, t=d because g | D+a. Again one residue mod A is specified. In all cases AB>1, since A=B=1 would imply 4uwt−1=g≤u+w, impossible.

We count (3) for fixed A,B and B₁B₂=B. Interchange u,w and B₁,B₂ if needed to have B₁u≤B₂w, remembering the orientation. Then
  3u w t c ≤ (4u w t−1)c = A(B₁u+B₂w) ≤ 2A B₂ w,
so u t c≤A B₂. Put X=4t c u−A B₂ and Y=4t c w−A B₁. Then
  X w=A B₁u+c,     X g=4t B₁u²+B₂,     X Y=A²B+4t c².               (4)
In particular X>0 and all variables are polynomially bounded in AB, since w≤A B₁u+c. Any one of the pairs (u,c), (u,t), (t,c) determines the remaining data in O_ε((AB)^ε) ways by divisors in the three identities respectively. For example, when (u,t) is fixed choose X by the second identity, recover c from X, and recover w from the first identity. At least one of those pair products is ≤(A B₂)^(2/3). Since there are O(Y log(2Y)) positive pairs of product ≤Y, and B₁,B₂ allow only a divisor factor, we have
  number of L records for A,B ≪_ε (AB)^(2/3+ε).                     (5)
This counts data, including the constant number of orientations, up to the harmless divisor factors. No coprimality of B₁ and B₂ is required.

## 4. Group Z: the mixed estimate

In I3 or II3 write
  f=A g,     a=U u,     d=V m,     B=U V,     C=U²V,
where A,U,V are the corresponding S'-parts. Thus (A,C)=1. From the congruences off S',
  4u m | f+1,     g | 4m C u²+1.
The same assertions hold for I1 on taking A=1 and g=f, whether or not f is supported off S'. Set Q=(4m C u²+1)/g. Since A g≡−1 mod 4um, Q≡−A mod 4um. Define t,w by
  A g=4m u t−1,     Q=4m u w−A.
All these integers are positive. Substitution into gQ=4m C u²+1 gives
  T=4m t w−A C,       u T=A t+w,       T>0.                          (6)
In particular AC>1: for A=C=1 one would get 4m t w−1≤t+w. The other useful identities are
  g w=C u+t,          Q t=A C u+w,
  g T=C+4m t²,        Q T=A²C+4m w²,      g Q=4m C u²+1.             (7)

For each fixed A,C we claim
  number of tuples (m,t,w,u,T) ≪_ε (A²C)^(2/5+ε).                   (8)
First all sizes are polynomially bounded in A²C:
* If w≥A t, then T≤2w/u≤2m t w, so 2m t w≤A C. Also m t u T≤2m t w≤A C.
* If w<A t and m u w≥A, then T≤2A t/u≤2m t w. Again 2m t w≤A C, and m w u T≤2A m t w≤A²C.
* If w<A t and m u w<A then m,u,w<A and t=(A C u+w)/Q≤A²C+A. This is the small-product case.
The remaining variables in the first two cases are bounded by (6)–(7).

For a fixed T there are only divisor-many choices, since 4m t w=A C+T, and then (6) determines u. For each pair in (m,t,u) there are only divisor-many choices by (7): (m,t) fixes gT, (m,u) fixes gQ, and (t,u) fixes gw. In each case a choice of g recovers the rest, using Ag=4mut−1 if m is missing. Likewise each pair in (m,w,u) suffices using QT, gQ or Qt and Q=4muw−A. All divisor losses are O_ε((A² C)^ε).

Put Z=A²C. In the first two cases, either T≤Z^(2/5), or the indicated triple has product ≤Z/T<Z^(3/5), hence a pair has product ≤Z^(2/5). In the small-product case a pair has product <A^(2/3)≤Z^(2/5). Counting possible T or pairs proves (8).

For each tuple the decomposition C=U²V has divisor-many possibilities. The value −f specifies P mod B=UV, so in particular fixes it modulo
  H(C)=∏_{ℓ^b ∥ C} ℓ^ceil(b/2),     H(C) | B.
At A the congruence P^j≡−4m C u² allows at most 2^ω(A) residues, where ω(A) counts distinct prime factors. Indeed the required value must be a unit, and all primes here are odd, so each square root modulo a prime lifts uniquely at each next digit. We discard records giving nonunits. The projection to H(C) is important: one cannot simply charge each record the full precision C.

## 5. Uniform probability and simultaneous boxes

Independently at each ℓ generate h_ℓ distinct nonsquare first digits without replacement, then assign independent uniform higher digits to each. One can use ordinary random compatible digits, or just finite projections and a limiting union bound. For any fixed unit residue at ℓ^b the probability some chosen lift hits it is at most
  2h_ℓ / ((ℓ−1)ℓ^(b−1)) ≤ 3h_ℓ ℓ^(−b).
At different primes these events are independent. A record specifying only the active coordinates in A,B or A,C is therefore charged once, regardless of the other members of S' or their possible choices. The parameters not supported on A,B,C in our counts were unrestricted positive integers. Thus if any subset and selection is eligible, applying §2 to the profile of those selected lifts forces one of these same records. This is why (2) does not pay for an enumeration of all subsets.

Write h(N)=∏_{ℓ|N}h_ℓ. Factors such as 3^ω(N), 2^ω(N), divisor functions and logarithms can all be absorbed in an arbitrarily small fixed power of N. For any fixed 0<ε<1/10, by taking smaller divisor exponents above, the probability of any record is at most a constant depending on ε times the sum of
  ∑ (AB)^(−1/3+ε) h(AB),                                            (9)
  ∑ (A² C)^(2/5+ε) h(A C) / (A H(C)).                               (10)
Here the indices run over coprime S-smooth A,B or A,C respectively, excluding product 1. For (9) the local nonconstant terms are O_ε(h_ℓ ℓ^(−1/3+ε)). For (10) a positive exponent i in A contributes h_ℓ ℓ^(−(1/5−2ε)i). A positive even exponent 2j in C contributes h_ℓ ℓ^(−(1/5−2ε)j), and an odd exponent 2j+1 contributes h_ℓ ℓ^(−3/5+ε−(1/5−2ε)j). Thus the total nonconstant part at ℓ in either product is
  ≪_ε h_ℓ ℓ^(−1/5+2ε).
Using ∏(1+x_ℓ)−1≤exp(∑x_ℓ)−1 for nonnegative x_ℓ gives (2) with ε=δ/2 when the sum is at most 1; otherwise use probability ≤1. This proves (1) as well.

## 6. Checks and limits

The accompanying script checks the transformations in (3)–(7) against mixed profiles in all three genuinely mixed families I2, I3, II3, including cases where both supported parts are nontrivial and all three branches of (8) occur. It does not prove the asymptotic statement. A separate single-prime script checks the orientation and reductions of all seven ET families.

There is no assertion that an infinite support prescription defines even one ordinary prime p. The conclusions about actual primes apply to finite S and use Dirichlet after fixing the proposed menu. Different menus may have different missing progressions. In particular this result neither finds a prime without an Erdős–Straus split nor prevents a single algorithm that generates new parameters as p varies.