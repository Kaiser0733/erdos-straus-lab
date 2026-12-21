"""Exact square-core exclusions for eight checked primes.

No factor library. This is not a scan of the full interval that found the examples.
"""
from math import isqrt
if not __debug__: raise RuntimeError("Run without -O.")

def pair_divisors(n):
    for t in range(1,isqrt(n)+1):
        if n%t==0:
            yield t
            if t!=n//t: yield n//t

def core_at(p,m):
    # An ordinary split can be oriented with a<b; that forces 4ma²<p.
    for a in range(1,isqrt((p-1)//(4*m))+1):
        v=p+4*m*a*a; w=4*m*a
        for q in pair_divisors(v):
            if (q+1)%w: continue
            D=(q+1)//w; Q=v//q
            assert (p+Q)%w==0
            b=(p+Q)//w
            if b<a: continue
            x,y,z=m*a*b,p*m*D*a,p*m*D*b
            assert len({x,y,z})==3 and min(x,y,z)>0
            assert 4*x*y*z==p*(x*y+x*z+y*z)
            return (m,a,b,D,q,(x,y,z))
    return None

EXAMPLES=[(3361,5),(31081,3),(291481,2),(1093681,2),
          (1312921,2),(2084041,2),(2476321,2),(3622081,2)]

for p,m in EXAMPLES:
    assert tuple(pair_divisors(p))==(1,p) and p%840==1
    for t in range(1,m): 
        if all(t % (u*u) for u in range(2,isqrt(t)+1)):
            assert core_at(p,t) is None,(p,t)
    wit=core_at(p,m)
    assert wit is not None
    print(p,"minimal ordinary squarefree core",m,"witness",wit)
