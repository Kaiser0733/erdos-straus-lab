"""Exact checks for failures of three proposed short-HJ forcing rules.

Runs on Python 3.9+ using only the standard library. Keep asserts enabled.
Full run checks all primes p=1 mod 8 through 634592641 for smallest source
exceeding least nonresidue, and two finite closure obstructions.
"""
from collections import deque
from math import gcd, isqrt


def jacobi(x, n):
    assert n > 0 and n % 2
    sign = 1
    x %= n
    while x:
        while x % 2 == 0:
            x //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if n % 4 == x % 4 == 3:
            sign = -sign
        n, x = x, n % x
    return sign if n == 1 else 0


def residues(p, q):
    return (-p) % q, (-pow(p, -1, q)) % q


def defect(p, q):
    a, b = residues(p, q)
    return (a*b-1)//q


def length(a, b):
    k = 0
    while b:
        if a <= 2*b:
            # Skip consecutive 2s exactly.
            d = a-b
            s = b//d
            a, b = a-s*d, b-s*d
            k += s
        else:
            a, b = b, -a % b
            k += 1
    return k


def least(p):
    for i in range(2, p):
        if jacobi(i, p) == -1:
            return i
    raise AssertionError("expected a prime")


def primes_upto(N):
    v = bytearray([1])*(N+1)
    v[:2] = b"\0\0"
    for q in range(2, isqrt(N)+1):
        if v[q]:
            v[q*q::q] = bytes((N-q*q)//q+1)
    return [i for i in range(2, N+1) if v[i]]


def factors(N, ps):
    remaining = N
    out = []
    for p in ps:
        if p*p > remaining:
            break
        e = 0
        while remaining % p == 0:
            remaining //= p
            e += 1
        if e:
            out.append((p, e))
    else:
        assert ps[-1]**2 >= remaining, "insufficient trial divisors"
    if remaining > 1:
        out.append((remaining, 1))
    return out


def isprime(n, ps):
    return n > 1 and factors(n, ps) == [(n, 1)]


def divisors(n, ps):
    D = [1]
    for p, e in factors(n, ps):
        D = [d*p**i for d in D for i in range(e+1)]
    return D


def hit(p, cap, ps):
    for t in range(1, cap+1):
        for n in (p+t, p*t+1):
            for q in divisors(n, ps):
                if 1 < q < p and (q+1) % t == 0 and jacobi(q, p) == -1:
                    assert length(p, q) <= 3
                    return t, q, n
    return None

def marker_rows(C, B):
    rows = set()
    for t in range(1, C+1):
        # The smallest q >= 2 that is -1 modulo t.
        for q in range(2+(-3)%t,B+1,t):
            w = q//(q & -q)
            if jacobi(-t, w) == -1:
                rows.add((q, -t % q))
                rows.add((q, -pow(t, -1, q) % q))
    return sorted(rows)


def minimal_source_miss(P, B, ps):
    # Primes having least nonresidue 3, 5 or 7 are handled by the note.
    bases = [x for x in range(1, 840, 8)
             if x % 3 == 1 and x % 5 in (1,4) and x % 7 in (1,2,4)]
    rows = marker_rows(11, B)
    print("source rows:", len(rows), "bases:", bases)
    flagged = []
    for c in bases:
        L = (P-c)//840+1
        if L <= 0:
            continue
        live = bytearray([1])*L
        for q, a in rows:
            g = gcd(q, 840)
            if (a-c) % g:
                continue
            m = q//g
            r = ((a-c)//g * pow(840//g, -1, m)) % m
            if r < L:
                live[r::m] = bytes((L-1-r)//m+1)
        i = live.find(1)
        count = 0
        while i != -1:
            p = c+840*i
            if isprime(p, ps):
                r = least(p)
                assert r >= 11
                count += 1
                if not hit(p, r, ps):
                    flagged.append((p,r))
            i = live.find(1,i+1)
        print("base", c, "prime survivors", count)
    return sorted(flagged)


def orbit(p, ps, mode, extra=0):
    r = least(p)
    S = {r}
    Q = deque([r])
    while Q:
        q = Q.popleft()
        a, b = residues(p, q)
        if mode == "forward":
            candidates = [p-q, pow(q,-1,p), (p+a)//q]
        else:
            candidates = [p-q]
            candidates += divisors(p+a, ps)
            candidates += divisors(p*b+1, ps)
        for u in candidates:
            if not 1 < u < p or u in S or jacobi(u, p) != -1:
                continue
            if mode == "defect" and defect(p,u) > defect(p,q):
                continue
            if mode == "length" and length(p,u) > length(p,q):
                continue
            if mode == "ceiling" and length(p,u) > length(p,r)+extra:
                continue
            S.add(u)
            Q.append(u)
    return S

def check():
    P = 634592641
    ps = primes_upto(isqrt(80*P+1)+10)
    assert isprime(P,ps) and least(P)==13
    assert not hit(P,14,ps)
    assert length(P,1499)==3 and jacobi(1499,P)==-1
    x,y,z=15,100,423344
    assert P==x*y*z-x-z and 1499==x*y-1
    D=y//4
    X,Y,Z=D*x*z,P*D*x,P*D*z
    assert len({X,Y,Z})==3 and 4*X*Y*Z==P*(X*Y+Y*Z+X*Z)
    print("source-threshold sample:", P, (X,Y,Z))
    assert minimal_source_miss(P,120000,ps)==[(P,13)]
    cases=[
        ("forward",1201,8),
        ("defect",2521,9),
        ("length",70249,28),
    ]
    for mode,p,expected_size in cases:
        assert isprime(p,ps)
        S=orbit(p,ps,mode)
        assert len(S)==expected_size and min(length(p,q) for q in S)>3
        print(mode,p,least(p),sorted(S))
    assert hit(1201,6,ps) and hit(2521,2,ps)
    assert length(70249,2267)==3 and jacobi(2267,70249)==-1
    p=70249
    capped=orbit(p,ps,"ceiling")
    assert len(capped)==28 and min(length(p,q) for q in capped)==4
    print("length-5 cap",len(capped))
    path=[17,4133,683,4137,119,1385,255,23,47]
    assert [length(p,q) for q in path]==[5,5,5,5,5,6,5,5,3]
    def check_path(p,path,L):
        assert [length(p,q) for q in path]==L
        for q,u in zip(path,path[1:]):
            a,b=residues(p,q)
            assert jacobi(u,p)==-1
            assert u==p-q or (p+a)%u==0 or (p*b+1)%u==0
    check_path(p,path,[5,5,5,5,5,6,5,5,3])
    p=121081
    assert isprime(p,ps) and least(p)==17 and length(p,17)==5
    capped=orbit(p,ps,"ceiling",extra=1)
    assert min(length(p,q) for q in capped)>3
    print("length-6 cap at 121081",len(capped))
    check_path(p,[17,7123,14246,153,170,31,279],[5,5,5,7,6,6,3])
    p=23223841
    # In this graph, p*b+1 can be close to p**2.
    ps=primes_upto(p+10)
    assert isprime(p,ps) and least(p)==17 and length(p,17)==5
    capped=orbit(p,ps,"ceiling",extra=6)
    assert len(capped)==14 and min(length(p,q) for q in capped)==5
    print("length-11 cap at 23223841",len(capped))
    check_path(p,[17,1366109,2732218,8196654,5464436,6830545,19,76],[5,5,6,7,12,8,4,3])


if __name__=="__main__":
    check()
