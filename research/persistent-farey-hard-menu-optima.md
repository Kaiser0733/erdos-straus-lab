# Seven exact menu optima on the hard progression
16 December 2026. Candidate theorem with a finite verification, for independent review. No priority claim. This counts coverage by bounded lists of formulas; it is **not** a bound on the fraction of all primes with an Erdős–Straus solution. A prime outside the menu may have many other solutions.

## 1. Result

Restrict the input to primes p≡1 mod 840. A formula is a triple of rational functions in p over Q; success means three positive integer values x,y,z with 4/p=1/x+1/y+1/z. Among fixed lists of at most L formulas, the following are the proposed exact **maximum relative densities of covered primes within this progression**:

| L | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| optimum | 1/10 | 1/5 | 3/10 | 43/120 | 5/12 | 19/40 | 8/15 |

The answer is unchanged if the denominators must be pairwise distinct. All the optima are attained by triples of degree at most two. The conclusions through L=3 require **no enumeration**. The upper bounds for L=4,…,7 use the small exhaustive computation in §5 and its companion script.

By the separate candidate theorem in `2026-12-16-persistent-farey-adaptive-menus.md`, the same numbers are also the *limiting* best fractions for formulas chosen afresh on each block (X,2X] with fixed degree bound D≥2 and that note's fixed helpers. This last extension uses the interpolation argument. The ordinary fixed-list calculation here is independent of that extension.

An ordinary rational function taking integer values at infinitely many positive integers equals a rational-coefficient polynomial: divide, clear coefficient denominators, and the proper part tends to zero while integral along that sequence. For entries succeeding at infinitely many primes the reciprocal identity is therefore a polynomial identity after clearing denominators. The polynomials are positive at all real n>0. Indeed the positive connected component containing a success cannot have a finite positive endpoint: on it each polynomial is >n/4. Continuity preserves a strictly positive lower bound at a putative endpoint. This argument is applied only to polynomials, never across a pole of a rational function.

All prime densities below are simple CRT counts on fixed moduli, by the prime number theorem in arithmetic progressions (e.g. [Bennett et al., Theorem 1.3](https://arxiv.org/pdf/1802.00085)). Distinctness removes at most finitely many inputs from any triple unless a pair is identical. For the upper bound repetitions are allowed.

## 2. Polynomial shapes

For an entry with positive prime density, order its three polynomials x,y,z by eventual size. Then deg x=1, deg y≤2, deg z≤4. In fact x≤3n/4, y≤2n x/(4x−n), z≤n x y at successful integer inputs (the last uses that 4xy−n(x+y) is a positive integer). Also x,y,z>n/4. Three linear polynomials are impossible: for a linear F(n)=a n+b we have b≥0 by positivity, so n/F(n) is nondecreasing and strictly increasing if b>0. The three terms must sum to 4, forcing zero intercepts. Integrality on infinitely many primes then forces positive integer slopes and the sum of reciprocal slopes would be at most 3.

**Two linear terms.** Write x=(n+t)/H, y=(n+s)/J, with H,J>0 and t,s≥0. Comparing at infinity gives H+J=4. Then
  z=n(n+t)(n+s)/((Ht+Js)n+4ts).
If t,s>0 the root of the denominator must be −t or −s, forcing t=s. Then z=n(n+t)/(4t). If a shift is zero take t=0,s>0 by permutation; z=n(n+s)/(Js).

**One linear term.** Necessarily x=(n+t)/4 by comparison at infinity, and t>0. Any success in our progression makes t a positive integer ≡3 mod 4. Put U=n(n+t). Then
  (4t y−U)(4t z−U)=U².
Both factors are positive for n>0 by the reciprocal identity. Unique factorization over Q gives
  4t y=U+k n^i(n+t)^j,
  4t z=U+k^(−1)n^(2−i)(n+t)^(2−j),                                  (1)
with k a positive rational and 0≤i,j≤2. Choose the order with i+j≤2. A polynomial of degree four here necessarily contains n as a factor.

## 3. A single nonsquare first digit is necessary for each entry

The local integrality tests factor over the prime powers in the common coefficient denominator. At least one prime ℓ has a test excluding **every square unit**: otherwise CRT would give a primitive square class solved by this polynomial triple, contradicting the square-class obstruction recalled before [Elsholtz–Tao, Prop. 1.9](https://arxiv.org/pdf/1107.1010). This is a statement about polynomial congruences, not a claim about individual square inputs. Because p≡1 mod 840, the entry could not have positive density if this blocking prime were 2,3,5 or 7. At an odd prime every square first digit among units lifts to square units at all powers, so every admitted first digit at a blocking prime is nonsquare.

In the two-linear case each local test on a unit input is a linear congruence or automatic, since the quadratic denominator has a factor n that is a unit. A nontrivial test at ℓ fixes one first digit.

For (1), consider first any odd prime ℓ not dividing t. Local integrality of both expressions is equivalent to each extra monomial being ℓ-integral, since U is integral. On unit inputs this is simply a lower bound on the valuation of n+t, or an automatic or impossible condition. Any nontrivial possible constraint fixes n≡−t mod ℓ.

For odd ℓ | t set h=ν_ℓ(t)>0. Since n and n+t are units, integrality forces k to be an ℓ-adic unit. Modulo ℓ^h the two integrality conditions reduce to the same equation
  n^(2−i−j)≡−k mod ℓ^h.                                                (2)
For exponent zero the test is constant. For exponent one it fixes a single first digit. Thus only i=j=0 and a quadratic test could require further work.

**The apparently two-digit case.** In (1) with i=j=0 write c=k=4t y−U. Any successful evaluation makes c a positive integer divisible by 4. We have gcd(t,c)=1: an odd prime dividing both would force that prime to divide every successful input by the first equation of (1). Put b=ν₂(c)≥2. Then
  y=(U+c)/(4t),     z=U(U+c)/(4tc).
For every odd r | c and a successful prime input p not equal to r, integrality forces p≡−t mod r, since otherwise r∤U(U+c). If b is odd then b≥3 and t≡−1 mod 8. Indeed 4 | p+t and, if ν₂(U)=2, the numerator of z has valuation 4 while the denominator has valuation ≥5. Thus 8 | p+t in this case.

Take a successful prime p not dividing tc. By (2), p²≡−c mod t. The Jacobi symbol (−c/t)=1, but (−1/t)=−1 as t≡3 mod 4. Also (2/t)^b=1 by the preceding parity check. Consequently at least one odd prime r | c has (r/t)=−1. Quadratic reciprocity gives
  (−t/r)=(r/t)=−1.
For this r the successful primes are all in the **single** nonsquare first digit −t mod r, apart from the possible exception p=r. Such r cannot divide 840. The two-digit test at the original ℓ was genuine, but it was not the most useful blocking prime to select.

We have proved: every positive-density entry on p≡1 mod 840 is confined, up to finitely many primes, to p≡v mod r for some prime r≥11 and one nonzero nonsquare v. This is stronger here than merely bounding the number of digits at a prescribed blocker by two. In particular a single entry covers at most 1/10.

## 4. Full or at most half on a proposed digit

Fix p≡1 mod 840 and p≡v mod r, r≥11 prime and v a unit, and put N=840 r. On this class any given polynomial triple as above either meets the integrality test everywhere, or has relative coverage at most 1/2. Here "everywhere" can be taken to mean all positive integers in the class, not just primes.

Indeed at any prime ℓ∤N, ℓ≥11, a nonintegral polynomial coefficient requires a root of a nonzero reduction after scaling; at most 4 of the ℓ−1 unit first digits qualify. Otherwise there is no restriction there on any integer. At ℓ | N the input is already a fixed unit modulo ℓ^νℓ(N). In the two-linear shapes any nonconstant requirement is a linear congruence and any proper refinement costs at least a factor ℓ. For (1) and odd ℓ∤t the valuation threshold on n+t has the same property. For odd ℓ | t use (2): a nonconstant test has at most one lift of the given first digit at every higher power since its derivative is a unit. Finally at 2, x integral forces 4 | n+t. The valuation of 4t is 2 and U is divisible by 4; integrality of the other terms is therefore just a threshold on ν₂(n+t) via (1), since n is odd. A necessary additional digit costs at least a factor of two. These arguments show the claim directly. The only possible losses from additionally requiring distinctness are finite or total.

## 5. Finite test for every full digit at 11 and 13

For a polynomial triple integral throughout the class p≡1 mod 840, p≡v mod r, no prime other than r can occur in the denominators of the three evaluations at **1**. To see it, at any other prime approximate 1 modulo arbitrarily high powers inside this class by CRT; use integrality there. At r, every such evaluation has denominator dividing r³. In fact for a polynomial of degree d≤3 select d+1 inputs in the class with their pairwise differences of exact r-valuation 1, for instance n₀+840r j for j=0,…,d. Lagrange interpolation evaluated at 1 has denominator of r-valuation at most d in each summand. For degree 4 use the factor n from §2: divide the polynomial by n and apply this to the resulting degree-three polynomial, whose values at these r-unit inputs are still r-integral. At least one evaluation at 1 is nonintegral, since 4 cannot be a sum of three reciprocals of positive integers.

Therefore for some e=1,2 or 3 the scaled values
  (r^e x(1), r^e y(1), r^e z(1))
are a positive integer solution of 4/r^e, not all divisible by r. All such values can be enumerated, and each ordered triple of values gives only finitely many shapes:
* For the two positive equal shifts, t=1/(4z(1)−1), and H,J follow from x(1),y(1).
* For the zero first shift, H=1/x(1), J=4−H, and s=J y(1)−1.
* For (1), t=4x(1)−1, and for each i,j the value y(1) determines k=(4t y(1)−1−t)/(1+t)^j.

For each e let n=r^e. Enumerate the ordered-by-size integer denominators X≤Y≤Z via
  n/4<X≤3n/4,    ((4X−n)Y−nX)((4X−n)Z−nX)=(nX)².
The first factor is a positive divisor ≤nX; trying every such divisor is exact. Try all permutations of the resulting values in the polynomial shapes. Integrality on the input class is equivalent to integrality on the first five consecutive terms of that progression: expand the degree-at-most-four polynomials on the progression in the binomial basis by successive differences. This gives the following finite computation, reproducible in the companion script:

| r | sorted primitive-at-r evaluation triples at e=1,2,3 | full nonsquare digits |
|---|---|---|
| 11 | 9, 15, 180 | 7, 8, 10 |
| 13 | 4, 20, 188 | 5, 6, 8, 11 |

Here primitive-at-r means only that the three integer values are not all divisible by r. The enumeration permits repeated denominators, strengthening its upper-bound use.

## 6. Upper bounds and matching degree-two formulas

For L≤3 the upper bound L/10 follows already from §3. For L≤7 write a,b for the numbers of distinct **full** digits at 11,13 arising from the assigned digits of entries in our list. Then a≤3,b≤4 by §5. The still-uncovered fraction after those full digits is R=(1−a/10)(1−b/12). Each of the remaining at most L−a−b entries adds at most max(1/20,R/16): a partial entry qualifies for at most half its digit by §4, while a full digit at r≥17 intersects the remaining part in fraction R/(r−1) by CRT. Repetitions of an already counted full digit add nothing. Hence
  coverage ≤ 1−R+(L−a−b) max(1/20,R/16).
The elementary maximum over a,b is at a=min(3,L), b=max(0,L−3) for L=1,…,7. It equals the table in §1.

For attainment use these ordinary formulas: given m,a,D put q=4maD−1, B=(pD+a)/q, and take
  (m a B, p m D a, p m D B).
The three choices (m,a,D)=(3,1,1),(1,1,3),(1,3,1) have q=11 and cover respectively the digits 10,7,8 at 11. Next use (2,1,5),(2,5,1), with q=39; p≡1 mod 3 supplies the factor 3, giving respectively digits 5,8 at 13. Finally for f=7 or 15 put
  A=(p+f)/104,     B=(p(105/f)+1)/104,
and take (26 A B, 26 A, 26 p B). Since p≡1 mod 8 these formulas cover respectively digits 6,11 at 13. All seven identities follow by multiplication, are integral on the indicated classes, and have distinct entries for sufficiently large p. Thus the bound is attained for each prefix of the list.

## Scope and audit

The upper bound for one through three formulas uses only the shape and one-digit arguments and the classical square-class obstruction. The extension through seven uses the precise enumeration and the full-or-half dichotomy. Independent review should check the two-digit case in §3, the prime versus all-integer distinction in §4, interpolation after removing the factor n from a quartic, and every shape in the script. No statement here claims that these seven fixed formulas solve all hard primes or that the uncovered primes lack other decompositions.