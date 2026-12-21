# Independent exact certificate for a fourth-root T local pole at three.
from sympy import symbols, Rational, Poly, cancel, fraction, rem, expand
h,X,t=symbols('h X t')
f=256-642944*h-112140*h**2-2160*h**3
C=1-9*h
a,b,L=1,-25,12
u,d,c=Rational(2*a,L),Rational(2*b,L),4*C/L**2
eta=cancel(u*(u*u+d*d-6*c)/(4*c))
x1,x2=(u+d)/2,(u-d)/2
r1,r2=cancel(x1+eta),cancel(x2+eta)
s1,s2=cancel(c+eta*x1),cancel(c+eta*x2)
H1,H2=cancel(r1*(r1*r1-2*s1)),cancel(r2*(r2*r2-2*s2))
la,mu=cancel(-1/(15*d*c*H2)),cancel(1/(15*d*c*H1))
alp=la*(X*X-r1*X+s1)
bet=mu*(X*X-r2*X+s2)
g2=cancel(15*(1/la+1/mu));g1=cancel(15*(r1/la+r2/mu));g0=cancel(15*((r1*r1-s1)/la+(r2*r2-s2)/mu))
gam=g2*X**2+g1*X+g0
P=1+15*X**4
expr=Poly(P*(alp+bet)+1-alp*bet*gam,X)
for cf in expr.all_coeffs():
 n,dn=fraction(cancel(cf))
 assert rem(n,f,h)==0
 assert rem(dn,f,h)!=0
print('Exact polynomial identity checked modulo f')

def v3(r):
 if not r: return 10000
 n,dn=map(int,r.as_numer_denom());v=0
 while n%3==0:n//=3;v+=1
 while dn%3==0:dn//=3;v-=1
 return v

def stable_v(z,seed,k):
 n,dn=fraction(cancel(z))
 vv=[]
 for p in (n,dn):
  coeff=Poly(p.subs(h,seed+3**k*t),t)
  vals=[v3(coeff.nth(i)) for i in range(coeff.degree()+1)]
  assert all(i>vals[0] for i in vals[1:])
  vv.append(vals[0])
 return vv[0]-vv[1]

checks={
 'la':(la,2),'mu':(mu,5),
 'gamma0':(g0,3),'gamma1 coefficient':(g1,-4),'gamma2 coefficient':(g2,-4),
 'alpha(0)':(alp.subs(X,0),0),'beta(0)':(bet.subs(X,0),5),
 'alpha(1)':(alp.subs(X,1),0),'beta(1)':(bet.subs(X,1),5),'gamma(1)':(gam.subs(X,1),-4),
 'F(1)':((gam*bet-P).subs(X,1),0),'F prime(1)':((gam*alp-P).subs(X,1),-4)}
k=10;seed=21908
assert int(f.subs(h,seed))%3**k==0 and int(f.diff(h).subs(h,seed))%3!=0
for label,(z,want) in checks.items():
 v=stable_v(z,seed,k)
 print(label,v)
 assert v==want

