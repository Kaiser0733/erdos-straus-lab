
"""Numerical Hensel sanity checks for the three exact survivor constructions.

Uses exact Fraction arithmetic; the proof of all n is in the accompanying notes.
"""
from fractions import Fraction as F

def v(x):
 x=F(x)
 if not x:return 10**9
 a,b=x.numerator,x.denominator
 k=0
 while a%3==0:a//=3;k+=1
 while b%3==0:b//=3;k-=1
 return k

def mr(x,m):
 x=F(x)
 assert x.denominator%3
 return x.numerator*pow(x.denominator,-1,m)%m

def hensel(f,a,k=100):
 m=3
 assert mr(f(a),m)==0
 for _ in range(1,k):
  sol=[a+i*m for i in range(3) if mr(f(a+i*m),3*m)==0]
  assert len(sol)==1
  a=sol[0];m*=3
 return a

def polys(C,b2):
 S=1-C;D=1-4*C
 Z=(D+b2)**2-4*C*b2
 Q=4*C*C-8*C+3+b2
 J=Z*Q-4*C*S*(D*D-b2)
 return Z,J

def realize(row,n):
 if row==0:
  M=3**(4*n+1)
  C=1+M*M
  z=hensel(lambda z:F(polys(C,1+M*z)[1],M*M),1)
  b=hensel(lambda b:b*b-1-M*z,2)
  Z=polys(C,1+M*z)[0]
  unit=F(5*(1-C)*Z,C*3**(12*n+3))
 elif row==1:
  C=1-3**(4*n)
  t=hensel(lambda t:F(polys(C,9*t*t)[1],9),1)
  b=3*t;Z=polys(C,b*b)[0]
  unit=F(5*Z,C*3**(8*n+3))
 else:
  b=3**(4*n)
  z=hensel(lambda z:polys(F(1-b*z,4),b*b)[1]/b**2,2)
  C=F(1-b*z,4);Z,_=polys(C,b*b)
  unit=5*(1-C)*Z/(C*3**(12*n+3))
 L0=hensel(lambda L0:L0**4-unit,1)
 E=F(1+b*b-6*C,2*C)
 R0,R1=1+b+E,1-b+E
 S0,S1=4*C+E*(1+b),4*C+E*(1-b)
 T0,T1=R0*(R0*R0-2*S0),R1*(R1*R1-2*S1)
 L=3**(3*n+1)*L0
 if n==0 and mr(R1/L,3)!=1:L=-L
 r0,r1=R0/L,R1/L
 s0,s1=S0/(L*L),S1/(L*L)
 la,mu=-L**6/(120*b*C*T1),L**6/(120*b*C*T0)
 g0=15*((r0*r0-s0)/la+(r1*r1-s1)/mu)
 gam1=g0+15*((1+r0)/la+(1+r1)/mu)
 alp0,bet0=la*s0,mu*s1
 alp1,bet1=la*(1-r0+s0),mu*(1-r1+s1)
 p0=18*n+4 if row==0 else 18*n+1 if row==1 else 6*n+4
 assert v(alp0)==v(alp1)==0 and v(bet0)>0 and v(g0)>=0
 assert v(gam1)==v(gam1*alp1-16)==-p0 and v(gam1*bet1-16)==0
 return tuple(v(x) for x in (la,mu,alp0,bet0,alp1,bet1,gam1))

for n in range(5):
 for row in range(3 if n else 1):
  print(row,n,realize(row,n))
