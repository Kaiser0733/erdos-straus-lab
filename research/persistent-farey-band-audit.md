# Independent low-height checks for the mixed transition band
16 December 2026, 10:02 IST. Companion to revision 2 of the mixed-band note. The computations below do not certify any asymptotic estimate.

## Separate checked counterexample to a tempting shortcut

One cannot assume that the first coordinates of a reduced representation are coprime or that the first coordinate has a prime divisor of useful size. The primitive mixed data
  p=2,173,081, m=38, D=44, f=519, Q=567, a_original=325, b_original=184231
have p≡1 mod 840 and p+1=2·41·26501, so p lies in the sifted hard set P. The matrix [[7,3],[3,23]] on U=(−8,−1), V=(−4,5) has determinant 152=4m, cross term 1, norms 519 and 567, and |det(U,V)|=44. It is already reduced. The first coordinates have gcd 4 and −8 has no odd prime divisor. Even the shear r=3 leaves gcd 11, though r=5 makes the first coordinates −13 and 21. The three exact denominators are (2275252850,543400,669383336908792). These are checked in hard_example, including elementary primality tests. This is a counterexample to the coordinate shortcut, not to the conclusion of the averaged shear lemma or the Erdős–Straus conjecture.

## What the executable checks

Save the fenced Python block as check_farey_band.py and run python3 check_farey_band.py, with assertions enabled. Standard library only; all computations use integers. The code uses two different finite fields for each set of small moduli, with primitive roots of the exact required order. It avoids complex floating-point comparisons and removes square roots by using S_n=√n K_n. The direct side counts (5) by solving for β modulo q=ac. Its finite Fourier expansion (6) therefore has multiplier q^(−2), rather than q^(−3/2), for the two unnormalized sums. The two wrong-form controls transpose a,c in the dual congruence or reverse the tγ sign, respectively. The first control actually caught an orientation typo in the first draft. The required congruence is ax+cy+tγ≡0 mod q.

The second suite checks CRT splitting for K, preservation of the coset under a shift with ℓ|r, invariance of the ℓ-factor, the local autocorrelation identity behind (8) for every frequency, the exact finite analogue of the double completion in (9) on a common torus, and the grid multiplicity gcd(a₀a,t), including multiplicities above one. Shifts here are enumerated at low height, not estimated by the large-H geometry-of-numbers lemma. The direct and Fourier sides are constructed separately.

Expected output from the executed code:

    Fourier 56 swapped failures 56 sign failures 56
    Shifts 96 grid multiplicities [1, 2, 3, 4, 8]

“Failures” are intentional negative controls: all 56 correct Fourier identities and 96 translated cases pass. These are finite-field spot checks on a rigorous algebraic identity; they do not certify it for all moduli, nor do they prove the logarithmic savings in (1).

```python
# Python 3.9+, standard library only. No files, network, random state or floats.
from math import gcd, isqrt, lcm
from random import Random

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

def hard_example():
    p,m,D,f,Q,a,b = 2173081,38,44,519,567,325,184231
    assert prime(p) and p % 840 == 1
    assert p+1 == 2*41*26501 and all(prime(n) and n%4==1 for n in (41,26501))
    assert f*Q == 4*m*D*D+1 and p+f == 4*m*D*a and b == Q*a-D
    assert gcd(b,D)==1 and gcd(a,D)==1
    x,y,z = m*a*b,m*D*a,p*m*D*b
    assert (x,y,z)==(2275252850,543400,669383336908792)
    assert 4*x*y*z==p*(x*y+x*z+y*z)
    U,V=(-8,-1),(-4,5)
    def M(r,s):
        return 7*r[0]*s[0]+3*(r[0]*s[1]+r[1]*s[0])+23*r[1]*s[1]
    assert (M(U,U),M(U,V),M(V,V))==(f,1,Q) and 7*23-9==4*m
    assert abs(U[0]*V[1]-U[1]*V[0])==D and abs(U[0]) == 2**3
    assert [gcd(U[0]+r*U[1],V[0]+r*V[1]) for r in (0,3,5)]==[4,11,1]

# Exact additive characters in a prime field with a primitive N-th root.
def chars(N, lower):
    P = (lower//N+1)*N+1
    while not prime(P): P += N
    for g in range(2,P):
        z=pow(g,(P-1)//N,P)
        tab=[pow(z,i,P) for i in range(N)]
        if len(set(tab))==N: break
    assert pow(z,N,P)==1 and len(set(tab))==N
    def e(n,x):
        assert N%n==0
        return tab[(x%n)*(N//n)]
    # Unnormalized sums S_n=sqrt(n)*K_n: the formula (6) multiplier is q^(-2).
    def S(n,u,v):
        return sum(e(n,u*pow(z,-1,n)+v*z) for z in range(n) if gcd(n,z)==1)%P
    def FT(w):
        n=len(w)
        return [sum(val*e(n,-i*k) for i,val in enumerate(w))%P for k in range(n)]
    return P,e,S,FT

def identity(a,c,sig,lower):
    q=a*c
    assert gcd(a,c)==1
    P,e,S,FT=chars(q,lower)
    R=Random(100000*a+1000*c+sig)
    B,E,Z,G=([R.randrange(-4,5) for _ in range(q)] for i in range(4))
    ic,ia=pow(c,-1,a),pow(a,-1,c)
    # Direct and independent side: solve (5) in beta by CRT for each b,d,gamma.
    lhs=0
    for b in range(q):
        if gcd(b,a)!=1: continue
        ib=pow(b,-1,a)
        for d in range(q):
            if gcd(d,c)!=1: continue
            ld=pow(d,-1,c)
            for g in range(q):
                u=ic*(sig*ib-g*d)%a
                v=ia*(sig*ld-g*b)%c
                beta=(c*ic*u+a*ia*v)%q
                lhs+=B[b]*E[d]*Z[beta]*G[g]
    # Exact finite Fourier transform of (6), using periodic weights of period q.
    BB,EE,ZZ=FT(B),FT(E),FT(Z)
    rhs=wrong=reversed_sign=0
    for t in range(q):
        X=[BB[x]*S(a,-sig*t*ic*ic,x*ic)%P for x in range(q)]
        Y=[EE[y]*S(c,-sig*t*ia*ia,y*ia)%P for y in range(q)]
        X0=[sum(X[x::c])%P for x in range(c)]
        Y0=[sum(Y[y::a])%P for y in range(a)]
        for g in range(q):
            rhs+=G[g]*ZZ[-t]*X0[-t*g*ia%c]*Y0[-t*g*ic%a]
            reversed_sign+=G[g]*ZZ[-t]*X0[t*g*ia%c]*Y0[t*g*ic%a]
            # Wrong c*x+a*y in place of a*x+c*y uses swapped moduli.
            wrong+=G[g]*ZZ[-t]*sum(X[(-t*g*ic%a)::a])*sum(Y[(-t*g*ia%c)::c])
    assert (lhs*q*q-rhs)%P==0, (a,c,sig,P)
    return int((lhs*q*q-wrong)%P!=0),int((lhs*q*q-reversed_sign)%P!=0)

def shifts(a,c,t,ell,j,sig,lower):
    # Verify CRT splitting, coset translation and both local and double completion.
    q=a*c
    a0=a//ell
    assert a==ell*a0 and prime(ell) and a0>1 and gcd(a0,ell)==gcd(a,c)==gcd(t,ell)==1
    N=lcm(q,t)
    P,e,S,FT=chars(N,lower)
    R=Random(a*111+c*77+t+sig)
    ic,ia=pow(c,-1,a),pow(a,-1,c)
    u,v=-sig*t*ic**2,ic
    u0,v0=u*pow(ell,-1,a0),v*pow(ell,-1,a0)
    up,vp=u*pow(a0,-1,ell),v*pow(a0,-1,ell)
    u1,v1=-sig*t*ia**2,ia
    for x in range(a):
        assert S(a,u,v*x)==S(ell,up,vp*x)*S(a0,u0,v0*x)%P
    r,s=min(((r,s) for r in range(ell,ell*c+1,ell) for s in range(-a*ell,a*ell+1)
             if (a*r+c*s)%t==0 and s!=0 and gcd(r,a0)==gcd(s,c)==1),
            key=lambda z: (max(abs(z[0]),abs(z[1])),abs(z[0])+abs(z[1])))
    assert all(S(ell,up,vp*x)==S(ell,up,vp*(x+r)) for x in range(ell))
    T=lcm(a0,c,t)
    grid=sorted((a*a0*k)%t for k in range(t))
    g=gcd(a*a0,t)
    assert grid==[g*(h//g) for h in range(t)]
    def corr(n,U,V,h):
        # Unnormalized S is real in the complex model: z -> -z negates the phase.
        vals=[S(n,U,V*x) for x in range(n)]
        raw=[vals[x]*vals[(x+h)%n]%P for x in range(n)]
        for nu in range(n):
            L=sum(raw[x]*e(n,nu*x) for x in range(n))
            lam=nu*pow(V,-1,n)%n
            W=n*sum(e(n,U*pow(z,-1,n)-U*pow(z+lam,-1,n)-V*h*(z+lam))
                    for z in range(n) if gcd(z,n)==gcd(z+lam,n)==1)
            assert (L-W)%P==0
        return [raw[(x+h)%n] for x in range(n)]
    C= corr(a0,u0,v0,r)
    D= corr(c,u1,v1,s)
    XC,YD=FT(C),FT(D)
    B,E=([R.randrange(-4,5) for _ in range(T)] for j0 in range(2))
    BB,EE=FT(B),FT(E)
    LHS=0
    coset=set()
    for x in range(T):
        for y in range(T):
            if (a*x+c*y-j*q)%t==0:
                LHS+=B[x]*E[y]*C[x%a0]*D[y%c]
                coset.add((x,y))
    assert len(coset)==T*T//t
    assert coset=={((x+r)%T,(y+s)%T) for x,y in coset}
    RHS=0
    for k in range(t):
        X=sum(XC[z]*BB[(-z*(T//a0)-k*a*(T//t))%T] for z in range(a0))
        Y=sum(YD[z]*EE[(-z*(T//c)-k*c*(T//t))%T] for z in range(c))
        RHS+=X*Y*e(t,-k*j*q)
    assert (LHS*t*a0*c-RHS)%P==0
    return (r,s),g
hard_example()
cases=[(2,3),(3,4),(5,2),(4,7),(6,5),(5,8),(3,11),(6,7),(10,3),(15,4),(7,12),(8,9),(9,10),(14,5)]
nr=[identity(a,c,sig,base) for a,c in cases for sig in (-1,1) for base in (10**6,10**7)]
print("Fourier",len(nr),"swapped failures",sum(x for x,y in nr),"sign failures",sum(y for x,y in nr))
sets=[(6,5,7,3),(6,5,10,3),(10,3,9,5),(15,4,6,5),
      (14,3,4,7),(21,4,5,7),(20,3,8,5),(12,5,10,3)]
results=[shifts(a,c,t,ell,j,sig,base) for a,c,t,ell in sets
         for j in (0,1,2) for sig in (-1,1) for base in (10**6,10**7)]
print("Shifts",len(results),"grid multiplicities",sorted(set(g for (r,s),g in results)))
```
