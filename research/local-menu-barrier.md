# A local barrier even after arbitrary finite refinements

**Status.** Candidate method-limit theorem pending independent review. Elementary proof draft for a limitation of one proof strategy. Not a proof or counterexample to Erdős–Straus. No priority claim. The usual square-class obstruction and classification of polynomial congruences are discussed in Elsholtz–Tao, *Counting the number of solutions to the Erdős–Straus equation*, [§§1, 10](https://arxiv.org/pdf/1107.1010), [journal DOI](https://doi.org/10.1017/S1446788712000468). We give the argument directly, including the counting needed, without invoking their classification.

## Claim and scope

A **finite menu** is a fixed finite list of triples of rational functions over Q in the input z. At each prime p one may select any entry giving three positive integer denominators and reciprocal sum 4/p. The selection rule need not be defined by congruences. This includes any finite family of congruence refinements of c mod r with arbitrary fixed moduli, since a rational formula in (p−b)/m for a fixed subprogression b mod m is a rational function in p. Coefficients are rational, with no integrality requirement except at the primes where the entry is used, where poles are disallowed and all three values must be positive integers. Distinctness is not required, so an obstruction here also obstructs menus requiring distinct denominators.

For an odd prime r let H(r) be the set of nonzero classes c mod r for which some finite menu covers all sufficiently large primes p = c mod r. The menu can depend on both r and c. Then

    |H(r)| <<_ε r^(3/5+ε).

In particular for almost every **quadratic nonresidue** class mod a large prime r, no such menu works, even allowing arbitrary finite congruence refinements, arbitrary branch choices and arbitrary fixed rational functions. The same obstruction persists if one restricts p to 1 mod M for any fixed M coprime to r. Thus it also applies to a strategy that first finds the least prime quadratic nonresidue r at p and then uses a fixed finite menu for that r: take M divisible by 8 and every odd prime below r and use reciprocity.

Interpretation: primes in each of the obstructed classes can force escape from *any given* finite formula list. This does not rule out searching for parameters adaptively on p, nor does it say any particular prime lacks a split.

## Why evaluate at 1?

For each nonzero class c choose any compatible sequence w of lifts to units mod r^j, j≥1. Equivalently w is an r-adic unit with w = c mod r. We use v for the r-adic valuation, normalized by v(r)=1. Only congruences and the rules v(ab)=v(a)+v(b), v(a+b)≥min(v(a),v(b)) with equality at unequal valuations are needed.

By CRT and Dirichlet, take a strictly increasing sequence of primes p_j such that

    p_j = w mod r^j,   p_j = 1 mod j!/r^v(j!).

One may add p_j = 1 mod M above. If c belongs to H(r) or to the analogous set with the M restriction, one menu triple works on an infinite subsequence. Each rational function in it is a polynomial: divide it into a polynomial and proper fraction, clear the bounded denominator of the polynomial, and use that the proper part tends to zero and the value is integral infinitely often. Thus the proper part vanishes identically. The reciprocal-sum identity is an identity of rational functions. Write the three polynomials X_i(z).

For every prime other than r, X_i(1) is integral there: the inputs tend to 1 at that prime. Also X_i(w) is integral at r. These assertions follow by clearing the fixed coefficient denominators before taking congruences. We show below that all X_i(1) are positive. Then some X_i(1) must have negative r-valuation since three reciprocals of positive integers cannot sum to 4. Put

    K = max_i (−v(X_i(1))) ≥ 1,    N=r^K,    x_i=N X_i(1).

The x_i are positive integers with 4/N = Σ 1/x_i. We will use the following precise facts.

1. The x_i have either exactly one or exactly two entries divisible by N, the remaining entries being prime to r. Call these types I and II respectively.
2. An ordered evaluation triple X_i(1) determines at most an absolute constant number of polynomial triples.
3. For each such polynomial triple the possible w occupy at most two residue classes mod r^K (**full precision**), or at most one residue class mod r^ceil(K/2) (**half precision**). Half precision is needed only for type II.

## Classification check

Each X_i grows at least linearly as z→+∞ by positivity and the identity. At least one X_i vanishes at 0. A denominator of the form z times a constant has positive integer slope, by integrality on infinitely many distinct primes. All three cannot vanish at zero: after multiplying the identity by z, the limit at infinity would be at most 3. We may permute the three entries. When testing r-integrality or recording valuations at 1, the factors z can be omitted because w is a unit.

**Two vanish.** Write X=(z A,z B,C), with C(0)≠0. Thus 4=1/A+1/B+z/C. A and B cannot both be constant: otherwise C would be proportional to z. Taking limits gives C=(z+t)/H, where H=4 less the reciprocal of the one constant if present, and H=4 otherwise. In either case t>0, because the remaining reciprocal sum is Ht/(z+t).

* If A is constant, B=(z+t)/(Ht). All linear or constant. Here H is recovered from A(1), and t from C(1). If v(t)≠0 then v(1+t)=v(w+t), so all three evaluations would be integral. If v(t)=0 then B(1),C(1) have equal valuation.
* Otherwise (4t A−z−t)(4t B−z−t)=(z+t)^2. Both factors have positive leading coefficient by the reciprocal equation for large z. They are d(z+t)^j and (z+t)^(2−j)/d with d>0. Exchanging A and B permits j=0 or 1. Here t=4C(1)−1, and d is determined by A(1) and j. All evaluations are positive. Since C(w) is integral, t is r-integral.
* For j=1 we have A=(1+d)(z+t)/(4t), B=(1+1/d)(z+t)/(4t). When v(t)>0, integrality at w would give integrality at 1. When v(t)=0, at most one of A(1),B(1) is nonintegral. These are again linear.
* For j=0 put L=z+t. Then A=(L+d)/(4t), B=L(L+d)/(4td). Treat this as row R below.

**One vanishes.** Write X=(z A,B,C), with B(0)C(0)≠0. From 4=1/A+z/B+z/C we get A(0)=1/4, so A is nonconstant by the integer-slope test. At least one B,C is linear; say B=(z+t)/H.

* If C=(z+s)/J is linear too, H+J=4 and (z+t)(z+s)/A=(Ht+Js)z+4st. If Ht+Js=0 then st<0, impossible for positive leading coefficient of A. Otherwise divisibility and t,s≠0 force t=s by evaluation at −t and −s. Hence A=(z+t)/(4t), t>0, determined by A(1). Then B(1),C(1) recover H,J. If v(t)≠0 all evaluations would be integral as above. For v(t)=0, A(1) is integral and at most one of B(1),C(1) is nonintegral since H+J=4 is a unit.
* If C is nonlinear then H=4, t>0 from 1/A+z/C=4t/(z+t), and t is r-integral since B(w) is. Put L=z+t. Then (4t A−L)(4t C−zL)=zL^2. The first factor vanishes at 0; both factors have positive leading coefficient. They are d z L^j and L^(2−j)/d with d>0, j=0,1,2. Again t=4B(1)−1 and d is determined by A(1) and j. All evaluations are positive.

In every linear/constant case above a linear form F with v(F(1))=−K necessarily has slope of valuation ≤−K (subtract F(w)). Thus integrality at w determines at most one class mod r^K. All nonintegral entries mentioned in those cases had the same negative valuation.

The four remaining rows are shown with their common factor 1/(4t) removed, and omitting the third polynomial L/4, which is integral at both 1,w. In R these are A,B; in the other rows A,C.

    R:    L+d                L(L+d)/d
    0:    L+d z              L(L+d z)/d
    1:    L(1+d z)           L(z+1/d)
    2:    L(1+d z L)         z L+1/d

If h=v(t)>0 then L is a unit at 1,w. Integrality at w forces d a unit in all four rows. In R both evaluations have the same valuation and w+t+d=0 mod r^h. Row 0 is impossible: w+t+d w=0 mod r^h forces 1+d=0 mod r^h so both evaluations at 1 are integral. In row 1 the two valuations at 1 are equal and 1+d w=0 mod r^h. In row 2 the two valuations at 1 are equal and w(w+t)+1/d=0 mod r^h. The latter has at most two roots: mod r there are at most two, and the derivative 2w+t is a unit, giving unique lifting digit by digit. In these cases K≤h, giving full precision.

If v(t)=0 then in R and 0 the first column at w forces v(d)≥0. Only the second evaluation can be nonintegral. In both rows its expression is L^2/d plus an integral term, so 2v(w+t)≥v(d)≥K. In row 1, v(d)=0 is impossible, and otherwise only one evaluation can be nonintegral, with v(w+t)≥|v(d)|≥K. In row 2 the second column forces v(d)≤0. Only the first evaluation can be nonintegral; it is L+d z L^2, hence 2v(w+t)≥−v(d)≥K. Thus the half-precision cases have just one nonintegral evaluation, i.e. type II.

This proves facts 1–3, including bounded multiplicity and positivity. Note that the polynomial shape (one or two entries vanishing at zero) need not match the type of the evaluated split.

## Counting the relevant splits and excluding even K

For completeness these are elementary divisor bounds of the same exponents as Elsholtz–Tao, Proposition 1.7, but we need them for N=r^K with the exact coprimalities above. We write O_ε(N^ε) for divisor factors, allowing a different ε after a fixed number of such factors. Each positive integer of size N^O(1) has O_ε(N^ε) divisors, and the number of positive pairs with product ≤X is O(X log(2X)).

**Type I.** Write the three denominators as G u,G v,N w with u≤v coprime and gcd(N,Guv)=1. Then

    (4w−1)Guv=Nw(u+v).

Hence 4w−1=N e, uv|w, and with w=Duv we have eG=D(u+v). Since gcd(e,D)=1 write G=D s, u+v=e s. Put f=4Dsu−N. Thus

    4Duv=N e+1,    f e=4D u²+1,    f v=N u+s.

In particular f>0, and 4Dsu=(N+1/e)(1+u/v)≤2(N+1). Either e alone or f alone gives O_ε(N^ε) choices: factor N e+1=4Duv or N+f=4Dsu, respectively. Also D,s give that many, since f divides N²+4D s² by reducing 4D s²(4D u²+1) modulo f. Similarly u,s give that many by f v=N u+s. If D≥N^(2/5), then us≤N^(3/5). Otherwise

    (D s)^2 e f = (D s)^2 (4D u²+1) << D (D s u)^2 << N^(12/5),

so one of Ds,e,f is O(N^(3/5)). This proves O_ε(N^(3/5+ε)) possibilities.

If K is even, then N is an odd square, f=3 mod 4, and (−D/f)=1 by f e=4D u²+1 (Jacobi symbol). But (D/f)=1: for every odd prime ℓ|D, f=−N mod ℓ, gcd(N,D)=1, and quadratic reciprocity gives (ℓ/f)=1. If 2|D then f=7 mod 8, so (2/f)=1 too. This contradicts (−1/f)=−1.

**Type II.** Write the denominators as a,N G b,N G c with gcd(N,a)=gcd(b,c)=1, b≤c. Then e=4a−N>0 and eGbc=a(b+c). Since gcd(e,a)=1, s=(b+c)/e is integral. As s is coprime to bc, G=D s and a=D b c. Thus

    4D b c=N+e,    b+c=s e,   (4D s b−1)c=N s+b,
    (4D s b−1)(4D s c−1)=4D s² N+1.

Here 2D b c≤N since e≤b+c≤2bc. For fixed e or a fixed pair D,s the first or last identity gives O_ε(N^ε) choices. Likewise fixed b,s by the third identity, and fixed D,b since 4Dsb−1 divides N+4Db² (multiply the third identity by 4Db). If e or Ds is ≤N^(2/5), this suffices. Otherwise c≥s e/2, so D b s≤N/e<N^(3/5). When D≥N^(1/5) we have b s<N^(2/5); when D<N^(1/5) we have s>N^(1/5), giving D b<N^(2/5). This proves O_ε(N^(2/5+ε)) possibilities.

If K is even then with q=4D s b−1 we get (−D/q)=1 by q|4D s² N+1 and N a square. But q=−1 mod 4Ds gives (D/q)=1 by the same reciprocity calculation, contradicting q=3 mod 4.

## Finishing by counting lifts

Give a single class mod r^j weight r^(−j), i.e. its proportion of all compatible r-adic strings. This is ordinary digit counting, or the normalized additive Haar measure on the r-adic integers. For every c in H(r), the entire cylinder of its lifts is covered by the admissible polynomial triples above. They form a countable collection (coefficients rational); countable subadditivity suffices. Only odd K are possible. Permuting entries costs at most an absolute factor. Therefore for small fixed η>0

    |H(r)|/r
      <<_η  Σ_{K≥1 odd} [ r^((3/5+η)K−K) + r^((2/5+η)K−(K+1)/2) ]
      <<_η  r^(−2/5+η).

The two series are geometric for η<1/10. This proves the claim. In fact, except for O_ε(r^(1/5+ε)) residues, higher powers K≥3 cannot cover all lifts without at least one K=1 entry: their total weight is O_ε(r^(−4/5+ε)). A stronger independently checked counting bound for the K=1 type I split would transfer directly here. For example, a 1/2+ε exponent there would sharpen the main bound to r^(1/2+ε); this observation is conditional on that separate estimate and is not needed here.

There is no claim that a single prime escapes every conceivable finite menu: a menu may always be designed after seeing a solved prime. The order of quantifiers is that **for each obstructed class, every fixed finite menu misses infinitely many primes in that class**. A method which chooses new arithmetical parameters from p with no fixed finite bound on its possible formulas is not addressed.
