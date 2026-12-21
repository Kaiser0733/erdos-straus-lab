# Plain Python 3.8+. No external libraries, floats or input data.
from fractions import Fraction as F
from math import isqrt

def divisors(c,d,q):
    out = [1]
    k = (c*d).bit_length()-1
    assert c*d == 1<<k
    while q%2==0:
        q//=2
        k+=2
    p = 3
    while p*p <= q:
        e = 0
        while q%p==0:
            q//=p
            e+=1
        if e:
            out=[a*p**j for a in out for j in range(2*e+1)]
        p+=2
    if q>1:
        out=[a*m for a in out for m in (1,q,q*q)]
    for a in out:
        for j in range(k+1):
            yield a<<j

def unitpairs(r, c, d):
    # 1/(X/c)+1/(Y/d)=p/q gives (pX-cq)(pY-dq)=cdq^2.
    p,q = r.numerator,r.denominator
    for z in divisors(c,d,q):
        if (z+c*q)%p:
            continue
        w = c*d*q*q//z
        if (w+d*q)%p:
            continue
        yield F((z+c*q)//p,c), F((w+d*q)//p,d)

def triples(C):
    for i in range(3):
        j,k = (i+1)%3, (i+2)%3
        for M in range(4*C[i]+1,12*C[i]+1):
            if i==0 and (M%4!=0 if C[0]==1 else M%2==0):
                continue
            if i==1 and (M%16!=8 if C[0]==1 else M%4!=2):
                continue
            u = F(M,C[i])
            for x,y in unitpairs(F(1,4)-1/u,C[j],C[k]):
                if x<u or y<u:
                    continue
                D = [None]*3
                D[i],D[j],D[k] = u,x,y
                a,b,c = D
                if C[0]==1:
                    if a%4 or b%16!=8:
                        continue
                else:
                    if 4*a%2!=1 or b%4!=2 or c%8!=4:
                        continue
                yield a,b,c

def obstruction(a,b,c):
    assert 1/a+1/b+1/c == F(1,4)
    E = 4*a-16
    U = a*b/c
    for p in range(7,200):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        if (E.denominator*U.denominator*(16*U.denominator+4*U.numerator))%p==0:
            continue
        e = E.numerator*pow(E.denominator,-1,p)%p
        t = 4*U.numerator*pow(U.denominator,-1,p)%p
        def poly(x):
            X = (15*x**3-1)%p
            return (e**3+3*e**2*(15*x*x+1)+3*e*(15*x-1)*X+16*X**2-t*X*(e-X))%p
        if all(poly(x) for x in range(p)):
            return p
    raise AssertionError((a,b,c))

for scales in [(4,1,1),(1,1,2**16)]:
    candidates = set(triples(scales))
    print(scales,len(candidates),max(obstruction(*D) for D in candidates),flush=True)