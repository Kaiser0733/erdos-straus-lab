"""Independent residue coverage of the quartic T boundary (case 4c)."""
from collections import Counter
R=128
INF=1000

def v2(q,mod=R):
    q %= mod
    return INF if not q else ((q&-q).bit_length()-1)

def cls(q):
    vv=v2(q)
    if vv>4:return None
    return vv,(q//(1<<vv))%8

def mul(i,j,c=1):
    if i is None or j is None:return None
    return (i[0]+j[0], (i[1]*j[1]*c)%8)

def sq(i):
    return i is not None and i[0]%2==0 and i[1]==1

def hs(a,b):
    if sq(a) or sq(b):return 1
    if a is None or b is None:return None
    x,u=a; y,v=b
    w=((u-1)*(v-1)//4+x*(v*v-1)//8+y*(u*u-1)//8)%2
    return [-1,1][w==0]

stats=Counter()
for s in range(1,R,2):
    for b in range(0,R,2):
        for c in range(0,R,2):
            small=(b+c)%4==2
            if small and not ((b%4==2 and not c%64) or (c%4==2 and not b%16)):
                continue
            if not small and (b%4 or c%4):continue
            I=pow(b+c-s*s,-1,R)
            g=s*(c-b)*I%R
            h=(b*c-pow(15,-1,R))*I%R
            j=2*h-g*g;rho=15*g*j;sigma=1+15*h*(h-g*g)
            if ((s-g)*sigma+rho*(b-h-g*(s-g)))%R:continue
            z=15*(j+g*s-2*b)*(s*s-g*g)
            if small and v2(z)<2:continue
            if not small:assert v2(z)==1
            X=s+b+1;Y=1-s+c;F=15*X*Y-16
            A=mul(cls(X),cls(z),-1)
            B=mul(cls(Y),cls(z),-15)
            C=cls(-F)
            sa,sb=hs(A,C),hs(B,C)
            assert 1 in (sa,sb) and -1 not in (sa,sb),(s,b,c,z,X,Y,F,sa,sb)
            if small:stats["small square -F" if sq(C) else "small sign"]+=1
            else:
                T=A if v2(X)==1 else B
                assert hs(T,C)==1
                stats["large square first" if sq(T) else "large sign"]+=1
assert stats == {"small square -F":1600,"small sign":960,"large square first":5120,"large sign":3072}
print(stats)


import sys
if '--symbolic' in sys.argv:
    import sympy as S
    p,u=S.symbols('p u')
    Z=1+(p*p-2)*u+u*u
    Zp=(1-p*p-u)**2+p*p*u
    H=p*(p*p-2+2*u)*(p-1+u)-Z*(p-1)
    J=S.expand(Z*Zp-H*H)
    assert S.expand(J.subs(u,0)+p*(p-2)*(p*p-1)**3)==0
    assert S.expand(J.subs(p,2)+8*u*(u+1)**3)==0
    assert S.expand(J.coeff(u,1)+p*(5*p**5-10*p**4-8*p**3+18*p*p+2*p-8))==0
    print('3 symbolic J identities verified')
    print(S.factor(J.subs(u,0)))
    print(S.factor((J-J.subs(u,0)-J.subs(p,2)).factor()))
    g,h,T=S.symbols('g h T')
    j=2*h-g*g;t=15*h*h;L=15*j*j;rho=15*g*j;sigma=1+15*h*(h-g*g)
    K=(t-1)**2+L;om=2*(1-t)+L;Kp=K+L*om
    assert S.expand(S.rem(1+15*T**4,T*T+g*T+h,T)-rho*T-sigma)==0
    assert S.expand(sigma*sigma-g*rho*sigma+h*rho*rho-K)==0
    assert S.expand(2*sigma-g*rho-om)==0
    assert S.expand(Kp-((t-1-L)**2+L))==0
    Q=T*T+g*T+h
    assert S.rem((rho*T+sigma)*(rho*T+g*rho-sigma)+K,Q,T)==0
    assert S.expand(S.rem(-(rho*T+sigma)**2,Q,T)+rho*om*T-K+om*sigma)==0
    print('6 remainder, norm and positivity identities verified')
