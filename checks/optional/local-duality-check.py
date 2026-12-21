"""Exact consistency checks for the local-duality draft (no third-party dependencies).

This checks a finite range; it cannot establish the theorem by itself.
Runs with Python 3.9+.
"""
from collections import Counter
from math import gcd, isqrt
from fractions import Fraction

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

def divs(n):
    assert n > 0
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            yield d
            if d * d < n:
                yield n // d

def data(n):
    # Type I. 4Dsu <= 2(n+1); e divides 4Du^2+1.
    for u in range(1, (n + 1)//2 + 1):
        for d in range(1, (n + 1)//(2*u) + 1):
            for e in divs(4*d*u*u + 1):
                if (n*e + 1) % (4*d*u):
                    continue
                v = (n*e + 1)//(4*d*u)
                if v < u or (u+v) % e or gcd(u, v) != 1:
                    continue
                s = (u+v)//e
                if gcd(n, d*s*u*v) == 1:
                    yield 1, u, v, d, s, e
    # Type II. 2Dbc <= n; e divides n+4Db^2.
    for b in range(1, isqrt(n//2) + 1):
        for d in range(1, n//(2*b*b) + 1):
            for e in divs(n + 4*d*b*b):
                if (n+e) % (4*d*b):
                    continue
                c = (n+e)//(4*d*b)
                if c < b or (b+c) % e or gcd(b, c) != 1:
                    continue
                s = (b+c)//e
                if gcd(n, d*b*c) == 1:
                    yield 2, b, c, d, s, e

def independent_splits(n):
    # Unrestricted small-N search: (m*y-na)(m*z-na)=(na)^2, m=4a-n.
    for a in range(n//4+1, 3*n//4+1):
        m = 4*a-n
        P = (n*a)**2
        for t in divs(P):
            if t > n*a or (t+n*a) % m or (P//t+n*a) % m:
                continue
            y, z = (t+n*a)//m, (P//t+n*a)//m
            if y >= a and all(gcd(u,n) in (1,n) for u in (a,y,z)) and not all(u % n == 0 for u in (a,y,z)):
                yield a,y,z

def split(z, xs):
    x,y,u = xs
    assert min(xs) > 0 and 4*x*y*u == z*(x*y+y*u+x*u)

def check(r,k,point,counts):
    n = r**k
    typ, u, v, d, s, e = point
    assert k % 2 == 1
    mod = n if typ == 1 else r**((k+1)//2)
    w = -u * pow(v, -1, mod) % mod
    assert pow(w,(r-1)//2,r) == r-1
    if typ == 1:
        orig = d*s*u, d*s*v, n*d*u*v
        assert gcd(e,n) == 1 and e*s == u+v
        m = e

        def values(z):
            B = Fraction(z*v + u, n*e)
            return d*u*B, z*d*v*u, z*d*v*B
    else:
        orig = d*u*v, n*d*s*u, n*d*s*v
        m = 4*d*s
        f, g = m*u-1, m*v-1
        assert f*g == 4*d*s*s*n + 1 and gcd(m,n) == 1
        assert (w + f) % mod == 0
        a, D = r**((k-1)//2)*s, r*d

        def values(z):
            W = Fraction(z+f,4*a*D)
            B = g*W-a
            return D*W*a, D*W*B, z*D*a*B

    split(n, orig)
    assert sorted(n*x for x in values(1)) == sorted(orig)
    z0 = 1 + m*((w-1)*pow(m,-1,mod)%mod)
    for j in range(3):
        z = z0 + j*m*mod
        ys = values(z)
        assert all(Fraction(y).denominator == 1 for y in ys)
        split(z, ys)
        counts["integer formula tests"] += 1
    counts["oriented type "+str(typ)] += 1
    return tuple(sorted(orig))

def main():
    counts = Counter()
    for r in range(3, 201, 2):
        if not prime(r):
            continue
        k = 1
        while r**k <= 6000:
            n = r**k
            counts["prime powers"] += 1
            got = set()
            for typ,u,v,d,s,e in data(n):
                got.add(check(r,k,(typ,u,v,d,s,e),counts))
                if u != v:
                    check(r,k,(typ,v,u,d,s,e),counts)
            if n <= 200:
                assert got == set(independent_splits(n))
                counts["exact-set comparisons"] += 1
            if r==17 and k==1:
                missing = {x for x in range(1,17) if pow(x,8,17)==16}
                for typ,u,v,d,s,e in data(n):
                    missing.discard(-u*pow(v,-1,17)%17)
                    missing.discard(-v*pow(u,-1,17)%17)
                assert missing == {5,7}  # K=1 only; this does not exclude higher powers
            k += 1
    print(dict(counts))
    print("OK")

if __name__ == "__main__":
    main()
