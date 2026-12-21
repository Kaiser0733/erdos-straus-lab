"""Exact consistency checks for the analytic-depth projection draft (no third-party dependencies).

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


def letters(q):
    out=set()
    for typ,u,v,D,s,e in data(q):
        out.add(-u*pow(v,-1,q)%q)
        out.add(-v*pow(u,-1,q)%q)
    assert 1 not in out and all(pow(c,(q-1)//2,q)==q-1 for c in out)
    return out

def marker_residues(R):
    if R%4==3:
        for a in divs((R+1)//4):
            for t in divs((R+1)//(4*a)):
                assert gcd(t,R)==1
                yield "ordinary",(-a*pow(t,-1,R))%R
    if R%4==0:
        for D in divs(R//4):
            for f in divs(R*D+1):
                yield "mixed",(-f)%R

def test(Y):
    tally=Counter()
    F={q:letters(q) for q in range(Y+1,Y**2+1) if prime(q)}
    large={q*k:q for q in F for k in range(1,Y**2//q+1)}
    for R in range(3,Y**2+1):
        q=large.get(R)
        for name,rho in marker_residues(R):
            assert 1!=rho and gcd(rho,R)==1
            tally[name]+=1
            if q is not None and (rho-1)%(R//q)==0:
                assert rho%q in F[q]
                tally[name+" compatible"]+=1
    print("Y",Y,dict(tally))

if __name__=="__main__":
    for Y in (11,21,30):
        test(Y)
    print("OK (arithmetic projection only; not a check of any analytic estimate)")
