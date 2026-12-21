# Exact local duality behind the finite-menu barrier

**Status:** companion candidate, pending independent review. Not a solution of Erdős–Straus and no novelty claim. This refines the valuation argument in *A local barrier even after arbitrary finite refinements*. It is not needed for the bound in that note.

## Statement

Let r be an odd prime. Fix a unit w in the r-adic integers, and pretend the input is w at r and 1 at every other prime. Explicitly, say that w is **supported** if there is a modulus M=r^a m with gcd(r,m)=1, and a fixed rational-function triple over Q giving positive integer denominators with reciprocal sum 4/z for every sufficiently large prime satisfying

    z = w mod r^a,    z = 1 mod m.

The following gives an exact description of all supported w. Use odd K≥1 and N=r^K. In each line every variable is a positive integer, and both orientations of the two letters u,v or b,c are permitted.

    I.   4D u v=N e+1,   u+v=e s,   gcd(u,v)=gcd(N,D s u v)=1.
         w = −u/v mod r^K.

    II.  4D b c=N+e,     b+c=e s,   gcd(b,c)=gcd(N,D b c)=1.
         w = −b/c mod r^((K+1)/2).

A unit w is supported if and only if it occurs in at least one of these lines. Thus the whole support is an explicit union of residue classes obtained from ordinary primitive splits of 4/r^K. Both channels produce only nonsquares mod r.

**Why this matters.** A *local* polynomial identity at the input (w at r, 1 elsewhere) is controlled by an ordinary *global* integer split on an odd prime power. This is a two-way conversion, not a count or a heuristic. It is not equivalent to having a menu for every prime z=w mod r: extra congruences z=1 away from r are essential in the construction.

## Sign check

Use Jacobi symbols with value 1 at denominator 1. In I put f=4D s u−N>0, so f e=4D u²+1. Then (−D/f)=1. Since f=−N mod 4D and gcd(D,N)=1, reciprocity gives (D/f)=(D/N): for each odd prime dividing D the changed sign in f mod that prime cancels the changed reciprocity sign, and if 2|D use f=−N mod 8. Hence (−D/N)=−1. As K is odd and u/v=4D u² mod N, −u/v is a nonsquare mod r. In particular r does not divide e.

In II put q=4D s b−1 and q'=4D s c−1. Then

    q c=N s+b,   q' b=N s+c,   q q'=4D s² N+1.

Since q=−1 mod 4D, (D/q)=1 and (N/q)=−1. As K is odd and q=3 mod 4, (−q/r)=(r/q)=−1. Thus −b/c=−q mod r is a nonsquare. In particular r does not divide s.

## Constructing a formula

For I take z=−u/v mod N and z=1 mod e. These are compatible since r does not divide e. Put

    B=(z v+u)/(N e).

This is integral, and (4D u v−1)B=z v+u, so 4D u B=z+(u+B)/v. The triple

    (D u B, z D v u, z D v B)

has reciprocal sum 4/z.

For II put h=(K−1)/2, a=r^h s, d=rD, f=q, g=q'. Take z=−q mod r^(h+1) and z=1 mod 4Ds. These are compatible, and z+q is divisible by 4ad. Set

    W=(z+f)/(4ad),    B=gW−a.

We have f g=4a²d+1, so 4d a B=z g+1 and a+B=W g. Hence

    (d W a, d W B, z d a B)

works. B is positive for all sufficiently large z. Both constructions are polynomials and actually work for integers in the stated progressions, not only primes.

## Necessity

Use the companion note's CRT specialisation and complete polynomial shape check. The resulting x_i=N X_i(1) are one of the two normalized types above with odd K.

* In type I there are two nonintegral evaluations, whose ratio is u/v. We must show w is the negative of their ratio in one orientation mod N.
* In type II, two integral evaluations have values D s b and D s c. We must show w is 1 minus four times one of these modulo r^ceil(K/2), by the identities q c=N s+b and q' b=N s+c.

Keep the notation L=z+t, v_r for valuation, and rows R,0,1,2 of that note.

In the all-linear cases, if one constant was present in the two-vanishing shape, the two nonintegral evaluations have ratio t (in some order) and w=−t mod N. In the two-vanishing shape with j=1, the integral evaluation C(1)=(1+t)/4 gives the claimed residue 1−4C(1)=−t. In the one-vanishing all-linear case suppose B=(z+t)/H is the nonintegral one at 1; then J=4−H=4 mod N and w=−t mod N. Thus 1−4C(1)=−t mod N as C(1)=(1+t)/J. Interchange B,C if needed.

For the four remaining rows, when v_r(t)=0, each has only one nonintegral evaluation; the omitted integral evaluation (1+t)/4 gives exactly 1−4(1+t)/4=−t, the required class from the valuation check.

When v_r(t)>0, one has t=0 mod N and d a unit. In R the ratio A(1)/B(1)=d/(1+t)=d mod N and w=−d mod N. Row 0 is impossible. In row 1 the ratio C(1)/A(1)=1/d gives w=−1/d mod N. In row 2 the ratio C(1)/A(1)=1/[d(1+t)] gives w²=−1/d=−C(1)/A(1) mod r, impossible because that negative ratio is a nonsquare by the sign check. These exhaust the shapes.

The support is therefore exact. In particular, a strategy aiming to show that **all** r-adic nonsquares admit a compatible finite local formula at one exceptional prime is equivalent to covering those units by the two displayed families; the companion volume bound rules this out for sufficiently large r.
