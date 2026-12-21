"""Test the exact Type II HJ length formula using only stdlib."""
from math import gcd

def hj(n,d):
    res=[]
    while d:
        u=(n+d-1)//d
        res.append(u)
        n,d=d,u*d-n
    assert n==1
    return res

def hsize(n,d):
    t=0
    while d:
        u=(n+d-1)//d
        n,d=d,u*d-n
        t+=1
    assert n==1
    return t

def fsum(n,d):
    s=0
    while d:
        u,r=divmod(n,d)
        s+=u
        n,d=d,r
    return s

def expected(a,c):
    m=min(a,c)
    if m==1:
        return 2 if max(a,c)==1 else 3
    return 3+fsum(m,max(a,c)%m)

checked=0
lengths=set()
for a in range(1,89):
    for c in range(1,89):
        if gcd(a,c)!=1:continue
        for D in (1,2,7,23):
            q=4*D*a*c-1
            for ep in (2,7,31):
                e=ep+(4*D*a*a)//q
                p=e*q-4*D*a*a
                b=e*c-a
                assert p>q and b>0 and q*b-p*c==a
                ca=hj(p,q)
                assert len(ca)==expected(a,c)
                bc=hj(b,c)
                assert ca[:len(bc)]==bc
                if c>1:
                    cp=pow(a,-1,c)
                    k=(a*cp-1)//c
                    tail=hj(4*D*a+k,a)
                else:
                    tail=hj(4*D*a-1,a)
                assert ca[len(bc):]==tail
                lengths.add(len(ca))
                checked+=1
assert {2,3,5,6}.issubset(lengths) and 4 not in lengths
assert hj(17,3)==[6,3] and hj(17,7)==[3,2,4]
print("Checked",checked,"exact words including lengths",sorted(lengths)[:20])
