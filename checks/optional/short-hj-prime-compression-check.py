"""Exact examples for the prime-factor compression obstruction, stdlib only."""
from fractions import Fraction
from math import isqrt

def prime(p):
    return p==2 or (p>2 and p%2 and all(p%d for d in range(3,isqrt(p)+1,2)))

def hj(a,b):
    out=[]
    while b:
        d=(a+b-1)//b
        out.append(d)
        a,b=b,d*b-a
    assert a==1
    return out

for s,p,r,C in (
    (5,5209,19,55),
    (25,5849,79,3),
    (125,331249,379,7),
    (625,3521249,1879,3),
):
    a=3*s+1
    b=(s*r+1)//a
    q=s*r
    assert prime(p) and prime(r) and p%8==1 and p==C*q-a and q+1==a*b
    assert hj(p,q)==[C,b,a]
    assert pow(5,(p-1)//2,p)==1
    assert all(pow(d,(p-1)//2,p)==p-1 for d in (q,r))
    ds=hj(p,r)
    assert len(ds)==s+2 and ds[2:]==[2]*(s-1)+[4]
    print(p,q,r,len(ds))

def negshort(p):
    return [q for q in range(2,p) if pow(q,(p-1)//2,p)==p-1 and len(hj(p,q))<=3]
for p in range(9,2521,8):
    if prime(p):
        assert any(q%4==3 and prime(q) for q in negshort(p))
p=2521
assert prime(p) and negshort(p)==[29,87,1275,1304]
assert all(not prime(q) for q in negshort(p) if q%4==3)
assert len(hj(p,47))==6 and pow(47,(p-1)//2,p)==p-1
# m=12 and 47b−2521c=a. Find the witness rather than assuming the first digit.
m=12
candidates=[(a,b,c) for c in range(1,m+1) for a in range(1,m//c+1)
            if m%(a*c)==0 and (2521*c+a)%47==0
            for b in [(2521*c+a)//47] if a<=b]
assert candidates
for a,b,c in candidates:
    D=m//(a*c)
    z=(D*a*b,p*m,p*D*b*c)
    assert sum(Fraction(1,t) for t in z)==Fraction(4,p)
print("2521",negshort(p),"prime full Type II q=47",candidates)
