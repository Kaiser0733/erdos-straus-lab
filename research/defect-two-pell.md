# Defect-two profiles at the first local level: a Pell bound and the 221 exception

**Status:** candidate auxiliary theorem pending independent review. No priority claim. This concerns only the **K=1** level of the companion local-duality note. It does *not* show that higher levels cannot rescue a class, let alone that a prime has no Egyptian fraction decomposition.

## Statement

Fix y≥5 with y=1 mod 4. Consider integers N>y, N=3 mod 4, with

    y z = 4N+1.

Then z=1 mod 4 and 5≤z<N. For prime N=r these describe the two inverse residues y,z mod r, both producing a quadratic nonresidue −y or −z at r: by reciprocity (y/r)=(r/y)=(−1/y)=1. They also occur in a defect-two placement when the modulus used is 2r and both residues are odd. In that connection y z−1=2·(2r); no assumption of *minimal* defect is made.

Call N a level-one hit if either of the following holds, with all variables positive integers and either orientation allowed.

    I.    4Duv=N e+1,    u+v=e s,    gcd(u,v)=gcd(N,D s u v)=1,    u/v=y mod N.
    II.   4Dbc=N+e,      b+c=e s,    gcd(b,c)=gcd(N,D b c)=1,      b/c=y mod N.

For a prime N this is exactly the K=1 support of the class −y from the companion note; replacing y by z makes no difference. Then:

* II is impossible.
* Unless y=221, the number of level-one hits N≤X is O_(y,ε)(X^(1/2+ε)).
* If y=221, **every** admissible N is a hit.

In particular, for each fixed y other than the exception, almost all primes in the stated progression miss both level-one routes. The progression is primitive modulo 4y, so the last density statement uses the prime number theorem in arithmetic progressions. The integer bound itself uses only elementary algebra and divisor estimates.

## Proof

For II orient b≤c, changing the target residue to z if necessary. Then

    q=4D s b−1=(Ns+b)/c ≤ 2N+1

because s≤b+c≤2c. Yet q=3 mod 4 and q mod N is y or z, both 1 mod 4 and ≥5. Since N=3 mod 4, the smallest possibility is ≥2N+5. This is a contradiction.

For I keep u/v=y mod N in the fixed orientation, without assuming u≤v. Set

    t=(yv−u)/N.

The case t=0 would imply v=1, u=y by coprimality. Then e|y+1, e=1 mod 4, e=4 mod y by N e=4Dy−1 and 4N=−1 mod y. This is impossible since 1≤e≤y+1 and y≥5.

### Positive t

Write

    f=4D s u−N,   λ=(4D u²−y)/N,   k=λs−u.

Here f v=N u+s, and λ is integral because 4D u v=1 mod N and u/v=y mod N. Also λ>0: 4D u²−y>−N and cannot vanish. Both λ and f are 1 mod 4. We have

    λ f=4D u k+y,    t f=y u−k.

For the second equality use u f−y s=N k and f v=N u+s. If k<0 then 4Du<y, hence N=O_y(1) by the equation for λ.

If k=0 then λ f=y, u=λs, t=λu and v=u(1+λN)/y. Thus u|y since gcd(u,v)=1. So s|f, but f is coprime to u, giving s=1 and u=λ. Now v=(1+λN)/f, N=4Dλ−f, and 4N=−1 mod y imply

    f | 4−λ,    λ | 4f−1.

If λ=1 then f=1 since f=1 mod 4, contrary to y≥5. Otherwise λ≥5 and λ=4+jf for 1≤j≤3 with j=1 mod 4. Thus λ=f+4, hence λ|17. The only possibility is λ=17, f=13, y=221.

Conversely, for y=221 the admissible N are N=55 mod 884 with N>221. Take

    u=17, v=(1+17N)/13, D=(N+13)/68, s=1, e=u+v.

These are integral with f=13; 4Duv=N e+1, and u/v=221 mod N. Coprimality follows from 13v=1+17N and 4Duv=N e+1. This proves the exception.

For k>0 multiply λs=u+k by t f=y u−k and use λ f=4D u k+y:

    y u²−(4D s t−y+1)u k−k²=y s t.                      (P)

Here u≤(y+1)(N+1)/4, since u<yv and 4D s u=(N+1/e)(1+u/v).

### Negative t

Put h=−t, F=4D s v−N>0 and k=v−h F. Now u=yv+hN, F u=N v+s, so

    N k=y F v−s,     s(4D v k+1)=F(yv+k).

Since v<u, 4D s v≤2(N+1), so s<N and k≥0. If k=0 then v=h F and s=y F v. But v is coprime to s, so v=F=h=1 and s=y. This gives N=4Dy−1 and y|3, impossible. Thus k>0. Multiplying the second equality by h gives

    y v²−(4D s h+y−1)v k−k²=s h.                         (M)

Again v=O_y(N).

### Uniform Pell count

In (P) set a=u, T=s t, b=y, δ=1; in (M) set a=v, T=s h, b=1, δ=−1. With R=DT and B=4R−δ(y−1), both say

    y a²−B a k−k²=bT.

In particular m=y a−B k=(k²+bT)/a is a positive integer, and

    (4D k m−y b)a=4D k³+δ(y−1)k b−m b.                  (1)

We claim R=O_y(√X). Indeed 4Rk≤y a+(y−1)k. If k≥√(a/2), this suffices. Otherwise bT≥a/2 since m≥1. Substituting in the bound on Rk gives Dk=O_y(1), and m=(k²+bT)/a=O_y(1) by T≤R. The coefficient 4D k m−y b in (1) is nonzero since y b is odd, hence a=O_y(1), proving the claim also here.

There are O_(y,ε)(X^(1/2+ε)) choices of D,s and t or h: their product is R. For each such choice put Δ=B²+4y, U=2y a−B k=y a+m>0. Then

    U²−Δ k²=4y b T=:M.

We justify the uniform O_(y,ε)(X^ε) count of solutions needed here. All variables have polynomial size in X; in particular a=O_y(X) and k=O_y(a) by the quadratic equation and B≥−(y−1). If Δ is square, factor the left side. Otherwise gcd(Δ,M)=O_y(1), because Δ=(y+1)² mod T. Divide U,k by g=gcd(U,k), g²|M, obtaining coprime U',k' of norm M'=M/g². The number k' is a unit mod M', and

    U'=ρ k' mod M',   ρ²=Δ mod M'.

For M'=1 use the unique trivial class. The number of possible ρ is O_y(2^ω(M')) where ω counts distinct primes: for each prime power, cancel the common even power of the prime in a square root, use at most two unit roots (at most four for powers of 2), and note that the extra multiplicity from common factors is bounded in product by a constant depending only on gcd(Δ,M). Equivalently the local bound is 2·gcd(Δ,ℓ^j)^(1/2) for odd ℓ, with 4 instead of 2 for ℓ=2.

For fixed g,ρ the quotient of two distinct positive numbers U'+k'√Δ in this class is an integer-coefficient norm-one unit: both coefficients after multiplying by the conjugate are divisible by M' by the congruences. A quotient >1 is therefore ≥2 since its constant coefficient in the basis (1,√Δ) is (q+1/q)/2>1. Hence at most O_y(log(2X)) choices occur in the polynomial size range. The divisor bound on g and on 2^ω(M') proves the required count.

Finally each solution determines N: solve for a from U, then use f=(yu−k)/t and N=4Dsu−f in (P), or F=(v−k)/h and N=4Dsv−F in (M). Counting all auxiliary solutions only overestimates the hits. This proves the theorem.
