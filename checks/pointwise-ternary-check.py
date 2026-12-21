"""Reproduce the fixed/moving ternary certificate. Python 3.9+, no imports beyond stdlib.
Use normal Python (not -O). The 1481-digit case is prime by the order test below:
For F=20*(40**306)**2, F|p-1 and F**2>p. Each witness (r,b) shows that
for every prime l|p the order of b mod l contains the full r-part of p-1:
b^(p-1)=1 and b^((p-1)/r)!=1 mod l, the latter by the gcd check.
Since the only prime factors of F are 2 and 5, every l|p satisfies F|l-1.
Thus no l<=sqrt(p) exists, proving primality. No probabilistic test is used.
"""
from math import gcd, isqrt, lcm, prod


def is_small_prime(n):
    return n > 1 and all(n % x for x in range(2, isqrt(n)+1))


def degree(c):
    a = 0
    while 3**a < (c-1)//4:
        a += 1
    return a


def signed_digits(b, a):
    assert abs(b) <= 3**a
    out = [0] * (a+1)
    for i in range(a, 0, -1):
        r = 3**(i-1)
        out[i] = int(b > r) - int(b < -r)
        b -= out[i] * 2*r
    assert abs(b) <= 1
    out[0] = b
    return out


def H(i, z):
    if i == 0:
        return z+1
    t = z**(3**(i-1))
    return t*t-t+1


def certify(c, B, u, q, D):
    h, a = (c-1)//2, degree(c)
    e = (u & -u).bit_length()-1
    V, Z = u >> e, B**(1 << e)
    assert is_small_prime(c) and c > 3 and c % 8 == 3
    assert B % c == 2 and u % (2*h) == 0 and V % (3**a*q) == 0
    assert gcd(q, 6) == 1 and (q+1) % (c-1) == 0
    N = 1 + (c+1)*B**u
    K0 = (N+c)//4
    K = K0 * D
    p = 4*K-c
    assert (N+c) % 4 == 0 and D > 0 and p % c == 2 and p > c
    w = [1] + [2*3**i for i in range(a)]
    F = []
    for i, weight in enumerate(w):
        Fi, rem = divmod(H(i, Z**q), H(i, Z))
        assert Fi > 0 and not rem and Fi % c == pow(Z, -weight, c)
        F.append(Fi)
    assert prod(F) * (Z**(3**a)+1) == Z**(3**a*q)+1
    assert K0 % prod(F) == 0
    b = -((h-1)//2)*pow(2**(e-1), -1, h) % h
    if b > h//2:
        b -= h
    eps = signed_digits(b, a)
    assert sum(x*y for x, y in zip(w, eps)) == b
    A = prod(x for x, y in zip(F, eps) if y == 1)
    C = prod(x for x, y in zip(F, eps) if y == -1)
    assert K % A == K % C == (p*A+C) % c == 0
    d, rem = divmod(K*A, C)
    assert not rem and K*K % d == (4*d+1) % c == 0
    x = K
    y, rem1 = divmod(p*K + p*p*d, c)
    z, rem2 = divmod(p*K + K*K//d, c)
    assert not rem1 and not rem2
    assert 0 < x < min(y, z) and y != z
    assert 4*x*y*z == p*(x*y + x*z + y*z)
    return p, [f % c for f in F], eps


def exact_prime_example():
    # q=17 is a smaller admissible inversion exponent than 2c-3=35:
    # q == -1 mod c-1, gcd(q,6)=1, 9*q=153 divides V.
    W, s = 40**306, 406506692
    D = 1-W+s*W*W
    p, labels, eps = certify(19, 40, 306, 17, D)
    F = 20*W*W
    assert p == 1 + F*(s*(W+1)-1)
    assert F == 2**1838 * 5**613 and (p-1) % F == 0 and F*F > p
    for r, b in [(2, 19), (5, 2)]:
        assert pow(b, p-1, p) == 1
        assert gcd(pow(b, (p-1)//r, p)-1, p) == 1
    assert len(str(p)) == 1481
    assert p % 8 == 1 and p % 840 == 1
    assert all(p % r == 1 for r in [2, 3, 5, 7, 11, 13, 17])
    assert p % 19 == 2 and pow(p, 9, 19) == 18
    assert labels == [5, 6, 7] and eps == [0, 1, -1]
    # At the chosen shift, no whole 4^d+1 with d|153 is -1 mod 19;
    # nor does a single block or its inverse have residue -1 or -1/p mod 19.
    assert all((pow(4, d, 19)+1) % 19 != 18 for d in range(1, 154) if 153 % d == 0)
    assert all(pow(x, sign, 19) not in (18, 9) for x in labels for sign in (-1, 1))
    print("Prime: 1481 digits, first inert odd prime 19; all arithmetic and order checks pass.")
    print("Block residues:", labels, "signed coefficients:", eps)


def other_checks():
    exact = 0
    for c in [11, 19, 43]:
        q = 2*c-3
        u0 = lcm(c-1, 3**degree(c) * q)
        for u in [u0, 2*u0]:
            for D in [1, c+1]:
                certify(c, 2, u, q, D)
                exact += 1
    cases = 0
    for c in range(11, 2001, 8):
        if not is_small_prime(c):
            continue
        h, a = (c-1)//2, degree(c)
        for e in range(1, 13):
            Z = pow(2, 2**e, c)
            w = [1] + [2*3**i for i in range(a)]
            b = -((h-1)//2)*pow(2**(e-1), -1, h) % h
            if b > h//2:
                b -= h
            eps = signed_digits(b, a)
            assert prod(pow(Z, -i*j, c) for i,j in zip(w,eps)) % c == (c-1)//2
            for i, wi in enumerate(w):
                den = H(i, Z) % c
                num = H(i, pow(Z, 2*c-3, c)) % c
                assert den and num*pow(den, -1, c) % c == pow(Z, -wi, c)
            cases += 1
    print("Additional exact triple checks:", exact, "residue-only checks:", cases)


if __name__ == "__main__":
    exact_prime_example()
    other_checks()
