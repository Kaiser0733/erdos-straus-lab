"""Exact samples for the root-index note; not the proof. Python 3.9+, no -O."""
from math import factorial
from collections import Counter
assert __debug__


def parts(j):
    R=factorial(j)
    rho=1
    while R%(3*rho)==0:
        rho*=3
    return R,rho


def witness(B,j,full=False):
    assert B>0 and B%2==0 and B%7 in (2,3,4,5)
    R,rho=parts(j)
    Z=pow(B,R//rho,7)
    assert Z in (2,4)
    d=rho if Z==4 else 5*rho
    assert d>1 and d%2 and R%d==0
    assert (R//d)%8==0 and pow(B,R//d,7)==4
    if full:
        Y=B**(R//d)
        n=1+15*(B**R)
        assert Y**d==B**R
        F=15*(Y+1)
        b,r=divmod(n+14,F)
        m,s=divmod(n+F,56)
        assert not r and not s
        x,y,z=n*b*m,14*m,14*b*m
        assert 0<y<z<x and 4*x*y*z==n*(x*y+x*z+y*z)
    if Z==2:
        for a in (0,1,2):
            e=(2**a)*rho
            assert R%e==0
            w=pow(B,R//e,7)
            t=pow(w,2**a,7)
            assert t==2
            factors=[(t+1)%7]
            value=1
            while value<rho:
                factors.append((t*t-t+1)%7)
                t=pow(t,3,7)
                value*=3
            assert factors[:2]==[3,3] and set(factors[2:])<={1}
            residues={1}
            for f in factors:
                residues|={f*x%7 for x in residues}
            assert residues=={1,2,3}
    return d//rho


if __name__=='__main__':
    ratios=Counter()
    full=0
    for B in (2,4,10,12,16,18,30):
        for j in range(5,101):
            ratios[witness(B,j,j<=8)]+=1
            full+=int(j<=8)
    assert set(ratios)=={1,5}
    print('Working-index ratios:',dict(ratios))
    print('Full integer triples:',full,'PASS')
