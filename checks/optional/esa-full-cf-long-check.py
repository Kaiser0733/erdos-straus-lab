"""Reproduce four prime Full Type II witnesses with exact stdlib arithmetic."""
from fractions import Fraction
from math import isqrt, gcd
def prime(n):
    return n==2 or (n>2 and n%2 and all(n%d for d in range(3,isqrt(n)+1,2)))
def hj(n,d):
    row=[]
    while d:
        t=(n+d-1)//d
        row.append(t)
        n,d=d,t*d-n
    assert n==1
    return row
for a,p,q,e,c in [
 (2,881,23,39,3),
 (4,1753,79,23,5),
 (128,1981921,66047,31,129),
 (1024,2206330849,71307263,31,17409),
]:
    b=e*c-a
    m=(c-1)//a
    assert prime(p) and prime(q) and p%8==1
    assert p==e*q-4*a*a and q==4*a*c-1 and c==m*a+1
    assert all(gcd(u,v)==1 for u,v in [(a,b),(a,c),(b,c)])
    assert b*q-p*c==a and a*c==(q+1)//4
    X,Y,Z=a*b,p*a*c,p*b*c
    assert sum(Fraction(1,u) for u in (X,Y,Z))==Fraction(4,p)
    assert pow(q,(p-1)//2,p)==p-1
    assert hj(p,q)==[e,m+1]+[2]*(a-1)+[5,a]
    print(p,q,a+3,(X,Y,Z))
