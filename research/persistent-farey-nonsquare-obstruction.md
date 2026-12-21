# Exact local dictionary for rational menus and two prescribed first markers
16 December 2026. Proof draft for review; this is a method limit, not a resolution of Erdős–Straus. No originality claim. The word "letter" is defined below, not standard terminology.

## Relation to the other route

The notes `2026-12-16-local-menu-barrier.md`, `2026-12-16-local-duality.md` and `2026-12-16-local-high-level.md` analyze the polynomial shapes directly by evaluating near 1 and then use a reciprocal estimate and a finite-field sixth moment. **The menu count, exact local support, and eventual H*(r) characterization in §§1–4 are the same conclusions by two routes, not separate discoveries.** The letter definitions here allow nonprimitive pairs; this does not enlarge the sets. For h the gcd of the two variables in a pair, gcd(g,h)=1 by the defining identity and coprimality with n. Replace the two variables by their quotients by h, m by m h², and c by c/h. The letter and g are unchanged. The other note's Type II definition does not explicitly require gcd(n,c)=1; its sign calculation forces r∤c (its variable s). Thus the normalization agrees.

The proof here instead starts from the seven families in [Elsholtz–Tao, Prop. 1.9 and §10](https://arxiv.org/pdf/1107.1010), and uses a joint real reciprocal / modular inverse estimate at r³ and r⁵. Its additional corollary (§5) prescribes both marker minima beyond any chosen finite menu. In detail:

* For every odd prime r and v not 0 or 1 mod r, existence of a finite menu **after allowing some auxiliary condition p≡1 mod M, gcd(M,r)=1** is exactly a covering question by two explicit lists of letters at odd powers of r. Higher-power Type II letters carry only half (rounded up) of the digits. This characterization, in both directions, does not require any new exponential-sum estimate.
* The stronger candidate conclusion, using the uniform estimate (3) in `2026-12-16-persistent-farey-fixed-ordinary.md`, is that for every sufficiently large r, this covering occurs **if and only if v is already a letter at r itself**. A single ordinary or mixed formula, with a suitable M, then suffices. The full-lift upper bound is in §4. The uniform estimate remains a separate proof dependency for review; the result for a density-one set of residues does not rely on it.
* On the opposite side, any specific finite menu misses an **entire reduced progression** inside an obstructed class, apart from at most finitely many primes. In §5 the least nonresidue is fixed at r and the two marker minima can also be prescribed simultaneously, both arbitrarily large.

The auxiliary M is important. A positive construction for some M need not cover the entire class p≡v mod r with M=1. A negative result for every M is stronger than the one for M=1. All claims concern fixed finite lists of rational functions in p over Q, chosen with arbitrary branching. They do not cover an adaptive unbounded divisor search or all possible algorithms, and do not exhibit a prime without a split.

## 1. Markers, letters, and the local property

An ordinary marker O has positive integer data m,a,D and
  q=4maD−1,     pD+a≡0 mod q.
It gives b=(pD+a)/q and denominators (mab,pmDa,pmDb). A mixed marker Mx has positive integer data m,D,f,Q and
  k=4mD,     fQ=kD+1,     p≡−f mod k.
It gives A=(p+f)/k, B=(pQ+1)/k=QA−D and denominators (mAB,mDA,pmDB). These identities follow by multiplying out and use no primality. We call the markers primitive when gcd(a,b)=1 and gcd(D,B)=1 respectively. Marker minima refer to q and k, not to a minimum denominator of an arbitrary split.

For n=r^e with e≥1 define a letter to be a unit residue arising from positive integer data as follows:
  I:   −a/b mod n,     4mab−1=ng,       a+b=gc,   gcd(n,mabc)=1;
  II:  −u/w mod n,     4muw−g=n,       u+w=gc,   gcd(n,muwc)=1.
Each set is closed under inversion by interchanging the two variables. The triples (n m a b,m c a,m c b) and (m u w,n m c u,n m c w) are genuine Type I and Type II solutions respectively in the sense of Elsholtz–Tao. Their ordered final two denominators determine the letter. Thus at most O(f_I(n)) and O(f_II(n)) distinct letters occur. [Elsholtz–Tao, Props. 1.6 and 1.7](https://arxiv.org/pdf/1107.1010) show that no such letters exist for even e, and for every fixed ε>0 their counts for arbitrary e are
  ≪_ε n^(3/5+ε),   ≪_ε n^(2/5+ε)                                    (1)
respectively. Those results are for the two specified coprimality types, not all decompositions of composite n.

Define H*(r) as the set of residues v mod r with v≠0,1 for which there exist a positive integer M coprime to r and a finite list of triples of rational functions in p over Q such that every sufficiently large prime p with
  p≡v mod r,     p≡1 mod M
admits an entry giving three positive integers with reciprocal sum 4/p. Poles are disallowed at use. No distinctness restriction is imposed for obstruction. We can require M divisible by 840 when r>7, or by any fixed additional integer coprime to r, since this only narrows the progression. On primes p≡1 mod 4 the three denominators of a split are automatically distinct. For two equal X and the third Y one has (4X−2p)(4Y−p)=2p², or equivalently (2X−p)(4Y−p)=p². Both factors in the latter equation are positive. The second factor is 3 mod 4 for p≡1 mod 4, whereas every divisor of p² is 1 mod 4. This proves the stated distinctness.

The omitted unit v=1 never admits such a menu: in §2 the all-ones profile gives only the impossible cases q | a+D, (k−1)²≤kD+1 or 4ab | a+b+1. Nor can a base letter be 1. In Type I this would make the unit −a/b equal to 1 at every prime dividing q=r g because g | a+b, in conflict with the ordinary Jacobi sign proved in §2. In Type II it would force r | u+w=g c, contrary to r∤gc. Nontrivial base letters are nonsquares: in Type I use the same sign with −a/b≡1 mod g, r∤g; in Type II the integer f=4mcu−1 satisfies f w=u+r c and f(4mcw−1)=4m c²r+1. Thus (−m r/f)=1 as a Jacobi symbol, while (m/f)=1 by reciprocity and f≡3 mod 4, giving (r/f)=−1. Reciprocity again gives (−f/r)=(r/f), and −f≡−u/w mod r.

Fix v≠0,1. A compatible lift z of v specifies residues z mod r^i, i≥1, each reducing to the previous one. Let P be the system of units given by z at r and 1 at every prime power away from r. Thus P mod any integer is specified by CRT. It need not be a natural number. We claim:
  
  v∈H*(r) iff every lift z is in the union of the following cylinders:
    I at r^e:             z≡letter mod r^e,               e odd;
    II at r^(2j+1):       z≡letter mod r^(j+1),            j≥0.        (2)

Here a cylinder fixes just finitely many initial digits and imposes no condition on the rest. For a fixed z, existence of a polynomial solution on a reduced congruence class containing P will likewise be equivalent to membership in this union.

## 2. From any finite menu to a letter

First suppose some finite menu is proposed. Ignore entries valid at only finitely many primes. In each other entry, division of each rational function into a polynomial and a proper remainder gives an actual polynomial: clear the bounded coefficient denominators of the polynomial part, then the remaining proper fraction tends to zero while being an integer infinitely often. It therefore vanishes identically. The equation holds identically by clearing denominators. Positivity is eventual and integrality holds throughout any class fixing the input modulo a common coefficient denominator where integrality holds once.

Fix a lift z. Refine the input congruences to agree with P modulo a common multiple of their moduli and all these coefficient denominators. This is a primitive class; by Dirichlet there are arbitrarily large primes in it. If some remaining formula works on this refined class, it is a polynomial solution on all large integers in the class. Prop. 1.9 of Elsholtz–Tao places its sufficiently large primes in a finite union of the seven kinds of classes below. Refine again to agree with P on every modulus in that finite union. Dirichlet now forces P itself into at least one of these classes. Thus if P misses all seven kinds, the first refined class already misses the proposed menu except for finitely many primes.

For checking the classification we record the families in our own notation and their reductions. In the list, L denotes the auxiliary literal condition
  P≡−g mod 4ab,    g | a+b,    gcd(g,4ab)=1.
The variables in each row are positive; division modulo a modulus denotes multiplication by a unit inverse. Family labels correspond in order to [Prop. 1.9](https://arxiv.org/pdf/1107.1010).
  
* I1: P≡−f mod 4ad and f | 4a²d+1. This is Mx(m=d,D=a).
* I2: P≡−f mod 4ac, aP+c≡0 mod f and gcd(f,4ac)=1. If r∤f then f | a+c, giving L. If r | f then 4ac | f+1, giving O(q=f,m=(f+1)/(4ac),a_O=c,D=a).
* I3: P≡−f mod 4cd, P²≡−4c²d mod f and gcd(f,4cd)=1. If r∤f this is Mx(m=d,D=c). If r | f then 4cd | f+1 and there is an O for P² with q=f,m=d,a_O=c,D=(f+1)/(4cd). This is impossible: every ordinary marker has Jacobi symbol (P/q)=−1, because (aD/q)=1 for q=4maD−1 by quadratic reciprocity, including the factor 2 if present, and (−1/q)=−1. The square of a unit has symbol +1.
* I4: P≡−1/g mod 4ab, g | a+b and gcd(g,4ab)=1. This is L for the inverse profile.
* II1: L itself.
* II2: P≡−4a²d mod f and 4ad | f+1. This is O(q=f,m=d,a_O=a,D=(f+1)/(4ad)).
* II3: P≡−4a²d−e mod 4ade and gcd(4ad,e)=1. If r∤e then e | 4a²d+1, giving Mx(m=d,D=a,f=e). If r | e then 4ad | e+1, giving O(q=e,m=d,a_O=a,D=(e+1)/(4ad)).

These reductions use P=1 at every prime other than r. They do not apply verbatim to profiles supported on several exceptional primes.

It remains to transpose O, Mx, L:

**O.** Write q=r^e g with r∤g. Then g | a+D; e≥1 since q>a+D. Also r∤(a+D), since z≠1 mod r and z≡−a/D mod r. Taking c=(a+D)/g gives the Type I letter −a/D at r^e. The full congruence z≡−a/D mod r^e holds, and (1) with the square vanishing forces e odd.

**Mx.** Write mD=h r^e and D=c r^j with r∤hc, so 0≤j≤e and c | h. If e=0 then f,Q≡−1 mod k, but (k−1)²>kD+1 since D≤k/4 and k≥4. Therefore e>0. Since fQ≡1 mod k and P≡−f mod k, write
  f=4h u−1,     Q=4h w−1.
Here r∤uw as z≠1 mod r. Multiplication gives
  4h u w−u−w=r^(e+j)c,     f w=u+r^(e+j)c.
Consequently c | u+w, and the Type II parameters m'=h/c, g=(u+w)/c, u,w,c give a letter at r^(e+j). The exponent e+j is odd, and z≡−u/w mod r^e, with e≥ceil((e+j)/2). This is precisely enough for (2). In general the congruence need not hold modulo the full power r^(e+j).

**L.** Divide a,b by gcd(a,b), preserving g | a+b since g is coprime to both. This weakens the modulus, so the congruence still holds. Then r | ab since otherwise 4ab | g+1≤a+b+1<4ab. Take a=A r^e with e≥1 exact and r∤b, swapping if needed. Then
  g=4A b t−1,     c=(A r^e+b)/g,     r^e=4t b c−(b+c)/A.
Here t is a positive integer since P≡1 mod 4Ab. Also A | b+c, r∤c and r∤t, the last because g≠−1 mod r. This is a Type II letter at r^e with variables b,c, multiplier t and cofactor (b+c)/A. Moreover z≡−g≡−b/c mod r^e, so certainly the required digits match. Inverting the profile in I4 just inverts the letter, already included by symmetry.

## 3. Every cylinder gives a marker

Conversely, for a Type I cylinder at n=r^e put q=4mab−1=n g, D=b. Since v≠1, r∤(a+b), so r∤g. The condition p≡1 mod g supplies g | p b+a. The cylinder supplies n | p b+a, giving O.

For a Type II cylinder at n=r^(2j+1) put
  f=4m c u−1,    Q=4m c w−1,    m'=m r,    D=c r^j,    k=4m c r^(j+1).
Then fQ=4m c²n+1=kD+1 and f w=u+n c. Thus p≡1 mod 4mc and the projected cylinder give p≡−f mod k, since r∤4mc. This supplies Mx with multiplier m'. In particular no higher digits are needed.

If every lift of v is covered by these cylinders, a finite subcover suffices. Indeed, if not, successively choose one more digit whose subfamily of lifts is not finitely coverable; each step has finitely many choices. The resulting lift belongs to a cylinder, contradicting the construction once its finitely many initial digits have been chosen. Take M to be the least common multiple of the finitely many auxiliary moduli g or 4mc. This proves (2), with a finite menu consisting only of O and Mx. The direct constructions also prove the single-profile assertion.

## 4. Counts and the role of higher powers

Among the r^i possible strings of i initial digits, a given residue has weight r^(−i). By (1), (2) and a union bound, for ε sufficiently small
  |H*(r)|/r ≪_ε ∑_{e odd≥1} r^(−(2/5−ε)e)
                  + ∑_{j≥0} r^((2/5+ε)(2j+1)−j−1)
             ≪_ε r^(−2/5+ε).
The part with e≥3 and j≥1 is O_ε(r^(−4/5+3ε)). Thus, even without any new estimate, there are at most O_ε(r^(1/5+ε)) possible classes rescued entirely by higher powers. This matches the independent local-menu note; ε is rescaled in the last statement.

For the stronger all-classes version fix v not a letter at r and use **conditional weight within its fiber**, where one prescribed residue mod r^i costs r^(1−i). Apply (1) with ε=1/100. The Type I contribution of e≥3 is
  ≪ ∑_{e odd≥3} r^(1−0.39e) ≪ r^(−0.17).
The Type II contribution of j≥3 is
  ≪ ∑_{j≥3} r^(0.41(2j+1)−j) ≪ r^(−0.13).
For j=1,2 apply the uniform bound (3) of the fixed-ordinary note with d=j, a=−v mod r. There are O(r^(j−1/2000)) data with this prescribed first digit, each costing r^(−j), hence these two contributions are O(r^(−1/2000)) in total. Thus the union occupies strictly less than the whole fiber for every sufficiently large prime r, uniformly in v. This proves, subject only to review of that estimate,
  v∈H*(r) iff v is a Type I or Type II letter at r.                  (3)
For the forward obstruction a missing lift need not be explicitly found. Conversely when v is a base letter, §3 uses just one formula. No statement here says this threshold is as small as the numerical example below.

## 5. Simultaneous prescribed marker minima, outside any given menu

Take r>7, v a nonresidue outside H*(r), and fix a missed lift z in (2). Given any proposed finite menu, the first refinement in §2 supplies a fixed modulus N such that primes p agreeing with P mod N miss the menu except at finitely many p. Enlarge N to include 840, r and all primes less than r. Take primes
  s>max(N,r),    s≡7 mod 8,    s<t<2s,    t≡2 mod 3.
Such pairs exist for arbitrarily large s by the prime number theorem in fixed arithmetic progressions. Put U=lcm(N,840,4 lcm(1,…,t−1)), with every factor of s and t stripped out. Impose
  p≡P mod U,     p≡−2 mod s,      p≡−3 mod t.
These are primitive CRT data, giving infinitely many primes. They agree with the finite-menu obstruction. By reciprocity the least positive quadratic nonresidue mod p is r: all primes below r are residues (including 2 since p≡1 mod 8), while (r/p)=(v/r)=−1.

The first O has q=s. Smaller q would be tested entirely by P and hence impossible by §2. The endpoint works with m=(s+1)/8, a=2, D=1 and b=(p+2)/s odd, hence it is primitive. The first Mx has k=4t. For k=4i with i<t and s∤i the congruence would hold at P, impossible. If s | i then i=s. The pair m=1,D=s would force a factor f≡3 mod 4 of 4s²+1, impossible since every prime divisor of that number is 1 mod 4. For m=s,D=1 we have f≡2 mod s and f≡3 mod 4. Hence f≥3s+2 as s≡3 mod 4; also Q≡3 mod 4, contradicting fQ=4s+1. Finally the endpoint k=4t works with D=1, m=t, f=3, Q=(4t+1)/3, again primitive. Thus both minima can simultaneously be delayed beyond any bound depending only on the fixed least nonresidue.

The progression avoids only the chosen menu, not all conceivable menus. In fact its endpoint markers exhibit two new formulas; their parameters were chosen **after** the proposed finite list was fixed.

## 6. Audit and scope

The companion Python check enumerates exact base letters, verifies the reduction of all seven families on small profiles, and checks a small finite example with r=17, v=5, s=23, t=29 and p=11,211,015,816,001. The minima are q=23 and k=116, by complete enumeration below and including each endpoint. This example does **not** assert a global obstruction at 17. The three distinct denominators for the ordinary endpoint are 2,924,612,821,566; 67,266,094,896,006; and 16,393,940,299,127,868,250,338,783.

Weakest dependencies: (2) uses the published classification and the exact reductions, not an unproved density heuristic. The count uses published pointwise estimates, not a restriction to prime n. The all-classes strengthening (3) additionally needs the separate cubic/quintic uniform estimate. The prescribed-minima conclusion in §5 needs only v outside H*(r), available for almost every nonresidue by (1) and (2). No part settles existence of Erdős–Straus splits for all primes.