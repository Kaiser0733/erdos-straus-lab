"""Brute and Euclidean exact checks of both prime ESA channels.

Python 3.9+, standard library. Divisor enumeration in the brute comparator is
independent of the continued-fraction tests.
"""
from math import gcd, isqrt


def prime(n):
    return n>1 and all(n%r for r in range(2,isqrt(n)+1))


def square_divisors(n):
    D=[1]
    q=2
    while q*q<=n:
        e=0
        while n%q==0:
            n//=q
            e+=1
        if e:
            D=[d*q**k for d in D for k in range(2*e+1)]
        q+=1
    if n>1:
        D=[d*n**k for d in D for k in range(3)]
    return D


def regular_above(n,d):
    oldP,P,oldQ,Q=0,1,1,0
    a,b=n,d
    while b:
        k,a,b=a//b,b,a%b
        oldP,P=P,k*P+oldP
        oldQ,Q=Q,k*Q+oldQ
        D=d*P-n*Q
        if D>0:
            yield P,Q,D


def negative_above(n,d):
    # Initial P[-2],P[-1],Q[-2],Q[-1] for negative recurrence.
    oldP,P,oldQ,Q=0,1,-1,0
    a,b=n,d
    while b:
        k=(a+b-1)//b
        a,b=b,k*b-a
        oldP,P=P,k*P-oldP
        oldQ,Q=Q,k*Q-oldQ
        D=d*P-n*Q
        if D>0:
            yield P,Q,D


def type1(p,Y):
    if Y<=p//4 or Y%p==0:
        return set()
    R=set()
    for P,Q,c in regular_above(p,4*Y):
        b=Q-P
        if b>0 and P<p and Y%b==Y%c==0:
            X=Y//b*P
            Z=p*(Y//c)*P
            if X<=Y and X%p:
                R.add(tuple(sorted((X,Y,Z))))
    return R


def type2(p,m):
    q=4*m-1
    if m<=0 or q%p==0:
        return set()
    R=set()
    for b,c,a in regular_above(p,q):
        if a<=b and m%(a*c)==0:
            D=m//(a*c)
            X=D*a*b
            if X%p:
                R.add(tuple(sorted((X,p*m,p*D*b*c))))
    return R


def brute(p):
    S=set()
    for x in range(p//4+1,3*p//4+1):
        u,v=4*x-p,p*x
        g=gcd(u,v)
        u,v=u//g,v//g
        for d in square_divisors(v):
            if d>v:
                continue
            y,r=divmod(v+d,u)
            if r or y<x:
                continue
            z,r=divmod(v+v*v//d,u)
            if not r:
                assert x<=y<=z and 4*x*y*z==p*(x*y+y*z+x*z)
                S.add((x,y,z))
    return S


def check():
    count=[0,0]
    for p in range(5,1001,2):
        if not prime(p):
            continue
        answers=brute(p)
        d=4-p%4
        general1=set()
        general2=set()
        if p<=101:
            for m in range(1,p*(p+d)//(2*d)+1):
                general1.update(type1(p,m))
            for m in range(1,(p+d)//(2*d)+1):
                general2.update(type2(p,m))
            assert general1|general2==answers
            assert not general1&general2
        for A in answers:
            P=[den for den in A if den%p==0]
            others=[den for den in A if den%p]
            if len(P)==1:
                Y=max(others)
                assert A in type1(p,Y)
                assert set(regular_above(p,4*Y))<=set(negative_above(p,4*Y))
                count[0]+=1
            else:
                assert len(P)==2
                m=min(P)//p
                assert A in type2(p,m)
                assert set(regular_above(p,4*m-1))<=set(negative_above(p,4*m-1))
                count[1]+=1
    print("Independent split cross-checks, I then II:",count)


if __name__=="__main__":
    check()
