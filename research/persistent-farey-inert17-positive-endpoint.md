# Positive-endpoint obstruction for fixed root templates of local prime-power witnesses

16 December 2026. Elementary exact limitation on **auxiliary primitive split templates**, not a proof that an input lacks an Egyptian-fraction split. This uses no conjecture or computation. The link to profinite support is the two-channel criterion in the companion local-duality note; the algebraic statement below stands without that criterion.

## Claim

Let r be an odd prime, d a positive integer, K₀ a nonnegative integer, and N=r^(K₀+d j), with j ranging through nonnegative integers for which K=K₀+d j is positive and odd. Write X=r^j, so N(X)=r^K₀ X^d. Fix one list of five rational functions with rational coefficients, evaluated at X, in one of the two shapes

    I:  4Duv = N e + 1,     u+v = e s;
    II: 4Dbc = N + e,       b+c = e s.

Suppose the selected functions take positive integer values and satisfy their displayed equations on infinitely many such j. Then every parameter is actually a rational-coefficient polynomial, strictly positive at every positive real X, and has a strictly positive value at X=0.

Consequently, if the chosen list also satisfies the usual local-unit conditions and has one fixed r-adic target w through the corresponding congruence on infinitely many of those j,

    I:  w ≡ −u/v mod r^K;
    II: w ≡ −b/c mod r^((K+1)/2),

then w must be a **negative rational number**. In particular no such list can meet the same positive rational target (e.g. w=5 or 7 at r=17) at unbounded levels. This conclusion allows either orientation and any finite menu of such lists, with differing fixed d and K₀: pass to one list and one orientation used infinitely often. Thus taking any fixed roots of a prime power does not remove this particular obstruction.

## Proof

At an unbounded sequence of integer X, a rational function over Q with integer values is a polynomial. In detail, polynomial division writes it as Q(X)+R(X) where Q is a polynomial over Q and R is either zero or a nonzero proper rational function. Pick a positive common coefficient denominator H of Q. For sufficiently large integer X away from the finitely many zeros and poles of R, a nonzero R satisfies 0<|R(X)|<1/H. This cannot correct an element of (1/H)Z to an integer. Thus R=0. This applies to all five parameters. Each has positive leading coefficient since it is positive at arbitrarily large X, and the two polynomial equations hold identically.

We use the sign of the equations before taking X to zero. If any of the five nonzero polynomials had a positive real root, choose the largest positive root among all five. At that X, all their values are nonnegative: each polynomial is positive to the right, and polynomials are continuous. Since N(X)>0, Shape I forces D,u,v>0 from its first identity and then e,s>0 from its second. Shape II forces D,b,c>0 from its first identity and then e,s>0 from its second. In either case no parameter can vanish there, a contradiction. It follows that all parameters are positive on (0,∞) and nonnegative at zero.

For I, substituting zero gives 4D(0)u(0)v(0)=1; hence all three endpoint values are positive. The second identity then forces e(0),s(0)>0. For II, on X>0 use
     
    1/b + 1/c = (b+c)/(bc) = s e/(bc) < 4Ds.

The right side remains bounded near zero, so neither positive b nor positive c can approach zero. Thus b(0),c(0)>0, their sum then forces e(0),s(0)>0, and 4D(0)b(0)c(0)=e(0) forces D(0)>0.

Finally X=r^j tends to zero in Q_r. The ratios on the right in the congruences converge to −u(0)/v(0) or −b(0)/c(0), whose denominators are nonzero. The congruences make the same sequence converge to w, because the exponents tend to infinity. By uniqueness of the r-adic limit w equals that negative rational endpoint ratio.

## A finite diagnostic for a proposed list

For a specified rational w, a surviving list must have u(0)+w v(0)=0 (I) or b(0)+w c(0)=0 (II). If this fails, take F(X) to be the corresponding numerator, H the minimum r-adic valuation of its nonzero nonconstant coefficients, and d₀=v_r(F(0)). For j+H>d₀ we have v_r(F(r^j))=d₀. For a constant F, this equality is immediate for every j. Under the local-unit assumptions on v or c, a congruence exponent exceeding d₀ is therefore impossible. This gives a bound once a particular list is provided, not a bound over all possible lists.

## Scope and continuation

The local-duality classification permits even a single ad hoc positive-integer certificate at one finite odd level. This obstruction does **not** rule out such certificates for w=5 or w=7, nor adaptive/dynamic-degree constructions, and is not a theorem about all inert-at-17 inputs. In contrast to the finite-menu theorem for the original input variable, the templates restricted here generate normalized witnesses on the **auxiliary** integer N=r^K. The new feature is that the roots included in the input variable can have denominators of any one fixed order; no degree bound is needed in the positive-real argument. It is still open whether changing the rational template with K, or finding a finite special witness, covers these profiles.
