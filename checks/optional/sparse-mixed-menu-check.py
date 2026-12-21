"""Direct finite algebra checks for the mixed local-menu count. Python 3.9+, stdlib.
Does not test asymptotic estimates or the existence conjecture.
"""
from math import gcd, isqrt
from itertools import permutations
from collections import Counter

def divs(n):
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            yield d
            if d*d < n:
                yield n//d

def triples(n):
    for x in range(n//4+1, 3*n//4+1):
        m = 4*x-n
        T = (n*x)**2
        for h in divs(T):
            if h*h>T or (h+n*x)%m or (T//h+n*x)%m:
                continue
            y, z = (h+n*x)//m, (T//h+n*x)//m
            if y>=x:
                yield x,y,z

def general(n,x,y,z):
    A,B,C = (n//gcd(n,t) for t in (x,y,z))
    X,Y,Z = (t//gcd(n,t) for t in (x,y,z))
    D = gcd(X,Y,Z)
    a,b,s = gcd(X,Z)//D, gcd(Y,Z)//D, gcd(X,Y)//D
    assert (X,Y,Z)==(D*a*s,D*b*s,D*a*b)
    assert 4*D*a*b*s==A*b+B*a+C*s and 4*D*a*s<=3*A
    f,g=4*D*a*s-A,4*D*a*b-C
    assert f>0 and g>0 and f*b==B*a+C*s and g*s==A*b+B*a
    assert f*g==4*D*B*a*a+A*C and (A*B+4*D*C*s*s)%f==0

def mixed(n,Q,a,Y,Z,counts):
    if Y>Z or gcd(a,Q)!=1 or Y%Q or Z%Q:
        return
    P=n//Q
    B,C=Y//Q,Z//Q
    G=gcd(B,C)
    b,d=B//G,C//G
    E=4*a-n
    assert E>0 and E*G*b*d==P*a*(b+d) and (P*a)%(b*d)==0
    L=P*a//(b*d)
    h=gcd(E,L)
    assert P*P%h==0 and gcd(h,Q)==1
    t,D=E//h,L//h
    assert G%D==0
    s=G//D
    assert b+d==t*s
    U=P*P*Q//h
    assert U==4*D*b*d-P*t
    q=4*D*s*b-P
    assert q>0 and q*d==U*s+P*b and q*t==U+4*D*b*b
    assert q*(4*D*s*d-P)==4*D*s*s*U+P*P
    counts["mixed tuples"]+=1
    if h>1:
        counts["nontrivial h"]+=1
    if P>1 and Q>1:
        counts["two active factors"]+=1
    if D*b*s < P:
        counts["small product"]+=1
    else:
        assert 2*D*b*d<=U and min(t,D*s,b*s,D*b)**5<=U**2
        counts["large product"]+=1

if __name__=="__main__":
    counts=Counter()
    for n in range(3,160,2):
        for x,y,z in triples(n):
            general(n,x,y,z)
            counts["ordered sizes"]+=1
            for Q in divs(n):
                if Q==1 or gcd(Q,n//Q)!=1:
                    continue
                for xyz in set(permutations((x,y,z))):
                    mixed(n,Q,*xyz,counts)
    print(counts)
    print("OK")
