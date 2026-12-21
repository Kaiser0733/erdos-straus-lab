# Many prescribed least nonresidues, and an infinite sparse obstruction

**Status:** candidate method-limit theorem, pending independent review. This extends the single-prime obstruction; it is not a proof or disproof of Erdős–Straus. No priority claim. It uses only the elementary polynomial-shape analysis in *A local barrier even after arbitrary finite refinements*. In particular it does not depend on the asymptotic classification at one prime, the high-derivative estimate or any candidate determinant improvement.

## Result

Let S be a set of distinct odd primes. At every r in S choose a quadratic **nonresidue** c_r modulo r. Call a finite profile bad for the obstruction if for some M coprime to every r in S there is a fixed finite rational-function menu giving positive integer decompositions of 4/z on all sufficiently large primes

    z = c_r mod r for r in S,     z = 1 mod M.

Menus are as in the companion note, with arbitrary choices among their entries. For any 0<η<1/5, put W(S)=Σ_{r in S} r^(−1/5+η). For finite S with W(S)≤1, the fraction of profiles bad for the obstruction is O_η(W(S)). Thus:

* If all primes in S are ≥R and |S|≤R^(1/5−2η), the exceptional fraction is O_η(R^(−η)). One may take S to be any fixed number of arbitrarily large primes, or a growing list as specified.
* For each good obstructing profile, the r in S may be required to be **exactly the first |S| prime quadratic nonresidues at z**, while still making any proposed finite menu fail on an entire reduced subprogression apart from finitely many primes.
* More strongly there exists an infinite sparse S and a compatible choice of residues at every prime power, units everywhere, equal to 1 at the primes outside S and nonsquare at each r in S, such that **no finite menu works on any full progression through this profile**. In particular no fixed finite number of first nonresidues can supply a universal finite menu for each resulting profile.

The last assertion concerns compatible congruences, not the existence of a positive prime taking all the infinitely many indicated values at once. Nor does it preclude an unbounded adaptive search that always terminates on actual integers.

## The elementary shape input

Independently choose, for each r in S, a uniform r-adic unit w_r conditioned on being a nonsquare mod r; outside S use w_ℓ=1. As before, compatible means a fixed polynomial triple X_i(z) over Q that gives the reciprocal-sum identity with positive values for large z and satisfies X_i(w_ℓ) integral at every prime ℓ. A rational menu covering all sufficiently large primes in the progression forces such a triple at every matching profile, by the shrinking CRT sequence and polynomial reduction from the companion note. A z times constant denominator must have integer slope as before (or directly by integrality at every unit coordinate).

All X_i(1)>0, and at each prime outside S they are integral. For an active prime r in S, set K_r=max_i(−v_r(X_i(1)))>0. Only finitely many are active. At least one is active since three positive integral reciprocals cannot sum to 4. Define

    N=∏ r^K_r,      x_i=N X_i(1).

These x_i are a positive integer split of 4/N, determining at most an absolute constant number of ordered polynomial triples by the shape calculation. That calculation was local at r, except for the final single-prime counting and parity checks, which are **not** invoked here. At each active r either:

* full precision: w_r is restricted to ≤2 classes mod r^K_r, or
* half precision: w_r is restricted to one class mod r^ceil(K_r/2) and exactly one evaluation has negative valuation.

Moreover whenever half precision is needed, the **same column of the polynomial triple** has the negative valuation at every such prime. Indeed in rows R and 0 of the companion shape table it is always the second column, in row 2 the first; row 1 has full precision in all its cases. A single polynomial triple has one fixed row and orientation, not different rows at different primes.

Write P and Q for the products of the full- and half-precision prime powers respectively, so N=PQ, gcd(P,Q)=1. Then the weight of the permitted profiles for any one such triple is at most

    6^ω(N) P^(−1) Q^(−1/2) ∏_{r^k || Q, k odd} r^(−1/2).

Indeed there are (r−1)r^(j−1)/2 equally likely nonsquare classes mod r^j; ω(N) is the number of distinct prime divisors. If Q>1 then two of the x_i are divisible by Q, and the third is coprime to Q.

## Two counting estimates

All quantities below have polynomial size in N. For example, on ordering x≤y≤z, x≤3N/4, y≤2Nx, z≤Nxy by the positive residual fractions. We suppress factors O_ε(N^ε) from divisor counts and boundedly many orderings.

**General bound N^(2/3).** For any split of 4/N put A=N/gcd(N,x), x=N X/A, and similarly B,Y and C,Z. Then gcd(A,X)=gcd(B,Y)=gcd(C,Z)=1 and

    4XYZ=A YZ+B XZ+C XY.

At any prime the largest valuation among X,Y,Z occurs at least twice: a strict maximum at X would make A YZ the unique term of smallest valuation. On dividing all three by their gcd D, the remaining factors occur in pairs with equal exponents. Thus X=D a s, Y=D b s, Z=D a b for pairwise coprime a,b,s and

    4D a b s=A b+B a+C s,     4D a s≤3A.

Write f=4Das−A, g=4Dab−C. They are positive, with

    f b=B a+C s,  g s=A b+B a,  f g=4D B a²+AC.

Fixing a,s gives divisor-many choices via f b; D,s via f|AB+4D C s²; and D,a via f g. At least one of as,Ds,Da is O(N^(2/3)). The pattern A,B,C and all factorizations of the chosen product cost divisor factors. This proves the bound.

**Two denominators divisible by Q.** Write the split as

    a, QG b, QG d,     b≤d, gcd(b,d)=1, gcd(a,Q)=1.

For E=4a−N>0, the equation is E G b d=P a(b+d). Since gcd(bd,b+d)=1, L=P a/(bd) is integral. Put h=gcd(E,L). Then h divides P N by E=4a−N and h|Pa; it is coprime to Q since gcd(a,Q)=1 and Q is odd. Hence h|P². Set t=E/h, D=L/h, so G=D s, b+d=t s for an integer s≥1. We obtain

    Z=P²Q/h=4D b d−P t,
    q=4D s b−P>0,      q d=Z s+P b,      q t=Z+4D b²,
    q(4D s d−P)=4D s² Z+P².

If Dbs<P, there are at most P times divisor factors for D,b,s and then d is fixed by qd. Otherwise P t≤2P d/s≤2D b d, giving 2D b d≤Z. The usual 2/5 argument now applies verbatim with these identities. Fixed t gives divisor-many possibilities from Z+Pt, and fixed D,s or b,s or D,b from the three displayed factorizations. If t and Ds both exceed Z^(2/5), then d≥st/2 shows D b s<Z^(3/5). Either D≥Z^(1/5), giving b s≤Z^(2/5), or s>Z^(1/5), giving D b≤Z^(2/5). Recover all original entries by P a=hD b d and G=D s. Thus the total count for the pattern is bounded by

    O_ε(N^ε [(P²Q)^(2/5)+P]).

## Summing and interpreting the obstruction

The two estimates imply the bound O_ε(N^ε P^(4/5) Q^(2/5)) for every pattern, including Q=1. Indeed

    min(P, (P Q)^(2/3)) ≤ P^(2/5) ((P Q)^(2/3))^(3/5) = P^(4/5) Q^(2/5).

Multiply by the profile weight and sum over the choices of P,Q. Up to constants and N^ε, the resulting contributions at each prime r are

    full, K_r=k≥1:   r^(−k/5);
    half, K_r=k≥1:   r^(−k/10−(k mod 2)/2).

The worst local exponent is 1/5 in both rows (half precision is worst at k=2, not k=1). The countable union bound over all N>1 and assignments of its prime powers to P,Q therefore gives

    Prob(some compatible polynomial triple)
      ≤ C_η [∏_{r in S}(1+C'_η r^(−1/5+η))−1] = O_η(W(S))   if W(S)≤1,

using a small enough divisor-loss exponent ε<η/3. This proof also works for an infinite S when the sum converges: any particular polynomial triple has finitely many active primes, so the same countable sum suffices. No induction through an infinite list of formulas is needed.

For finite S, a bad profile of first digits would force compatibility at all lifts, so its fraction is bounded by the same quantity. Conversely, if each lift admits some compatible triple, that triple remains integral on a neighborhood in the product of the r-adic lifts for r in S, by clearing its fixed polynomial denominators. Compactness (or the finitely branching tree of simultaneous lifts) gives finitely many such neighborhoods covering all lifts. Taking M divisible by the parts outside S of their coefficient denominators forces integrality at every other prime, since evaluation at 1 is integral there. These finitely many triples then cover all sufficiently large primes with the prescribed first digits and z=1 mod M, making the profile bad. Thus each non-bad first-digit profile does have a lift with no compatible triple. For infinite S choose the primes so sparse and so large that the displayed bound is <1. There is a choice of all coordinates with no compatible triple.

Finally fix such an incompatible choice of coordinates, a finite list of rational formulas, and a progression specified by any finite congruences matching the choice. Entries working on only finitely many primes may be set aside. Any remaining entry consists of rational-coefficient polynomials satisfying the reciprocal identity, positive for large z, by the proper-fraction argument. It must fail integrality at some coordinate, and that failure persists in a sufficiently small prime-power congruence by clearing coefficient denominators. Intersect those finitely many conditions with the given progression via CRT. The result is a reduced subprogression escaping the whole menu, apart from finitely many possible primes. For finite S one may include z=1 mod 8 and z=1 modulo every odd prime less than max S outside S. Quadratic reciprocity then gives precisely the claimed initial list of nonresidues at each sufficiently large prime in the subprogression.

**Review targets:** the same-column observation at all half-precision primes, divisibility h|P² in the mixed count, the interpolation of the small Dbs range, and the distinction between failure of all menus on a compatible profinite path and failure at any actual prime. The mixed count does not require the prime powers in N to have odd exponents.
