"""Exact consistency checks for the level-one Pell draft (no third-party dependencies).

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


def inspect(n,y,u,v,D,s,e):
    z=(4*n+1)//y
    assert n%4==3 and 5<=y<n and y%4==1 and y*z==4*n+1
    assert (y*v-u)%n==0 and gcd(u,v)==1 and n*e+1==4*D*u*v and u+v==s*e
    t=(y*v-u)//n
    assert t!=0
    if t>0:
        F=4*D*s*u-n
        L=(4*D*u*u-y)//n
        assert 4*D*u*u==L*n+y and L%4==1 and F%4==1
        k=L*s-u
        assert L*F==4*D*u*k+y and t*F==y*u-k
        if k==0:
            assert (y,u,s,L,F)==(221,17,1,17,13)
            return "exception"
        if k<0:
            assert 4*D*u<y
            return "negative k"
        a,b,T,delta=u,y,s*t,1
    else:
        h=-t
        F=4*D*s*v-n
        k=v-h*F
        assert n*k==y*F*v-s and s*(4*D*v*k+1)==F*(y*v+k) and k>0
        a,b,T,delta=v,1,s*h,-1
    R=D*T
    B=4*R-delta*(y-1)
    m=y*a-B*k
    assert m>0 and m*a==k*k+b*T
    assert (4*D*k*m-y*b)*a==4*D*k**3+delta*(y-1)*k*b-m*b
    X=2*y*a-B*k
    disc=B*B+4*y
    assert X>0 and X*X-disc*k*k==4*y*b*T
    assert gcd(disc,T)<=(y+1)**2
    return "positive t" if delta==1 else "negative t"

counts=Counter()
for n in range(7,1501,4):
    Y={y for y in divs(4*n+1) if 5<=y<n and y%4==1}
    if not Y:
        continue
    for typ,a,b,D,s,e in data(n):
        if gcd(n,a*b)>1:
            continue
        for u,v in ((a,b),(b,a)):
            y=(u*pow(v,-1,n))%n
            if y not in Y:
                continue
            assert typ==1
            counts[inspect(n,y,u,v,D,s,e)]+=1
for i in range(1,101):
    n=884*i+55
    assert inspect(n,221,17,(17*n+1)//13,(n+13)//68,1,(17*n+1)//13+17)=="exception"
assert counts == Counter({"positive t":29,"negative t":2,"exception":1})
print(counts)
print("OK")
