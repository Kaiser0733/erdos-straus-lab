# Exact local obstruction for all finite rational short-HJ formulas

**16 December 2026. Elementary theorem, internal finite checks.** This strengthens `short-hj-local-duality.md` from fixed witness moduli to any finite rational menu producing an inert **short continued-fraction denominator**. It does not classify rational Egyptian-fraction triples which do not come from the short HJ test, and it does not rule out choosing q by factoring, by computation, or by an algebraic/adaptive formula.

## Theorem

Fix an odd prime r and a nonzero class c mod r. Say c is supported if there exist 8|M with gcd(M,r)=1 and finitely many rational functions q_i(p) over Q such that every sufficiently large prime p with p=c mod r and p=1 mod M has some q=q_i(p) that is an integer unit 1<q<p, has Legendre sign −1 at p, and ceiling continued fraction p/q of length at most three.

Then c is supported if and only if it is a **nonsquare** and it occurs in

    r=e A u−e−u,   Q=e A−1,
    e,A,u≥1, gcd(A,r)=1,
    c=−Q or −Q^(−1) mod r.                               (1)

Unlike the fixed-modulus note there is **no condition 4|A or 4|Q**. Example r=17 adds c=10 and c=12: the triple (e,A,u)=(4,2,3) gives Q=7, Q'=5, QQ'=35. For c=10 choose fixed first-layer digits x=7,y=5 and p=34z−7. If p=1 mod 8 then z is divisible by 4; the word is genuinely short and negative at p. The function q=34 is constant, but the underlying ordinary/mixed witness-row modulus can vary with p. This is why the two scopes should not be conflated.

## 1. Rational formulas reduce to fixed-tuple linear templates

A rational function over Q taking integer values on an unbounded set of integers is a polynomial: divide off the polynomial part, whose fractional parts lie in a finite-denominator lattice. A proper remainder tends to zero, so at sufficiently large integer inputs an integer value would force the proper remainder to vanish; unless it is identically zero this happens only finitely often. Hence a rational q as above is affine, since 1<q<p bounds its growth on an unbounded set.

Run at most three steps of ceiling division on the affine pair p,q. On finitely many residue refinements the digits and remainders are affine for all sufficiently large eligible p. Indeed, if the divisor affine form is nonconstant and positive, the ratio tends to a constant and is eventually on one fixed side of that constant (or equal), making the ceiling constant. If the divisor is a positive constant, the ceiling of an affine rational function is affine on finitely many residue classes. Stop where the remainder is zero; a nonzero affine remainder can vanish at no more than one input.

Since the unit q reduces p/q, a length-three word has p=xyz−x−z with x,y,z≥2. If two affine digits were nonconstant, their product's degree could not cancel against x or z, because their leading coefficients are positive and the other digit is at least 2. Thus exactly one digit is nonconstant, and its degree is one. Similarly a length-two word p=xy−1 has only one nonconstant digit. We may enlarge the original finite menu to all the resulting fixed-two-digit linear templates, disregarding their extra refinement conditions. Length one cannot have negative sign.

## 2. Local classification of each linear template

Impose p=1 at all primes away from r that divide its **fixed input modulus** (and p=1 mod 8). Split that modulus into N=r^a and its prime-to-r factor. A candidate sign is negative only with odd a and nonsquare c, in all cases below.

**Variable endpoint.** By reversing the word (which inverts the denominator modulo p) assume x,y fixed, z varying, p=z(xy−1)−x. Its fixed denominator is xy−1=N A. p=1 mod A forces x=A u−1. Since xy=1 modA, y=A e−1. Expanding xy=N A+1 gives N=e A u−e−u. Then w=p modN=−x=−y^(-1) modN because xy=1 modN. Reciprocity on the fixed denominator gives sign (w/N); the odd part away from r and the factor 2 both contribute +1. This yields (1) with N in place of r. Conversely any such dual triple at odd a with w=−Q or −1/Q and c nonsquare gives this template, switching x,y as needed. If x or y equals 1, then p+1=(y−1)z or (x−1)(z−1), respectively, so the fixed factor N A itself gives a length-two hit.

**Variable middle digit.** Fixed endpoints x,z are coprime, since their gcd divides p, and a nontrivial gcd allows no unbounded family of prime p. By swapping endpoints assume x=N A and gcd(z,r)=1, with all the r-power in x. From p=xyz−x−z and p=1 mod A z we get z+1=A e and x+1=z Q'. Then Q'+1=A u, and x=z Q'−1 gives the same dual equation N=e A u−e−u with Q=z, Q'=u A−1. Here w=−z=−Q modN. The denominator sign is the sign of xz, because (xy−1)z=x+p. All factors away from r have sign +1, so the sign again equals (w/N). Conversely, a dual triple gives fixed x=N A,z=Q, and 1+x+z=A z u. Thus p=1 mod A z and p=−z modN ensure y=(p+x+z)/(xz) integral; the sign argument gives a hit. Again a unit endpoint z=1 reduces to the length-two case since p+1=x(y−1).

**Length two.** The fixed digit divides p+1, and the two digits have equal signs since their product is p+1. If negative under the away condition, its r-part has odd exponent and w=−1. This is included in the dual form by e=2,A=1,u=N+2, hence Q=1.

These derivations also show no template with a=0 can have negative sign on its away progression. Reversing or changing the inverse orientation does not affect the sign.

## 3. From individual powers to exact finite coverage

Apply the very same fibre count (2) in `short-hj-local-duality.md`; that bound already ignored all parity restrictions on A,Q. At r≥23 the combined relative mass of all odd a≥3 is below 0.93 in each first fibre. At r≥11 its tail a≥5 is below 1/3, and the unrestricted exact census at level three gives maximum counts 7,8,8,6 per fibre at r=11,13,17,19 respectively, adding at most 8/121. At r=3,5,7 all nonsquare base fibres are covered. The companion stdlib script `short-hj-rational-local-check.py` verifies these finite cases and the explicit rational bounds.

Thus if no base triple (1) exists, every finite set of higher-level branches misses a lift mod a finite r^J. Take p=1 also modulo all its away parts, enlarged from the originally proposed M. CRT and Dirichlet then give arbitrarily large primes in the missed reduced progression; none of the finitely many formulas can supply a short negative denominator. If (1) exists, the single reconstructed template in §2, together with the finitely many fixed away conditions, suffices.

For example the exact r=11 covered list is still {7,8,10}: c=2 or 6 cannot be handled by any finite rational menu of short denominators, even allowing arbitrary finite refinement away from 11. This tells us why an adaptive choice, beyond static formulas, is needed if the short test really is universal on primes.
