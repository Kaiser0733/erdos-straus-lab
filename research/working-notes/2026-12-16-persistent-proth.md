> Working research. Individual sections may be unrefereed, conditional, or superseded; see ../../PROGRESS.md for the verified results and gaps. No priority claim.

# All exponents in the classic 3·2^t+1 Proth sequence (candidate; no priority claim)

Unlike a formula limited to exponents divisible by 15, this is unconditional for every exponent t≥0. It gives three DISTINCT positive denominators. It says nothing about the number of primes in that sequence. It covers integers, not just primes.

Core identity. For any positive even z let N=3z⁴+1, A=z²/2−z+1, B=z²/2+z+1, K=3AB. Sophie Germain factorization gives 4K=N+11. If z≡1,2,...,10 mod11, take d from the row:
~~~
 z mod11     1   2   3   4    5        6        7   8  9  10
 d           B   –   A   K    9A²B     9AB²     K   B  –  A
~~~
At every non-dash entry direct reduction gives d≡8 mod11, i.e. 4d≡−1, and d|K². Set
  Y=N(K+N d)/11,  Z=(N K+K²/d)/11.
Both are positive integers by the congruences, (11Y−NK)(11Z−NK)=(NK)² and therefore 4/N=1/K+1/Y+1/Z. Since N>11, Z>K and Y/Z=Nd/K>1.

Now let t=4j>0 and z=2^j. The only missing cases ±2 modulo 11 occur precisely for j≡1 mod5. If j≡1 mod3 then N≡0 mod7; if j≡2 mod3 then N≡−1 mod7. The remaining case j≡0 mod3 gives j≡6 mod15 and then 61|N: indeed 3·2^24+1≡0 mod61 and 2^60≡1 mod61.

For t not divisible by 4, N=3·2^t+1 is 2,3,0 mod5 at t=1,2,3 mod4 respectively. Thus only familiar exits are needed, as detailed below. At t=0, use (2,3,6) for N=4.

The same argument covers ALL N=3H^t+1, t≥0, for any positive even H≡±2 mod5 such that for some integer k≥0, H≡±2^k separately at 7,11,61 (signs independent). Use kj in place of j in the residue analysis only. The polynomial table also covers all H≡±1 mod11, H even and ≡±2 mod5, with no restriction at 7 or 61. This wider base statement requires the following simple exits:
* Multiples of 5,7,61 inherit respectively the triples (2,4,20), (2,15,210), (16,488,976) by scaling all denominators.
* Odd N≡3 mod4 has 4/N=1/L+1/(NL), L=(N+1)/4; replace the second term by 1/(NL+1)+1/[NL(NL+1)]. Odd N≡5 mod8 has q=(N+1)/2≡3 mod4. If N≡1 mod8 and −1 mod7 take q=7. Both have q|N+1, q≡−1 mod4; take a=D=1 below.
* N≡1 mod8 and 2 mod5 gives q=(2N+1)/5≡7 mod8; take a=1,D=2. N≡1 mod8 and 3 mod5 gives q=(N+2)/5≡7 mod8; take a=2,D=1.
* In each q line, m=(q+1)/(4aD), b=(DN+a)/q, use (mab, NmDa, NmDb) from the identity ND=4mDab−a−b. The only potential duplicate among the last two requires a=b, which is excluded in the displayed cases: b=2,5 in the first and last lines, and when q=7, b=(N+1)/7 is even. The first term is smaller than both others as b<ND and a<ND.

No finite rational-function menu in N alone can cover even H=2: use t=j!→∞, when N tends to 1 at 2 and 4 at every odd prime, giving primitive square classes at every finite modulus. Proper-part division and Elsholtz–Tao Prop. 1.6 again apply as in the power note. The quartic-root choice z evades precisely this obstruction. This does NOT forbid a finite menu restricted only to prime outputs.

Checks: BigInt table, congruence and ordered cross-products at j=1…60 (the residue proof applies for all j), and all small exceptional triples. No claim that these sequences are new or that this suffices for arbitrary p.

For H≡−2 mod5 the t≡1 and 3 mod4 entries of the mod-5 table exchange places; all three nonzero exponent classes still use the listed exits.

## Why replacing the fourth root by a square root cannot work (candidate)

For every positive SQUAREFREE k=4^h−1, h≥1, let P(Y)=kY²+1 and take Y_j=2^(j!), N_j=P(Y_j). **There is no finite collection of triples of rational functions in √N and √(N−1), even with arbitrary complex coefficients and no prescribed first denominator, giving a split into positive integers for all sufficiently large j.** In particular k=3: the fourth-root formula above handles a sequence for which even both square roots are insufficient in this finite-menu model. This is a statement about an infinite integer sequence, not a restriction only to prime outputs or a lower bound on arbitrary algorithms. It does not exclude cubic roots.

### 1. Reduction to integer-valued parameters

We have N_j→1 at 2 and N_j→k+1=4^h at every odd prime, hence eventually no fixed prime factor. Also N_j is not a square for large j: if N_j=z², one of z±1 is divisible by 2^(2j!−1), too large.

If some rational triple worked infinitely often, first restrict each expression to algebraic coefficients: expand its numerator and denominator in a basis of their coefficient span over the algebraic numbers. At algebraic inputs giving an integer output, each component of the numerator is that integer times the corresponding denominator component. Some denominator component is nonzero on an infinite subsequence; do successively for each expression. Enclose these coefficients and √k in a finite Galois extension F of the rationals. For large j, √N_j is not in F. Otherwise two such roots in an infinite subsequence have the same signs under all automorphisms, hence rational ratio; this is impossible since a prime to odd exponent in the earlier nonsquare is absent from all sufficiently late terms. In the field F(Y,√P), P has simple roots so is not a square. Reduce in the basis 1,√P, discarding finitely many specialization poles. Independence forces the √P coefficient to vanish at infinitely many Y_j, hence identically. Automorphisms similarly show the remaining function belongs to Q(Y), and proper-part division makes it a polynomial (bounded fractional denominator, remainder tending to zero). The reciprocal identity holds identically.

P is irreducible. Exactly one or two denominator polynomials have P as a factor. Indeed at least one must by clearing denominators. If all three did, dividing by P would give positive integer values for large j, since N_j avoids the fixed coefficient denominators, contradicting 4≤3. Every unmarked polynomial has values coprime to N_j for all large j by Bézout and eventual absence of fixed prime factors.

Use the normalization from persistent-atomic.md. On an infinite subsequence there are rational polynomials a,b,c,d,e, and f as below, all giving positive integers there, a≤b eventually.
  I:  triple (Pabd, acd, bcd);  4abd=P e+1, a+b=c e, f=4acd−P, f b=P a+c, f e=4a²d+1.
  II: triple (abd, P acd, P bcd); 4abd=P+e, a+b=c e, f=4acd−1, f b=P c+a, f e=P+4a²d.
For clarity: strip P from the marked denominators and write the same-type pair as Ga,Gb with gcd(a,b)=1 at the inputs. Denote the remaining stripped or unmarked denominator by C. In I, (4C−1)Gab=P C(a+b), so P|4C−1 at the inputs by coprimality with the unmarked pair, and ab|C. In II, (4C−P)Gab=C(a+b), also ab|C since C is coprime to P. With C=abd and e as above, eG=d(a+b), gcd(e,d)=1 gives G=cd. All parameters are polynomial on a subsequence: G is a monic polynomial gcd times one of finitely many rationals, by Bézout and bounded coefficient denominators; fix such a value, then use proper-part division on the remaining ratios. The argument does not require prime values of P.

The three denominator polynomials are positive on the entire real line: otherwise approaching their largest real zero from above contradicts each denominator ≥P/4 there, since P≥1 everywhere. In particular a,b,c,d, and e=(a+b)/c are strictly positive on the ENTIRE real line, by their product formulas and eventual positivity. This observation removes every linear factor and simplifies the degree classification.

### 2. Exactly one nonlinear case survives the degree test

In II, e≤a+b≤2ab on the inputs shows deg(abd)=2. Since all component degrees are even, one is quadratic, the others constant. If d is quadratic, a,b,c,e are constant and d is affine in P. Otherwise b is quadratic, a,d constant; c e=a+b forces one of c,e constant. Then 4abd=P+e makes b affine in P in either case (if c constant, (4ad−1/c)b=P+a/c). All parameters are polynomials in P.

In I, P=(4abd−1)c/(a+b) gives deg(acd)=2. If c is quadratic then a,d constant, f e=4a²d+1 makes f,e constant, so c,b affine in P. If d is quadratic then a,c constant, and f b=P a+c with b positive everywhere implies b or f is constant; all are polynomials in P again. If a is quadratic then c,d constant, f b=P a+c and deg b≥2. Thus deg f≤2. Constant f gives polynomials in P; degree one is impossible since f=(P a+c)/b>0 everywhere. It remains only to exclude quadratic f.

Whenever all parameters are polynomials in P, take a common coefficient denominator M. For a sufficiently late input, N_j is a unit square modulo M; choose arbitrarily large odd s with s²≡N_j mod M. At P=s² the parameter identities then hold in positive integers. In II, q=4acd−1≡3 mod4, qb=s²c+a implies (s²/q)=(−ac/q)=−1 in Jacobi symbols, impossible because (ac/q)=+1 by q≡−1 mod4ac. In I, s² e=4abd−1 gives e≡3 mod4, and (d/e)=+1: for each odd prime r|d, (e/r)=(−1/r), so (r/e)=+1, and if 2|d then e≡7 mod8. But e|4a²d+1 forces (d/e)=−1, again impossible.

### 3. Excluding quadratic f by exact Vieta descent

Write C=c²d, W=4cd. We have
    f g=P²+4C,   a=(P+f)/W,   b=(P+g)/W,
where g=4bcd−P is quadratic. Thus for some positive rational ρ and positive integer L, after exchanging f,g if needed,
    f=ρ (kY²+2kL Y+1+2kL²),
    g=ρ⁻¹(kY²−2kL Y+1+2kL²),
    C=kL²(1+kL²).
Indeed, compare quadratic factors with leading coefficients normalized to k. The linear coefficients are opposite, cannot both vanish (the quadratic in Y² has negative discriminant), and the constants hence agree. The common constant V>0 satisfies V²=1+4C, so is an odd integer. Comparing Y² gives the positive linear coefficient 2kL with L rational and kL²=(V−1)/2 an integer, forcing L integral by squarefreeness. By valuation comparison kL|cd: at each prime, v(cd)≥ceil(v(C)/2)≥v(kL).

Let P₀=k+1, U=P₀+2kL(L+1), J=P₀+2kL(L−1). Since Y_j→0 at 2, f(0)=ρ V≡−1 mod the 2-part of W. Hence ρ has odd numerator and denominator. Since Y_j→1 at odd primes, f(1),g(1) are integral there, and hence integers everywhere. Put ρ=A/B in lowest terms; then B|U, A|J. Write u=U/B and v=J/A; both are divisible by 4. At every odd prime power in kL, f(1)=ρ U≡−P₀ while U≡P₀ is a unit. Thus ρ≡−1 at the odd part of kL. If L is even, V≡1 mod 2^(2+v₂(L)), so also ρ≡−1 at that power of 2.

Consequently t=(A+B)/(kL) is integral, and t′=(u+v)/(kL) is integral too by Bu−Av=4kL, gcd(A,kL)=1. Also
   D=(P₀+A u)/(2kL)
is a positive integer. This is immediate at odd primes from f(1)≡−P₀; at 2 use 4|P₀,u if L is odd, and P₀+ρ U≡P₀−U=−2kL(L+1) mod 2^(2+v₂(L)) if L is even. We get
   t u=2(D+L+1),     A t′=2(D+L−1).
If L is odd then 2|t,4|t′. If L is even then 4|t,2|t′, the latter since A is odd. Thus R=t t′/4 is an integer ≥2. Multiplication gives
   L²+D²−2(kR−1)LD=1−(k+1)R.

This is impossible. Put H=kR−1≥5. Among positive integer solutions for fixed R choose one with least sum, written x≤y. Reflection y↦2Hx−y is positive since y(2Hx−y)=x²+(k+1)R−1>0. Hence y≤Hx. On x≤y≤Hx we have 2Hxy−x²−y²≥(2H−2)x²≥2kR−4. But (k+1)R−1<2kR−4 since k≥3, R≥2. Contradiction.

This argument is independent of any prime-counting or unproved sieve hypotheses. The key is positivity for ALL real Y in the quadratic case; the last Vieta descent is needed for the surviving factorization, not just the absence of real roots.


## A separate cyclotomic escape, with exact scope (06:05 IST handoff candidate)

Here is an extra pointwise result at the same shift, NOT a replacement for the all-exponent 3·2^t+1 result above. Let B,m be positive integers, m=2^u n with n odd, Y=B^(2^u), N=12B^m+1, U=Y^n+1, K=(N+11)/4=3U. In particular:
* If B mod11 is not 0,1,−1, m even, and m has an odd prime factor 5 or one ≡2,3 mod5, then there is a split with first denominator K. This includes all m divisible by 6 or 10 under the base condition.
* If 11|N, scale the triple (3,34,1122) for 11; this is a separate elementary exit.
* For 11∤N, use the prime-free divisor menu consisting of 3 and the integer cyclotomic factors Φ_{2d}(Y) for d|n, each usable with exponents 0,1,2. Even if these factors share primes, any resulting product w divides K². Seek w≡8 (I) or w≡−K (II) mod11. I uses Y,Z denominators as above (renaming that denominator Y to avoid confusion with the base). II uses N(K+w)/11 and N(K+K²/w)/11. The two other denominators are distinct: in I their ratio is Nw/K>1, in II equality would give w=K, impossible mod11. They exceed K since N>11.

**Exact list of menu misses when 11∤N**, where y=Y mod11. This is not a claim of failure at shift 11 using arbitrary divisors.
- y=0 or 1;
- y=3 or 4, all prime factors of n ≡1,9 mod10;
- y=5, all prime factors of n ≡1 mod10;
- y=2, all prime factors of n ≡1,3 mod10 with at most one 3 mod10 counted with multiplicity;
- y=8, all prime factors of n ≡1,7 mod10 with at most one 7 mod10 counted with multiplicity.

Proof: for every e|n, L=Y^e+1 divides U, and the menu includes all 3^i L^j (U/L)^k with i,j,k∈{0,1,2}. Modulo 11, here is the complete list of L residues where these 27 products all miss for a given U (immediate by multiplication):
~~~
 U=1        L=1,2,3,4,5,6,9
 U=2        L=1,2
 U=6        L=1,6
 U=3,4,5,9  L=1,3,4,5,9
 U=7,8,10   none
~~~
When y=0 all factors are 1; when y≠0 all L are different from 1. At U=2,6 this forces every L to equal U modulo 11, hence by the factorization of Y^e+1 and induction on divisors, every cyclotomic factor except Y+1 is 1, so the full menu also misses. At U=3,4,5,9 the same induction puts every cyclotomic factor in the subgroup of nonzero squares, so neither target can occur. Thus the table for L is exact even with the full menu. To convert to the claimed list: the nonidentity squares are generated by 3 with powers 3,9,5,4, while nonsquares other than −1 are 2^j for j=1,3,7,9, giving 2,8,7,6. In the square-target-U rows all powers y^e must therefore stay inside {3,4} or inside {2,8}, respectively, since e is odd. In the constant-U rows y^e must equal y for every e. Checking the four exponent classes modulo 10 gives exactly the displayed prime-factor conditions, including the one-occurrence limits since 3²≡7²≡9 mod10. This also proves the first bullet since for even m the base Y is a square modulo 11, and powering by 2 never annihilates the order-5 part.

Checks: 22,000 independent (m≤2000, B mod11) cases compared the 27-product submenus against the factor-pattern list, no discrepancy. Three hard prime values N≡1 mod840 were checked by exact cross-products and a short order certificate. Here L=B²+1; all three use II.
~~~
 B     m   digits   w          q|B and corresponding order witnesses
 280   6     16     L          (2,5,7) : (11,2,2)
 280  10     26     L²         (2,5,7) : (11,5,3)
11690 50    205     3U/L       (2,5,7,167) : (11,2,2,2)
~~~
For each column pair q,g the verified equalities are g^(N−1)≡1 mod N and gcd(g^((N−1)/q)−1,N)=1. Thus every prime divisor of N is 1 modulo B^m>√N, proving primality. No claim of infinitely many prime values, full conjecture, or originality.
