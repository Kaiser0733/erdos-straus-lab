"""Exhaustive ordinary/mixed level test on prime inputs p=1 mod 4.
Standard library only. Run without -O. Optional: python3 diagnostic.py p cap.
No factorization timeout/incomplete-search outcome is reported as a negative.
"""
from math import prod, gcd
from functools import lru_cache
import sys
if not __debug__:
    raise RuntimeError("Run without -O: this checker uses assert.")

@lru_cache(maxsize=5000)
def factor(n):
    if n<1: raise ValueError(n)
    out=[]
    d=2
    while d*d<=n:
        e=0
        while n%d==0:
            n//=d; e+=1
        if e: out.append((d,e))
        d=3 if d==2 else d+2
    if n>1: out.append((n,1))
    return tuple(out)

@lru_cache(maxsize=5000)
def divisors(n):
    out=[1]
    for q,e in factor(n):
        out=[d*q**i for d in out for i in range(e+1)]
    return tuple(sorted(out))

def halfsquare(K):
    return prod(q**(e//2) for q,e in factor(K))

def residues(p,K,mode,D=None):
    if D is None: D=halfsquare(K)
    assert K%(D*D)==0
    G=4*K//D
    if mode=="O":
        V=4*K*p+1; target=(-1)%G
    elif mode=="M":
        V=4*K+1; target=(-p)%G
    else: raise ValueError(mode)
    return tuple((r,V//r) for r in divisors(V) if r%G==target)

def reconstruct(p,K,mode,qr,D=None):
    if D is None: D=halfsquare(K)
    m=K//(D*D); G=4*m*D
    q,r=qr
    if mode=="O":
        assert (q+1)%G==(r+1)%G==0
        a,b=(q+1)//G,(r+1)//G
        ds=(m*a*b,p*m*D*a,p*m*D*b)
        g=gcd(a,b)
        assert D%g==0
    elif mode=="M":
        assert (p+q)%G==(p*r+1)%G==0
        A,B=(p+q)//G,(p*r+1)//G
        ds=(m*A*B,m*D*A,p*m*D*B)
        g=gcd(D,B)
        assert A%g==0
    else: raise ValueError(mode)
    x,y,z=ds
    assert min(ds)>0 and len(set(ds))==3 and 4*x*y*z==p*(x*y+x*z+y*z)
    assert (m*g*g)*(D//g)**2==K
    return ds

def first(p,cap,mode):
    for K in range(1,cap+1):
        F=residues(p,K,mode)
        if F:
            return (K,halfsquare(K),F,reconstruct(p,K,mode,F[0]))
    return None

def bruteO(p,K):
    S=set()
    # Direct underlying a,b search for low-height comparison; not used for
    # the large witness below. Symmetry lets us scan a<=b.
    for D in divisors(halfsquare(K)):
        m=K//(D*D); G=4*m*D
        V=4*K*p+1
        a=1
        while (G*a-1)**2<=V:
            q=G*a-1
            num=p*D+a
            if num%q==0:
                b=num//q
                S.update({(q,G*b-1),(G*b-1,q)})
            a+=1
    return S

def bruteM(p,K):
    S=set()
    for D in divisors(halfsquare(K)):
        m=K//(D*D); G=4*m*D
        # f runs over its arithmetic progression, and Q>=3.
        f=(-p)%G
        if f==0: f=G
        while 3*f<=4*K+1:
            if (4*K+1)%f==0:
                Q=(4*K+1)//f
                if Q%4==3:
                    A=(p+f)//G
                    B=(p*Q+1)//G
                    assert A*Q==D+B and 4*m*D*B-1==p*Q
                    S.add((f,Q))
            f+=G
    return S

def qmin(p,limit):
    for q in range(3,limit+1,4):
        W=(q+1)//4
        for D in divisors(W):
            for a in divisors(W//D):
                m=W//(a*D)
                if (p*D+a)%q==0:
                    return q,m,a,D,(p*D+a)//q,m*D*D
    return None


def first_denominator(p,capshift):
    # Complementary factor formulation with p^2 already removed in O.
    for dshift in range(3,capshift+1,4):
        x=(p+dshift)//4
        for mode in ("O","M"):
            t=p if mode=="M" else 1
            for d in divisors(x*x):
                y0=t*x+d
                z0=t*x+t*t*(x*x//d)
                if y0%dshift or z0%dshift:continue
                fac=1 if mode=="M" else p
                y,z=fac*(y0//dshift),fac*(z0//dshift)
                if min(y,z)<x:continue
                assert min(y,z)>0 and len({x,y,z})==3
                assert 4*x*y*z==p*(x*y+x*z+y*z)
                return dshift,mode,(x,y,z)
    return None

def verify_witness():
    p=1726201
    assert p%840==1 and factor(p)==((p,1),)
    print("witness prime",p,"p+1",factor(p+1))
    O=first(p,144,"O"); M=first(p,302,"M")
    assert O==(144,12,((22991,43247),(43247,22991)),
               (431579,9922203348,18663685212))
    assert M==(302,1,((31,39),),(24050727340,431558,29052756882460))
    print("first ordinary",O)
    print("first mixed",M)
    assert factor(4*144*p+1)==((59,1),(83,1),(277,1),(733,1))
    assert all(len(factor(d))>1 for d,_ in O[2])
    assert not residues(p,144,"O",D=1)
    assert qmin(p,239)==(239,6,2,5,36113,150)
    assert M[0]<p
    print("q_min",qmin(p,239))
    X=first_denominator(p,23)
    assert X==(23,"O",(431556,32390435564,873642925641099))
    print("least denominator",X)
    # The orientation f=39 rather than 3 is indispensable for this level.
    assert residues(179201401,29,"M")==((39,3),)
    assert factor(179201401)==((179201401,1),)
    cases=0
    for P in range(5,260,4):
        if factor(P)!=((P,1),): continue
        for K in range(1,128):
            assert set(residues(P,K,"O"))==bruteO(P,K),(P,K,"O")
            assert set(residues(P,K,"M"))==bruteM(P,K),(P,K,"M")
            for ch in ("O","M"):
                for qr in residues(P,K,ch): reconstruct(P,K,ch,qr)
            cases+=1
    print("direct parameter comparison cases per mode",cases)

if __name__=="__main__":
    if len(sys.argv)==1:
        verify_witness()
    else:
        p,cap=map(int,sys.argv[1:])
        if p<5 or p%4!=1 or cap<1 or factor(p)!=((p,1),):
            raise ValueError("Need a prime p = 1 mod 4 and a positive level bound")
        for channel in ("O","M"):
            print(channel,first(p,cap,channel) or "No witness at levels 1 through "+str(cap))
