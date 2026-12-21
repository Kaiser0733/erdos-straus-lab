"""All-odd-prime local classification of finite *short-HJ marker* menus.

Checks the exact low-power census and rational bounds in the companion note.
No packages needed. It is not a test of a full Egyptian fraction conjecture.
"""
from collections import Counter
from fractions import Fraction as F
from math import gcd, isqrt, factorial


def divisors(n):
    for i in range(1,isqrt(n)+1):
        if n%i==0:
            yield i
            if i*i<n:
                yield n//i


def hits(r,a):
    N=r**a
    S=set()
    def ingest(e,A,u):
        if min(e,A,u)<1 or e*A*u-e-u!=N or gcd(A,r)!=1:
            return
        for b,d in ((e,u),(u,e)):
            Q=b*A-1
            if not (Q%4==0 or A%4==0):
                continue
            assert Q>0 and gcd(Q,r)==1
            T=A*d-1
            assert T>0 and Q*T==N*A+1
            for w in (-Q%N,-pow(Q,-1,N)%N):
                assert pow(w,(r-1)//2,r)==r-1 and a%2
                S.add(w)
    t=1
    while t**3<=2*N:
        for q in divisors(N+t):
            if (q+1)%t==0:
                ingest(t,(q+1)//t,(N+t)//q)
        for q in divisors(N*t+1):
            z=(N*t+1)//q
            if (q+1)%t==0 and (z+1)%t==0:
                ingest((q+1)//t,t,(z+1)//t)
        t+=1
    return S


def e_lower(x,k):
    return sum(x**t/factorial(t) for t in range(k+1))


if __name__=="__main__":
    assert e_lower(F(3,4),2)>2
    assert e_lower(F(16,5),6)>23
    assert e_lower(F(5,2),5)>11
    # Rational upper bounds on high-power Haar mass in one first fibre.
    tail23=F(6,1)/(23*F(19,4))*(F(89,20)/F(22,23)
        +F(32,15)/23/F(22,23)**2)+F(13,2)/23/F(7,8)+F(38,5)/23/F(63,64)
    tail11=F(6,363)*(F(65,12)/F(10,11)+F(5,3)/11/F(10,11)**2
        )+F(13,2)/44/F(3,4)+F(38,5)/242/F(15,16)
    assert tail23==F(15319277,16656255)<F(93,100)
    assert tail11==F(4017,12100)<F(1,3)
    print("tail a>=3 at r>=23:",tail23,"; tail a>=5 at r>=11:",tail11)
    for r in (3,5,7):
        S=hits(r,1)
        assert S=={w for w in range(1,r) if pow(w,(r-1)//2,r)==r-1}
        print("base",r,sorted(S))
    expected={
        11:({7,8,10},25),
        13:({5,6,8,11},30),
        17:({11,14},36),
        19:({8,12,14,15,18},41),
    }
    for r,(S0,total) in expected.items():
        S=hits(r,1)
        C=Counter(x%r for x in hits(r,3))
        assert S==S0 and sum(C.values())==total and max(C.values())==6
        assert tail11+F(6,r*r)<1
        print("base",r,sorted(S),"; a=3 residues per fibre",sorted(C.items()))
