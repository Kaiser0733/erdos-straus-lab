# Two exact Euclidean continued-fraction tests, one for each ESA channel

**16 December 2026. Elementary exact characterization.** This covers all solutions of both types at odd primes p>3, unlike the short-HJ test. It is an exact search reduction, **not** a proof that either test always hits. No priority claim. The normalization is the standard Type I/II normalization of [Elsholtz–Tao, §§2.2, 2.6](https://arxiv.org/pdf/1107.1010v6), proved here in a short form. [Lazar](https://arxiv.org/pdf/2003.01237v1) also uses Legendre's continued-fraction criterion on a different fraction and obtains a nonexistence range; [Ventas §2](https://arxiv.org/pdf/2605.04551v3) uses a short ceiling continued-fraction construction. Neither is asserted to be a complete priority search.

Call a solution Type I if exactly one denominator contains p, and Type II if exactly two do. Put δ=4−(p mod 4), the least positive integer which is −p mod 4. A *strict upper convergent* means a regular (floor) continued-fraction convergent strictly greater than the target rational.

## The tests

**I.** Run over candidate integers Y with

    p/4 < Y ≤ p(p+δ)/(2δ),       p does not divide Y.

For each strict upper convergent P/Q of p/(4Y), put

    b=Q−P,     c=4Y P−p Q.

Accept if 0<P<p, b>0, both b and c divide Y, and P≤b. The denominators are

    X=Y P/b,       Y,        Z=p Y P/c.

These are exactly the Type I triples, with Y the larger of the two p-free denominators. Retain the distinct ones if needed.

**II.** Run over candidate integers m with

    1≤m≤(p+δ)/(2δ),      p does not divide q=4m−1.

For each strict upper convergent b/c of p/q put

    a=q b−p c.

Accept if a≤b, a c divides m, and p does not divide D a b with D=m/(a c). The denominators are

    D a b,       p m,       p D b c.

These are exactly the Type II triples, with p m the smaller of the two p-divisible denominators. All tests are exact integer operations; no factoring or evaluating a Legendre symbol is necessary. In each test only O(log p) regular convergents of the displayed rational are needed per candidate (not the sometimes much longer ceiling expansion).

## Legendre's criterion used below

A reduced P/Q on the upper side of a rational ξ with 0<P/Q−ξ<1/(2Q²) is a regular convergent of ξ. One self-contained way to see the needed direction is to take the finite expansion of P/Q of odd index, choosing between the two terminal conventions. Its previous convergent U/V is below it, with 0<V≤Q and Q U−P V=−1. Extending that prefix with a real complete quotient s>1 gives (P s+U)/(Q s+V), covering the open interval between the mediant and P/Q. The mediant has distance 1/(Q(Q+V))≥1/(2Q²) from P/Q. The strict inequality puts ξ in this interval, so its ordinary expansion has the given prefix. For an integer P/Q=P use [P−1;1], with V=Q=1. This proves the special criterion without needing an irrational target.

A strict upper regular convergent also occurs among the negative/ceiling convergents. If the regular expansion is [a0;a1,a2,…], ceiling division produces [a0+1, then a1−1 twos, then a2+2, then a3−1 twos, …], up to the appropriate final truncation. To verify the blocks, the first ceiling step of a0+1/(a1+1/η) leaves 1+1/(a1−1+1/η); a step at each 2 decrements the integer inside the denominator by one, until the next complete quotient η+1. Truncating after an odd regular digit corresponds to ending this block. Thus the tests may be seen as canonical ceiling-CF partitions, but the regular version is faster.

## Proof of test I

Write the p-divisible denominator as p Z0, the other denominators as X≤Y with p not dividing XY. Clearing denominators gives 4 X Y Z0=p Z0(X+Y)+XY. Put X=g a,Y=g b, gcd(a,b)=1, a≤b. Because p does not divide a or b, reduction modulo each shows a b | Z0; write Z0=D a b. The equation is

    g(4D a b−1)=p D(a+b).

Thus D|g; write g=D c. We have

    X=D a c,      Y=D b c,      Z=p D a b,
    4D a b c=p(a+b)+c.

The p-scaled denominator is largest: its ratio to Y is p a/c=a(4Dab−1)/(a+b)≥2D a²−a/(2b)≥3/2. Since X≥(p+δ)/4, the residual of its reciprocal is at least 4δ/[p(p+δ)]; it is at most 2/Y, giving the stated upper bound on Y.

With q=4Y, take P=a,Q=a+b. Then

    P/Q−p/q = c/(q Q)>0,
    2c Q < 4D b c=q.

The second inequality is from a≤b,D≥1, except equality possible at a=b=D=1; that would give 3c=2p, impossible for p>3. The fraction a/(a+b) is reduced. Thus Legendre finds this strict upper convergent. Its determinants b=Q−P and c=q P−pQ both divide Y, and the test reconstructs the denominators.

Conversely c=(4Y−p)P−p b, so

    (b/(Y P))+(c/(p Y P)) = (4Y−p)/(pY).

The divisibilities make 1/X and 1/Z exactly these two terms. (0<P<p) and p not dividing Y ensure p does not divide X. The resulting split is Type I. With p=1 mod 4 the two p-free denominators cannot coincide: equality would give a=b=1 and (4D−1)c=2p, forcing 4D−1=p and contradicting p=1 mod4.

## Proof of test II

Write X p-free, and the other denominators pY,pZ with Y≤Z. The reciprocal equation yields 4XYZ=p YZ+X(Y+Z). Put Y=g a,Z=g b, gcd(a,b)=1. Reduction shows ab|X; write X=D a b, so gcd(Dab,p)=1. The equation becomes

    g(4D a b−p)=D(a+b).

Thus D|g; write g=D c. We have

    c(4D a b−p)=a+b,
    X=D a b,   m=D a c,   pY=p m,   pZ=p D b c.

In particular gcd(b,c)=1. Put e=4D a b−p; it is positive and e≥δ. The chosen m satisfies

    m=(p+e)(a+b)/(4 b e) ≤ (p+δ)/(2δ).

With q=4m−1 the equation gives (q b-p c=a), so q is prime to p. Moreover b/c>p/q and its excess is a/(q c), with 2 a c<4Dac−1=q. Legendre therefore gives the claimed strict upper convergent. Conversely the determinant equation is (4D a b c=p c+a+b), which directly verifies the sum; the p-free check ensures Type II.

## What remains and how to reproduce

For a prime >3 every three-term representation is of one of these types: at least one denominator contains p by the cleared equation, while all three divisible by p would give (4le3) after scaling. These tests therefore reduce the conjecture to existence of **at least one upper convergent satisfying the divisibilities**, not to a subgroup or sign claim. A Type I construction using its larger p-free denominator has an exact three-block expansion of the ceiling series; Type II instead attaches to q one less than four times the smaller p-divisible denominator after dividing that denominator by p.

`esa-exact-cf-check.py` independently enumerates splits by the elementary two-fraction factorization and cross-checks 5,071 Type I and 1,991 Type II splits at primes through 1,000. It also exhausts both convergent candidate ranges through prime 101, checks exact equality of the sets in both directions, and checks that all relevant strict upper regular convergents occur in the ceiling expansion. This is not an asymptotic runtime improvement over the factorization-based algorithms of Elsholtz–Tao; the value here is completeness and a factor-free alternative structure.

## Comparisons and a simple thin-channel obstruction

For Type II the modulus q=4m−1 is the conventional witness modulus. In the above variables, q b=p c+a and a+b=e c imply

    p = q e − 4D a²,    a | m,    D a | m.

This is a special normalization of [Chamberland, *Integers* 26 (2026), A42, Theorem 1](https://math.colgate.edu/~integers/aa42/aa42.pdf), which characterizes Type II by p=q r−4 s1 s2 with s1,s2 dividing (q+1)/4, and of [Dahan, arXiv:2608.24035v2, Thm. 3.9](https://arxiv.org/pdf/2608.24035v2). The added observation in this note is that the relevant rational b/c is necessarily a regular convergent, not a claim to introduce the witness modulus or to improve Dahan's factor-free batch estimates.

In a normalized Type II solution gcd(a,c)=1, since c divides a+b and gcd(a,b)=1. Thus if the smaller p-divisible denominator pm has m a prime power, then a=1 or c=1, restricting it to a short ordinary channel. Prime-power m is not sufficient: the exact Type II list at p=2521 has m=12,22,28 only (the bound is 420). The checker can reproduce this small example. This is a limitation of a thin search, not of Type II itself.
