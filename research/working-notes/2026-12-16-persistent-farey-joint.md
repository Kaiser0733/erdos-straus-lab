> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# Joint failure problem for the three low levels (candidate, 2026-12-15 22:56 UTC)

Use the five slices of persistent-farey.md. At composite inputs n≡1 mod 4, use BOTH of the following strengthened tests. In M1 impose x | b+D, where b=(Dn+x)/f. In M2 take m|(n+x)/(4D) and require x|4mD²+1, not merely a≡−nD mod x for a=(n+x)/(4Dm). This stronger M2 implies the a test from the earlier note, since 4mD is a unit mod x and n=4mDa−x; conversely the a test implies x|a(4mD²+1), hence the strong test when gcd(a,x)=1. At primes n>x both strengthenings are automatic. Check the integrality 4D|n+x in M2 and 4D|xn+1 in M3 separately. With these conventions all hits, even at composite n, imply one of two reduced congruences with positive parameters:
  O: q=4mDa−1,  nD≡−a mod q;
  M: Q≡3 mod 4, b+D=Q a,  nQ≡−1 mod 4Db.
For O1/O2 this follows from the formulas immediately. For M1 take Q=(b+D)/x, then 4mDb−1=nQ, forcing Q≡3 mod 4. For M2 take Q=(4mD²+1)/x and b=Q a−D=(nD+a)/x. For M3 take Q=x, a=(b+D)/x. Conversely these primitives give the corresponding splits. In O, χ_q(n)=(n/q)=(−aD/q)=−1 since q≡−1 mod 4aD. In M, if n were a square, then (Db/Q)=+1 since nQ≡−1 mod 4Db (apply reciprocity, or Q≡−1/n mod 4Db). But b≡−D mod Q forces (Db/Q)=−1. Thus no odd square can pass. This is consistent with the classical obstruction in Elsholtz–Tao, Prop. 1.6, https://arxiv.org/pdf/1107.1010; no priority claim. The extra M1 condition matters at nonunits: n=25,x=5,D=1,f=15 would otherwise pass but Q is not integral. Likewise the weak M2 test at n=25,x=15,D=1,a=5,m=2,b=2 gives a real split (20,10,100) but Q=9/15 is nonintegral, so it must not enter the restricted search. All of this concerns only the restricted certificates; squares do have Egyptian fraction solutions in general.

Outside the 24 square residues modulo 840 every n≡1 mod 4 hits already at x≤2: if n≡5 mod 8 then (n+1)/2≡3 mod 4 gives O1. Now n≡1 mod 8. If n≡2 mod 3 use 3|n+1; if n≡2,3 mod 5 then 5 divides 2n+1 or n+2 and its complement is 7 mod 8 in that numerator. If n≡3,5,6 mod 7 use 7|2n+1, n+2 or n+1 respectively. These all fit O1 at D=1 or 2.

**Pointwise necessary norm restrictions.** If a prime p≡1 mod 24 in a square class mod 840 misses every low level then all odd primes q|p+h or q|hp+1 satisfy (−h/q)=+1 for h=1,2,3,7,15. Also q|4p+1 gives (−1/q)=+1 and q|8p+1 gives (−2/q)=+1. Here p is larger than all these h. At h=1,2 use O1 exactly as above: at h=2 an inert 5 mod 8 has complementary 7. The last two statements use O2 x=4,8 at D=1 (3|8p+1 permits multiplying an inert 5 mod 8 by 3).
For h=3,7,15 put K=(p+h)/4, T=(hp+1)/4. At h=3 an inert q≡2 triggers M2 or M3 with m or b equal to q. For h=7,15 both K,T are even, and M2 and M3 at D=1,2 give the following forbidden residues:
  h    m|K   m|K/2   b|T   b|T/2
  7      5       3     6       5
 15     11      14    14      13
At 7, inert q≡3,5,6 is covered by q or 2q. At 15, inert q≡7,11,13,14 is covered the same way except q≡7 in K and q≡11 in T. In the first case K/(2q)≡11 or 14 since p≡1 or 4 mod 15, and in the second T/q≡14. This proves the simultaneous constraints within the low levels; earlier unrestricted seven-slope tests also include p+4,p+8 but do not on their face stay at D≤3.

Example: p=2312828281 prime ≡1 mod 840 (trial divided through floor √p). It satisfies all eleven restrictions and in fact misses every one of the five slices for x≤11 at D=1,2,3. Following are the factorizations, in increasing h:
  p+1=2·30133·38377
  p+2=3·83·9288467,    2p+1=3·11·140171411
  p+3=4·13·31·1434757, 3p+1=4·12919·134269
  p+7=128·18068971,    7p+1=16·569·1778317
  p+15=8·23·12569719,  15p+1=8·19·228239633
  4p+1=625·14802101,   8p+1=9·2055847361.
At x=12 O2 works: 12p+1=17·109·151·99191, q=2567=17·151, m=3, a=214,b=900985, giving (578432370,1484835756402,6251470766270355). Verified with exact integer cross-products; 99191 also gives a valid q.

**Conditional obstruction to ANY bounded x-prefix.** Assuming the prime-tuples conjecture for admissible finite lists of positive-slope affine linear forms (Dickson), for every integer B≥1 there are infinitely many p≡1 mod 840 for which the first x giving a hit at D=1,2,3 is exactly B+1, in both O and M. The main statement here is the explicit conditional reduction; the prime-tuples input is not proved. Thus a finite maximum according to a computer scan should not be interpreted as a universal bound.

Proof. List all distinct reduced slopes C/A from the expressions Dp+x, p+x and px+1 with x≤B and D=1,2,3; take coprime positive A,C accordingly. For each use L=(Ap+C)/(A+C). Let J be one plus the list size. Choose M divisible by 840, 4(B+1), all primes ≤J, and for each listed pair by (A+C) times all these primes and all slice periods 4xD, x/D when integral, and x. (One may use the product of the finitely many required factors.) Impose p≡1 mod M. Choose a prime Q≡−1 mod 4(B+1) avoiding M, all A+C and all nonzero C−A(B+1). These differences are indeed nonzero since C/A≤B. Impose p≡−(B+1) mod Q. On this progression the forms p and L have integral coefficients as functions of the progression index, and are all nonzero mod Q. At primes r|M all are 1 modulo r: for any later extra prime divisor of M from an A+C factor, ensure M/(A+C) is divisible by r for every pair, e.g. square the chosen M before choosing Q. At every other prime r>J not dividing any leading A, each excludes at most one class; if r|A then the corresponding form is a nonzero constant mod r by coprimality. This proves admissibility. Dickson yields infinitely many p where all L and p are prime.

Each original numerator at x≤B is now its value at p=1 times such a large prime L≡1 modulo the required slicing periods. Its divisor test therefore reduces to the same test at p=1, including division by 4D or, for M1, the single residue f≡−1 mod 4xD. All fail: D+x<4xD−1; in O2 both factors would be at least x/D−1 and (x/D−1)²>x+1 for x=4mD²; in M2/M3 the largest possible small factor (x+1)/(4D) is less than x−D for x≡−1 mod 4D and x≥4D−1, while M2 may equivalently test a≡−D mod x there. Finally at x=B+1 the same Q divides p+x and is −1 and −p mod 4x, giving O1 and M1 at D=1. No conclusion about the unbounded frontier x up to order p^{1/3}.



## Exhaustive joint-failure test, 2026-12-15 22:59 UTC

**Candidate finite result.** For every positive n≡1 mod 4 below 12,600,000,000, a hit in those five slices at D∈{1,2,3} and x≤23 exists if and only if n is not a square. Here the extra M1 divisibility x|b+D and the strong M2 condition x|4mD²+1 are both essential at composites, and both checked throughout. The constant 23 is best possible on this interval. For primes on the same interval the best possible constant is 16. This is a restricted-certificate result, NOT a numerical verification record for the full conjecture, and not a claim either threshold persists indefinitely. The preceding conditional obstruction predicts neither does.

For reproducibility, first mark the 24 classes modulo 840 that are odd squares. Everything else was proved algebraically above. For each listed u and 0≤t<15,000,000 take n=840t+u. Mark successes by these small sufficient progressions with D=1..3, x=1..16 and the indicated q,f,m,b=1..2500. This leaves ALL squares and very few others. Conditions and congruences for n:
~~~
O1:   4xD | q+1                         Dn ≡ −x mod q
O2:   4D² | x, (x/D) | q+1              xn ≡ −1 mod q
M1:   f≡3 mod4, gcd(f,xD)=1             Dn ≡ −x mod f, n ≡ −f mod 4xD
M2:   x | 4mD²+1                        n ≡ −x mod 4mD
M3:   x | b+D, gcd(x,4Db)=1             xn ≡ −1 mod 4Db
~~~
The M1 extra condition holds in the wheel since f is a unit mod x and f(b+D)=Dn+x+fD. The M3 inverse always exists in this sublist. Convert each progression to one in t by elementary CRT (or discard if incompatible). Duplicates or contained progressions may be dropped. **Do not filter composites.** For each unmarked nonsquare run the full five tests enumerating actual positive divisors for x=1..23, D=1..3. Use in M1 both 4xD|f+n and x|((Dn+x)/f+D); in M2 use m|(n+x)/(4D), x|4mD²+1. Counts by u: (unmarked total, unmarked nonsquare).
~~~
  1 4743  467     9 3071  933    25 2657  519    49 2359  221
 81 4158 2020   105 7291 6756   121 4547  270   169 4432  156
225 6476 5407   249 2955  817   289 4385  109   345 5658 4589
361 4507  231   385 2280 1211   441 5186 4117   505 3023  885
529 4351   74   561 5232 3094   585 4969 3900   609 2611 1542
625 2800  662   681 4446 2308   721 2776  638   729 3433 1295
~~~
Totals 98,346 unmarked, of which 42,221 nonsquares; the complementary 56,125 are exactly all odd squares in the given interval. Only the following seven nonsquares require x>16. All are composite (displaying one proper divisor).
~~~
n           divisor  first x  D   test and parameter
  85959721     173      17    2   M1 f=31
 156657601      17      20    1   O2 q=17219
 393523425       3      17    2   M1 f=24127
1629215721       3      19    1   M3 b=1178075
2739767625       3      18    1   M1 f=11511
4361011281       3      23    1   M2 m=708877
9193556241       3      18    1   M1 f=4167
~~~
At the x=23 extremum, (a,b,Q)=(1538,189609253,123283) gives (206722023918998978,1090252826,586161949507091270016561). For prime optimality, p=2020345441≡121 mod 840, prime by trial division through floor √p, has no hit with x≤15. M1 first succeeds at D=1,x=16,f=2690207=13·206939. Indeed p+16=13·751·206939, m=31609932, b=751, Q=47, triple (379824942912,505758912,47961099486896529012). Both displayed triples checked by arbitrary-precision cross multiplication. The wheel and unmarked full divisors were computed in exact-range JS Number integer arithmetic; every number in the tests is less than 2^53, with final triples computed separately using BigInt.
