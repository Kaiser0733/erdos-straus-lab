"""Replay and construct the two 15-channel theorems. Standard Python 3.9+.

Run without -O. No primality or external table assumptions.
"""
from collections import Counter
from math import gcd


def check(n, x, y, z):
    assert min(x, y, z) > 0 and len({x, y, z}) == 3
    assert 4*x*y*z == n*(x*y + x*z + y*z)
    return x, y, z


def scale(n, q):
    assert n % q == 0 and q in (7, 11, 31)
    k = (q+1)//4
    seed = (2, 21, 42) if q == 7 else (k, q*k+1, q*k*(q*k+1))
    return check(n, *(n//q*t for t in seed))


def gate(B, u):
    assert B > 0 and B % 2 == 0 and B % 7 in (2, 3, 4, 5)
    assert u > 0 and u % 15 == 0
    e, m = u//5, 5
    while e % 3 == 0:
        e //= 3
        m *= 3
    assert e*m == u and m % 30 == 15
    y = B**e
    n = 1+15*y**m
    assert y % 7 in (2, 3, 4, 5)
    if y % 7 in (3, 5):
        return "scale7", scale(n, 7)
    F = y*y-y+1
    G = y**4-y**3+y*y-y+1
    f = 15*F*G
    assert (n+14) % f == (n+f) % 56 == 0
    b, d = (n+14)//f, (n+f)//56
    assert b > 1 and (56*d-n)*b == n+14
    return "gate", check(n, n*b*d, 14*d, 14*b*d)


def smooth(u, v, w):
    assert min(u, v, w) > 0
    g = gcd(u, v-1, w-1)
    B = 2**(u//g)*3**((v-1)//g)*5**((w-1)//g)
    return gate(B, g)  # checks its own restricted domain


def crt(B):
    if B <= 0 or B % 2 or B % 7 not in (2, 4):
        return None
    for r in range(1, 5):
        if (pow(B, 3, 31) == 2**r and
                pow(B, 3, 11) in (2**r % 11, -2**r % 11)):
            return r
    return None


def every(B, u):
    r = crt(B)
    assert r is not None and u >= 0
    if u == 0:
        return "zero", check(16, 5, 21, 420)
    if u % 15 == 0:
        return gate(B, u)
    n = 1 + 15*B**u
    if u % 3:
        if n % 7 == 3:
            b = (2*n+1)//7
            return "7a", check(n, b, 2*n, 2*b*n)
        assert n % 7 == 5
        b = (n+2)//7
        return "7b", check(n, 2*b, 2*n, b*n)
    j = r*(u//3) % 5
    assert n % 7 == 2 and n % 8 == 1
    if j == 1:
        return "scale31", scale(n, 31)
    if j == 2:
        assert (n+1) % 31 == 0
        b = (n+1)//31
        return "31", check(n, 8*b, 8*n, 8*b*n)
    if j == 3:
        if n % 11 == 0:
            return "scale11", scale(n, 11)
        assert n % 11 == 2 and (n+3) % 31 == 0
        k = (n+31)//4
        assert k % 22 == 0
        w = 11*k//2
        assert k*k % w == (4*w+1) % 31 == 0
        return "I", check(n, k, n*(k+n*w)//31, (n*k+k*k//w)//31)
    assert j == 4 and (n+7) % 31 == 0
    k, w = (n+7)//4, 31
    assert k % w == (k+w) % 7 == 0
    return "II", check(n, k, n*(k+w)//7, (n*k+n*k*k//w)//7)


if __name__ == "__main__":
    bases = [b for b in range(1, 4775) if crt(b)]
    assert len(bases) == 48 and 2 in bases
    samples = Counter(every(B, u)[0] for B in bases for u in range(61))
    assert set(samples) == {"zero", "gate", "7a", "7b", "scale31",
                             "31", "scale11", "I", "II"}
    print("CRT classes:", len(bases), "constructive checks:", sum(samples.values()))
    print("By row:", dict(samples))
    more = Counter(gate(B, 15*j)[0] for B in range(2, 112, 2)
                   if B % 7 in (2, 3, 4, 5) for j in range(1, 30))
    print("Moving-root checks:", dict(more))
    print("Sample N=1+15*2^15:", every(2, 15))
    for u in (15, 45, 135, 405, 1215):
        assert every(2, u) == smooth(u, 1, 1)
    p = 1+15*2**900
    assert p % 840 == 121 and (2**900)**2 > p
    assert pow(17, (p-1)//2, p) == p-1
    assert pow(2, 900//15, 7) == 1 and pow(2, 900//45, 7) == 4
    tag, triple = every(2, 900)
    assert tag == "gate"
    print("Proved prime digits:", len(str(p)), "denominator lengths:",
          [len(str(t)) for t in triple])
    print("All checks passed.")
