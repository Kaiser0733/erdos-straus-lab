"""Reproduce small examples for the Linnik progression; Python stdlib only."""
from fractions import Fraction
from math import isqrt, lcm

def prime(p):
    return p == 2 or (p > 2 and p%2 and all(p%d for d in range(3,isqrt(p)+1,2)))

def check(H, expected):
    M = lcm(*range(1,H+1))
    A = B = M-1
    R = A*B-1
    p = 2*R-A
    while not prime(p):
        p += 2*R
    assert p == expected and p%M == 1 and p > R
    assert all(pow(r,(p-1)//2,p)==1 for r in range(2,H+1) if prime(r))
    C, w = (p+A)//R, (M-2)//2
    assert C >= 2 and C*R-A == p
    assert R == B*A-1 and pow(R,(p-1)//2,p) == p-1
    assert (p+1)%w == 0 and pow(w,(p-1)//2,p) == p-1
    j,d = (p+1)//w, (w+1)//4
    h,b = R//4, B*C-1
    TypeI = h*C, h*C*b, p*h*b
    TypeII = d*j, p*d, p*d*j
    for row in (TypeI,TypeII):
        assert len(set(row))==3
        assert sum(Fraction(1,u) for u in row)==Fraction(4,p)
    print(H,p,TypeI,TypeII)

for H,p in ((8,2814841),(9,12688201),(11,4610030041)):
    check(H,p)
