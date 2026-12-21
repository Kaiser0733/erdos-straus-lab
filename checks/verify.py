"""Exact, standard-library checks. Not a search for counterexamples to the full conjecture."""
from math import gcd, isqrt

def exact(n, triple):
    a,b,c=triple
    assert min(triple)>0 and len(set(triple))==3, (n,triple)
    assert 4*a*b*c==n*(a*b+a*c+b*c), (n,triple)
    return tuple(sorted(triple))

def lift(n, q, a, D):
    assert (q+1)%(4*a*D)==0 and (D*n+a)%q==0
    m=(q+1)//(4*a*D)
    b=(D*n+a)//q
    return exact(n,(m*a*b,n*m*D*a,n*m*D*b))

def proth(t):
    n=3*2**t+1
    if t==0:
        return exact(n,(2,3,6))
    for small, example in [(5,(2,4,20)),(7,(2,15,210)),(61,(16,488,976))]:
        if n%small==0:
            return exact(n,tuple(d*(n//small) for d in example))
    if n%4==3:
        a=(n+1)//4
        w=n*a
        return exact(n,(a,w+1,w*(w+1)))
    if n%8==5:
        return lift(n,(n+1)//2,1,1)
    if n%7==6:
        return lift(n,7,1,1)
    if n%5==2:
        return lift(n,(2*n+1)//5,1,2)
    if n%5==3:
        return lift(n,(n+2)//5,2,1)
    assert t%4==0
    z=2**(t//4)
    a=z*z//2-z+1
    b=z*z//2+z+1
    k=3*a*b
    d={1:b,3:a,4:k,5:9*a*a*b,6:9*a*b*b,7:k,8:b,10:a}[z%11]
    assert 4*k==n+11 and d%11==8 and k*k%d==0
    assert n*(k+n*d)%11==0 and (n*k+k*k//d)%11==0
    return exact(n,(k,n*(k+n*d)//11,(n*k+k*k//d)//11))

def factor_polys(y):
    A=y+1
    C=(y**5+1)//A
    F=(y**3+1)//A
    G=(y**15+1)//(A*C*F)
    assert A*C*F*G==y**15+1
    return (3*A*C*G,3*C*G,3*C,3*F,A*G,2*F,A*C,C,6*F,3*A*F,
            3*F*C,3*A*F*G,3*C,2*F*G,A,2*F,3*G,2*A,3*A,6*A)

def adaptive(B,u):
    assert B>0 and u>0 and u%15==0 and B%23 not in (0,1,22)
    e=u//15
    while e%11==0:
        e//=11
    y=B**e
    n=24*B**u+1
    k=(n+23)//4
    m=factor_polys(y)[y%23-2]
    assert k%m==0 and m%23==17
    a=k//m
    assert (n+a)%23==0
    b=(n+a)//23
    return exact(n,(k,k*b,n*m*b))

def prime_trial(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))

def divisors(n):
    ds=set()
    for d in range(1,isqrt(n)+1):
        if n%d==0:
            ds.update((d,n//d))
    return ds

def normalized(p,k):
    a=max(d for d in range(1,isqrt(k)+1) if k%(d*d)==0)
    f=k//(a*a)
    mod=4*a*f
    n=4*k*p+1
    out=set()
    for D in divisors(n):
        if D%mod==mod-1:
            assert (n//D+1)%mod==0
            b=(D+1)//mod
            c=(n//D+1)//mod
            out.add(exact(p,(f*b*c,p*f*a*b,p*f*a*c)))
    return out

def main():
    assert [len(normalized(582961,k)) for k in range(1,8)]==[0,0,0,0,0,0,1]
    assert prime_trial(582961)
    assert normalized(582961,7)=={(146790,20403635,17114569038)}
    for t in range(241):
        proth(t)
    for y in range(2,22):
        m=factor_polys(y)[y-2]
        assert m%23==17 and 6*(y**15+1)%m==0
    for u,ws in [(15,(2,2,2)),(165,(5,2,2))]:
        n=24*455**u+1
        assert 455**u>isqrt(n)
        for q,w in zip((5,7,13),ws):
            assert pow(w,n-1,n)==1 and gcd(pow(w,(n-1)//q,n)-1,n)==1
        adaptive(455,u)
    print("All exact checks passed: 241 Proth terms, 20 adaptive residues,")
    print("42- and 440-digit prime certificates, and seven scales of p=582961.")
if __name__=="__main__":
    main()
