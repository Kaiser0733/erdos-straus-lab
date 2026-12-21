from sympy import symbols, resultant, Poly, expand, rem, groebner, Rational
from decimal import Decimal, getcontext
T,Z,r,i,theta=symbols('T Z r i theta')

def b(s,r):return 1-r+s
def tau(r1,s1,r2,s2):return 15*((r1*r1-s1)*b(s1,r1)-(r2*r2-s2)*b(s2,r2))
m0=tau(r,r*r/2,-r,r*r/2)
assert expand(m0+15*r**3)==0
assert rem(expand(m0**4-960),15*r**4-4,r)==0
g=groebner([i*i+1,15*theta**4+1],i,theta,domain='QQ')
tA=tau((1+i)*theta,i*theta**2,(1-i)*theta,-i*theta**2)
tB=tau(0,-theta**2,(1+i)*theta,i*theta**2)
assert g.reduce(expand(tA-30*i*theta**2*(1-theta)))[1]==0
assert g.reduce(expand(tA**2-60*(1-theta)**2))[1]==0
assert g.reduce(expand(tB-15*(1-i)*theta**2*(1-theta)))[1]==0
assert g.reduce(expand(tB**4+900*(1-theta)**4))[1]==0
H2=resultant(15*T**4+1,Z**2-60*(1-T)**2,T)
H3=resultant(15*T**4+1,Z**4+900*(1-T)**4,T)
assert Poly(H2,Z).degree()==8 and Poly(H3,Z).degree()==16
assert sum(abs(int(c)) for c in Poly(H2,Z).all_coeffs())<=15**2*241**4<2**40
assert sum(abs(int(c)) for c in Poly(H3,Z).all_coeffs())<=15**4*14401**4<2**72
assert 31*1861<2**16 and 961<2**10
getcontext().prec=50
D=Decimal
assert 4*D(3).ln()<5
assert (D(3).ln()).ln()+D('0.64')<5
assert 5+D(50_000_001).ln()<23
assert D(134)*23**2/D(50_000)<2
print('Escape polynomial identities, resultant heights and numeric bounds checked.')


import sympy as S
a,b,C,L=S.symbols('a b C L')
E=a*(a*a+b*b-6*C)/(2*C)
R1,R2=E+a+b,E+a-b
S1,S2=4*C+E*(a+b),4*C+E*(a-b)
T1,T2=R1*(R1*R1-2*S1),R2*(R2*R2-2*S2)
Z=(a*a+b*b-4*C)**2-4*C*b*b
V=C*(T1*(R2*R2-S2)-T2*(R1*R1-S1))/(2*b)
w=(3*a*a+b*b)*(a*a-C)*Z/C+128*C**3-(208*a*a+32*b*b)*C*C+(80*a**4+56*a*a*b*b-8*b**4)*C-9*a**6-5*a**4*b*b-3*a*a*b**4+b**6
assert S.cancel(4*V-w)==0
def D(E,R1,R2,S1,S2):
 T1=R1*(R1*R1-2*S1)
 T2=R2*(R2*R2-2*S2)
 M1=(L-E)*(L-a-b)
 M2=(L-E)*(L-a+b)
 return S.cancel((M1*T1-M2*T2)/(2*b))
e=S.symbols('e')
d=D(e,e+a+b,e+a-b,e*(a+b),e*(a-b))
assert S.expand(d.subs(a,0)-(e-L)**2*(e*e+b*b))==0
assert S.rem(S.expand(d-(e-L)**2*(e+a+b)*(e+a-b)),b*b+a*a,b)==0
z,y=S.symbols('z y')
F1=(z+y)**2/4+z**2*(z*z+y*y-6)**2/16-2
assert S.expand(F1.subs(y,z-2)-(z-2)*(z*z-2*z-1)*(z**3-z-2)/4)==0
print("Four supplementary mixed/away identities checked symbolically.")
