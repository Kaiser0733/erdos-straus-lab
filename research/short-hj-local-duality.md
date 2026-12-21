# Local duality for short continued-fraction markers, at every odd prime

**16 December 2026. Elementary method-limit result.** This treats only the two ordinary rows and the mixed row of `short-hj.md`; it is not the classification for all rational-function Egyptian-fraction menus. The latter is a separate, broader question in `local-duality.md`, `local-high-level.md`, and the Farey companion. Compare the general covering congruences of [Elsholtz–Tao, Prop. 1.9](https://arxiv.org/pdf/1107.1010v6). No claim of novelty or resolution of the conjecture.

## Exact statement

Fix an odd prime r. The visible input class is a unit c modulo r. Say this class is *covered* if for some M coprime to r, 8|M, a finite menu of **fixed** ordinary or mixed short-witness rows works at every sufficiently large prime p with p=c mod r and p=1 mod M. The menu consists of the following:

* Ordinary: R=4h−1, d|h, and R|p+d or R|pd+1.
* Mixed: R=4h, f|R+1, f=3 mod 4, and R|p+f.

Then for **every** odd r, c is covered exactly if it occurs as

    c = −Q or −Q^(−1) mod r,
    r = e A u − e − u,       Q=e A−1,
    e,A,u positive, gcd(A,r)=1, and [4|Q or 4|A].              (1)

Both choices of inverse orientation are allowed. Examples of the complete covered lists:

| r | Covered c |
|---|---|
|3|2|
|5|2, 3|
|7|3, 5, 6|
|11|7, 8, 10|
|13|5, 6, 8, 11|
|17|11, 14|
|19|8, 12, 14, 15, 18|

In particular r=11, c=2 or 6 does not admit a finite short-witness menu even after adding arbitrary finitely many moduli coprime to 11 to the congruence p=1. Since these c are nonsquares, imposing p=1 mod 840 makes the least nonresidue at p equal to 11. This does **not** assert that any one of these primes fails the complete short test. The good modulus can grow with p.

## 1. Duality at an individual r-adic level

For a proposed row write R=N A with N=r^a, gcd(A,r)=1. Pretend the input is 1 at every prime other than r: hence p=1 mod A. For a real finite menu this additional requirement is imposed by increasing M at the end. Write w=p mod N.

**Ordinary.** The row forces A|d+1 in either orientation. Write d=A u−1 and Q=(R+1)/d. Then Q is divisible by 4, and

    A(Q u−N)=Q+1.
    e=Q u−N=(Q+1)/A>0.
    N=e A u−e−u,      Q=e A−1.

Also Qd=R+1, so w=−Q or −Q^(-1) mod N. Conversely a triple of this form with 4|Q reconstructs d=A u−1>0 and R=N A=Qd−1, an ordinary row. And R=−1 mod 4d gives (d/R)=1 by reciprocity (including 2 if needed), while (−1/R)=−1. Thus (w/N)=−1 since p=1 mod A; in particular a is odd and nonzero, and c is a nonsquare.

**Mixed.** Write fg=N A+1. Here A includes the factor 4 and f=−1 mod A. Then g=−1 mod A as well. Put f=A u−1, Q=g, e=Q u−N=(Q+1)/A>0. We get the same displayed dual form with 4|A, and both w=−Q or −Q^(-1) by switching f,g. Conversely this triple reconstructs both orientations of the mixed row: Q,T=A u−1 are 3 mod 4 and QT=R+1. For the sign, N=Q u−e, Q=3 mod 4 and Q=−1 mod 4e give

    (−Q/N) = (N/Q) = (−e/Q) = −1.

The last step uses (e/Q)=1: each odd prime l|e contributes (l/Q)=(−1/l)^2=1, and if 2|e then Q=7 mod 8. The inverse orientation has the same sign. Thus here too a is positive odd and c is a nonsquare. These arguments with N=1 simply rule out an all-away row. Every dual triple satisfies QQ'=N A+1 with Q'=u A−1, and both A and the two endpoints e,u are units modulo r (since w≠1 modulo r).

This proves (1) at level one and the exact description of the supporting residue cylinders at every higher level.

## 2. High levels cannot fill a missing first fibre

Fix c at r. Inside the cylinder w=c mod r, each residue class at level a has relative probability r^(1−a). Let D_c(N) count the *distinct* supported residues w mod N reducing to c. Set L=floor((2N)^(1/3)). Every positive dual triple has a digit ≤L: if all digits are at least 2, e A u≤2N; the digit 1 is included otherwise.

Set eta=−c mod r. If a small endpoint t is first, factor N+t=(t A−1)u=Q u. If it is last, reverse the endpoints; Q changes to its inverse modulo N, so both orientations are already represented by the two cases Q=eta or eta^(-1) mod r. Count them separately even if they coincide. For the smaller factor, Q or u, we have respectively

    Q=−1 mod t,   Q=eta^(±1) mod r;
    u=−N mod t,   u=t/eta^(±1) mod r.

The second line uses Qu=N+t. Because t is a unit modulo r these are progressions of step r t. Count only the necessary congruences, not primality. Each choice yields at most one completed factorization and at most one w for the chosen sign branch.

If the small middle digit is t=A, factor N t+1=(t e−1)(t u−1). Both factors are −1 mod t. Counting the smaller one up to sqrt(Nt+1), in the two eta classes as above, covers both orientations. Consequently

    D_c(N) ≤ (4/r) Σ_{t≤L} sqrt(N+t)/t
            +(2/r) Σ_{t≤L} sqrt(Nt+1)/t + 6L
           ≤ 4 sqrt(2) sqrt(N) (1+log L)/r
             +4 sqrt(2) sqrt(N L)/r +6L.

No hidden divisor estimates are needed. For odd a≥3 the relative mass is therefore at most

    4 sqrt(2) r^(−a/2) [1+log(2)/3+a log(r)/3]
    +4·2^(2/3) r^(−a/3)
    +6·2^(1/3) r^(1−2a/3).                                    (2)

All three terms decrease in r≥3, including the factor with log(r). At r≥23 sum (2) over odd a≥3 and upper-bound the sum at 23. Use 4sqrt(2)<6, 4·2^(2/3)<13/2, 6·2^(1/3)<38/5, log(2)<3/4, log(23)<16/5, sqrt(23)>19/4 and 23^(2/3)>8. The three geometric sums, one with an additional linear factor a, give the rational upper bound 15,319,277/16,656,255 < 0.93.

For r≥11 the same sum restricted to odd a≥5 is at most its bound at 11. Use log(11)<5/2, sqrt(11)>3, 11^(2/3)>4 and 11^(1/3)>2. The result is 4017/12100 < 1/3. At r=11,13,17,19 the direct level-three census gives respectively 25,30,36,41 distinct supported residues, **in each case at most six in any fixed first fibre**, so adding 6/r² still keeps the mass below 1. For r=3,5,7 every nonsquare fibre is already covered at level one and there is nothing to exclude. The companion stdlib check verifies the rational arithmetic, the small base level, and the four level-three counts using exact factoring and both endpoints.

## 3. Return to primes

If c occurs at a=1, use the dual row with M a multiple of A and 8, coprime to r. It covers every sufficiently large prime in the stated progression. When c does not occur at level one, all higher supported cylinders together have relative measure strictly below 1 in that first fibre (or have zero measure if c is square). In particular **any finite menu** misses an entire lift modulo a finite r^J. Given that menu and the originally proposed M, impose in addition 1 modulo each of its non-r parts A. CRT gives a reduced progression combining these with the missed r^J lift. Dirichlet's theorem gives arbitrarily large primes there, all missing the menu. Increasing M in this necessity argument only makes a subprogression of the originally asserted guarantee.

Equivalently there exist profinite unit profiles, 1 away from r, missing every positive short-witness row simultaneously when the level-one class is absent. These are not actual prime counterexamples; finite CRT approximations and an infinite profinite profile have very different meanings.

**Relation to the pointwise goal.** This exact classification prevents proving the prime short test by finitely many fixed witness moduli even with the auxiliary small-prime pattern. A bounded first *source* t is already a different question because its factor modulus q can be unbounded. The pointwise obstruction and nonmonotone graph sample are in `short-hj-source-cap.md`. What still needs to be forced is a variable modulus, not more static congruences.
