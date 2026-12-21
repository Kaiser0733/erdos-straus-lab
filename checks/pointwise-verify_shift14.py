"""Arithmetic audit for the shift-14 note. Standard library, no -O.

Samples are not the proof. The proof uses the companion note, and
verify_smooth64.py with smooth64.json for the u=6 edge.
"""
from math import gcd, isqrt
from itertools import product
assert __debug__


def prime(p):
    return p >= 2 and all(p % k for k in range(2, isqrt(p)+1))


def triple(n,x,y,z):
    assert min(x,y,z)>0 and len({x,y,z}) == 3
    assert 4*x*y*z == n*(x*y + x*z + y*z)


def shift(n,f,rule):
    b,r=divmod(n+14,f)
    assert not r
    if rule=='T':
        d,r=divmod(n+f,56)
        assert not r
        triple(n,n*b*d,14*d,14*b*d)
    else:
        assert rule=='O'
        m,r=divmod(f+1,56)
        assert not r
        triple(n,14*m*b,14*n*m,n*m*b)


def check(x):
    n=1+60*x**4
    if x%2:
        k=(n+3)//8
        triple(n,2*k,n*k,2*n*k)
    elif x%7 in (1,6):
        K=(n+7)//4
        d=K//2
        assert d>0 and (4*d+1)%7==0 and K*K%d==0
        triple(n,K,(n*K+n*n*d)//7,(n*K+K*K//d)//7)
    elif x%7 in (3,4):
        K=(n+7)//4
        t=(K+1)//7
        triple(n,K,n*t,n*t*K)
    elif x%7 in (2,5) and x%4==0:
        if x%7==5:x=-x
        A,B=2*x*x-2*x+1,2*x*x+2*x+1
        shift(n,15*A,'T')
        shift(n,15*B,'O')
    else:
        return 0
    return 1


def chi(t):
    assert gcd(t,14)==1
    return (1 if t%8 in (1,7) else -1)*(1 if t%7 in (1,2,4) else -1)


def barrier():
    units=[a for a in range(56) if gcd(a,14)==1]
    for a,b in product(units,repeat=2):
        assert chi(a*b)==chi(a)*chi(b)
    for u in units:
        if u%8==1 and u%7 in (1,2):assert chi(u)==1
        if u%8==7 and u%7 in (5,6):assert chi(u)==-1
    assert 1800**2+1==1741*1861
    assert 1800==2**3*3**2*5**2
    for q in (3,5,1741,1861):
        assert prime(q) and chi(q)==1
    for p in range(3,101,2):
        if not prime(p):continue
        x=30*1800**((p-1)//2)
        assert x%7==2 and x%4==0
        n=1+15*1800**(2*p)
        assert n==1+60*x**4 and check(x)==1
        A,B=2*x*x-2*x+1,2*x*x+2*x+1
        assert gcd(A,B)==1 and chi(A)==chi(B)==-1
        assert A*B==1800**(2*p)+1
        for r in (1,2,p,2*p):
            y=1800**(2*p//r)
            assert y**r==1800**(2*p) and y%8==0 and y%7==1
        if p==3:
            assert (x,n,A,B)==(54000,510183360000000000001,5831892001,5832108001)
            for factor,q in ((A,1249),(B,3349861)):
                assert prime(q) and chi(q)==-1 and factor%q==0
                assert next(k for k in range(1,13) if pow(1800,k,q)==1)==12
    print('Character, fixed primes, example, and odd primes through 100: PASS')


if __name__=='__main__':
    total=sum(check(x) for x in range(1,20001))
    print('Covered hand-proof samples 1 through 20000:',total)
    barrier()
