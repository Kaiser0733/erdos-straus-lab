import sympy as s
a=s.Integer(1)
b,C=s.symbols("b C")
S=1-C
D=1-4*C
Z=(D+b*b)**2-4*C*b*b
Q=4*C*C-8*C+3+b*b
J=Z*Q-4*C*S*(D*D-b*b)
B=b*b-9
Theta=B+12*S
assert s.expand(D*D-b*b-Z+b*b*Theta)==0
assert s.expand(Z-Theta*(B+8)-16*S*S+12*S)==0
E=(1+b*b-6*C)/(2*C)
r0,r1=1+b+E,1-b+E
u0,u1=4*C+E*(1+b),4*C+E*(1-b)
t0,t1=r0*(r0*r0-2*u0),r1*(r1*r1-2*u1)
assert s.cancel((r1*r1-u1)*t0-(r0*r0-u0)*t1-b*J/(2*C*C))==0
assert s.cancel(r0*r1-(Z+4*C*S*b*b)/(4*C*C))==0
print("Four polynomial identities match exactly")

