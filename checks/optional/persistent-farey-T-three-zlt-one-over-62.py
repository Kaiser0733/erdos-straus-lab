"""Exact widened checker for beta(1) >= 1/62, z < 1, M_Y = 1.

Python 3.9+ (stdlib only), use without -O. All integers in the companion
data file are *hints*; verify each used factorization and each prime.
"""

from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
import ast
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Please run without -O.")

src = Path(sys.argv[1] if len(sys.argv)>1 else "T_four_one_sided_factors.txt")
pieces = src.read_text().split("PRATT = ")
HINTS = ast.literal_eval(pieces[0].split("HINTS = ")[1])
PRATT = ast.literal_eval(pieces[1])
extra = Path(sys.argv[2]).read_text()
for line in extra.splitlines():
    tag, raw_key, remainder = line.split(maxsplit=2)
    key = int(raw_key)
    if tag == "NEWHINTFACT":
        value = ast.literal_eval(remainder)
        assert key not in HINTS or HINTS[key] == value
        HINTS[key] = value
    elif tag == "NEWHINTPRATT":
        raw_base, raw_factorization = remainder.split(maxsplit=1)
        value = (int(raw_base), ast.literal_eval(raw_factorization))
        assert key not in PRATT or PRATT[key] == value
        PRATT[key] = value
    else:
        raise ValueError("Unexpected supplemental hint tag")


@lru_cache(None)
def prime(p):
    assert isinstance(p, int) and p > 1
    if p <= 10**8:
        assert all(p % k for k in range(2,isqrt(p)+1))
    else:
        a, f = PRATT[p]
        check_factors(p-1, f)
        assert pow(a, p-1, p) == 1
        assert all(pow(a,(p-1)//q,p)!=1 for q in f)
    return True


def check_factors(d,f):
    assert all(isinstance(e,int) and e>0 for e in f.values())
    assert all(isinstance(q,int) and q>1 for q in f)
    assert prod(q**e for q,e in f.items()) == d
    assert all(prime(q) for q in f)


@lru_cache(None)
def factor(d):
    assert d > 0
    if d>10**9:
        f = HINTS[d]
        check_factors(d,f)
        return f
    f = {}
    p = 2
    while p*p <= d:
        while d%p == 0:
            f[p] = 1+f.get(p,0)
            d //= p
        p += 1 if p==2 else 2
    if d > 1:
        f[d] = f.get(d,0)+1
    return f


@lru_cache(None)
def divisors(d):
    out = [1]
    for q,e in factor(d).items():
        out = [t*q**j for t in out for j in range(e+1)]
    return out


def v2(t):
    return (t & -t).bit_length()-1

def polynomials(u):
    return (abs(u**4-960),
            u**8-240*u**6+22080*u**4-691200*u**2+14745600,
            u**16+3360*u**12+11577600*u**8-2709504000*u**4+849346560000,
            u)


def pole_options(u):
    # For primes above 5. Primes dividing b_* are allowed separately.
    facts = [factor(k) for k in polynomials(u)]
    primes = sorted({q for data in facts for q in data if q>5})
    out = [1]
    for q in primes:
        e1, e2, e3, e4 = (data.get(q, 0) for data in facts)
        exponents = set(range(max(e1,e4)+1))
        if q % 4 == 1:
            exponents.update(range(2, 2*max(e2,e3)+1, 2))
        out = [d*q**s for d in out for s in sorted(exponents)]
    return out


def mesh(u):
    options = pole_options(u)
    H = (u+30)*((u+30)**2+900)
    while H % 2 == 0:
        H //= 2
    while H % 3 == 0:
        H //= 3
    for M in divisors(H*H):
        p = gcd(M,5)
        if u % (4*p):
            continue
        S = u//(4*p)
        for x in divisors(S):
            if v2(x)!=v2(S) or x%3==0:
                continue
            X = (M**3//p)*x
            for b in divisors(S//x):
                if gcd(6*M,b)!=1:
                    continue
                for a0 in options:
                    for a1 in divisors(b):
                        A = a0*a1
                        if gcd(A,X)==1:
                            yield M, X, b, A


# For m >= 10 the period exceeds our strict t < 10,000 upper bound.
MOD = 3**10
PER = 2*3**9
POWERS = {pow(2,i,MOD):i for i in range(4,4+PER)}
assert len(POWERS) == PER


def ternary_lifts(X,A):
    t = POWERS[-X * pow(A,-1,MOD) % MOD]
    for m in range(4,10):
        period = 2*3**(m-1)
        yield m, 4+(t-4)%period, period
    if t<10000:
        z = X+(A<<t)
        m = 10
        z //= MOD
        while True:
            yield m, t, PER
            if z%3:
                break
            z //= 3
            m += 1


def q3rows(u,m):
    if m%3 == 1:
        n = (m-1)//3
        yield n, 0, 6*n+2
        yield n, 1, 6*n+1


def data_rows():
    for u in range(4,185,4):
        for M, X, b, A in mesh(u):
            counts['mesh'] += 1
            for m, first, period in ternary_lifts(X,A):
                if m < 4:
                    continue
                for n, branch, k in q3rows(u,m):
                    Q = 3**k
                    J = Q**3//9
                    if 10*A*X > 117*J:
                        continue
                    Hmin = 5 if u%5 else 1
                    Nmax = Q**2*M**2*A//(20*b**2*X*Hmin**2)
                    for t in range(first, min(10000,Nmax.bit_length()), period):
                        if t>4 and v2(X)>1:
                            continue
                        N = 2**t
                        counts["numeric"] += 1
                        yield u,n,branch,k,M,X,b,A,N


def endpoints(data):
    u,n,branch,k,M,X,b,A,N = data
    Q = 3**k
    J = Q**3//9
    T, rem = divmod(N*A+16*X,24)
    if rem:
        return
    lo = (2*J)//(A*X) + 1
    hi = 117*J//(10*A*X)
    if hi-lo <= 10**5:
        js = (A*X*s-2*J for s in range(lo,hi+1))
    else:
        js = divisors(T)
    for j in js:
        if 10*j>97*J or T%j:
            continue
        U, rem = divmod(j+2*J,A*X)
        if rem:
            continue
        Y = T//j
        if gcd(Y,A)!=1 or 186*J*Y<N*A:
            continue
        G, rem = divmod(X+3*J*Y,A)
        if rem or G%2==0:
            continue
        assert 3*X*Y*U==2*(G+N//16)
        assert 8*(3*A*Y*U-2)*X==N*A+48*J*Y
        if branch!=2 and u*J>=16*(j+2*J):
            continue
        if u%5 and G%125:
            continue
        counts["endpoints"] += 1
        yield data+(j,Y,U,G)


def surface(data):
    u,n,branch,k,M,X,b,A,N,j,Y,U,G = data
    # All reached endpoints have this simpler form.
    assert M==1 and all(e==1 for e in factor(G).values())
    D = 3**[8*n+2, 4*n, 1][branch]
    Q = 3**k
    bound = Q**2*N*A
    if (100*D < 9*64*N
            and bound*D**2 <= 25*b**2*X*16*N**2*(64*N)**2):
        counts["cusp"] += 1
        return
    assert branch==0
    amax = isqrt(4*bound//(5*X*b*b))
    for a in range(4*N,amax+1,4*N):
        if a%3==0:
            continue
        for winner in divisors(a*a//(64*N)):
            T = 64*N*winner
            C = a*a+(a*a//T)*D
            counts["surface_pairs"] += 1
            aa = 15*(C-a*a)*b**2
            bb = aa*(2*a*a-12*C)+C*Q**2
            cc = aa*(a*a-4*C)**2
            disc = bb*bb-4*aa*cc
            if bb>=0 or disc<0:
                continue
            counts["positive_discriminants"] += 1
            assert isqrt(disc)**2!=disc, (data,a,C)


if __name__ == "__main__":
    counts = Counter()
    for candidate in data_rows():
        for endpoint in endpoints(candidate):
            print('endpoint',endpoint)
            surface(endpoint)
    print(counts)
    assert counts == Counter(mesh=2039160, numeric=6348, endpoints=6,
                             cusp=3, surface_pairs=4524,
                             positive_discriminants=4259)
    print("No residual.")
