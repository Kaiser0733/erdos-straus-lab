# Executable low-height checks for the fixed-ordinary obstruction
16 December 2026. Companion to 2026-12-16-persistent-farey-fixed-ordinary.md. These checks test the exact identities and projection issues, not the asymptotic bounds, the quantitative threshold for r, or any novelty claim.

The script enumerates all Type II parameters at the selected odd prime powers R. To see completeness, orient u≤v and use 2muv≤R, u≤√(R/(2m)), c≤u+v≤2v≤R/(mu). The equation Tv=Rc+u then fixes v. Both orders are recorded; data need not be primitive. The dictionary keys are the **positive ratios** u/v, i.e. the negative signs on the corresponding letters are suppressed consistently. Auxiliary R≡3 mod4 can have repeated denominators, which are allowed in the counting lemma. The actual two primes used for mixed and ordinary witnesses have distinct denominators.

At r=53 the ratio 8 is absent at the prime itself. At R=53³ the projected forbidden positive residues modulo 53² above 8 mod 53 are exactly 167,1545,1757. The constant lift 8 mod 53² survives this one test. The prime p=23,123,521≡1 mod840 supplies a concrete warning about the exponent: p≡−167 mod 53² but not mod 53³. There is a genuine primitive mixed marker m=159, D=106, k=67416, f=167, Q=42791. Here e=2, j=1, b=3, and it produces Type II data u=7, v=1783, m′=3, c=2 at R. Checking only whether p equals the letter modulo the full cube would miss this collision.

For r=53, s=167, let M be 4·lcm(1,…,166) with its 53-part removed. The CRT witness p=1+44902 M has 74 digits. The code proves it prime by the elementary order criterion: M²>p and for every prime z|M the displayed base has order divisible by the entire z-part of p−1 modulo each prime divisor of p. Hence every such prime divisor is 1 modulo M. The first ordinary and mixed markers are exactly 159 and 668 by independent full enumeration up to each endpoint. This small example does not establish that r=53 itself exceeds the asymptotic threshold for arbitrary s.

Copy the fenced block into check_fixed_ordinary.py and run python3 check_fixed_ordinary.py with assertions enabled. Only the standard library is used. The first six rows give (R, distinct ratios, ordered parameter choices).

    53 8 8
    148877 96 134
    3125 30 40
    16807 55 72
    161051 67 108
    371293 110 160
    Bad projection 67416 343 14677207
    CRT 74 (159, 1) (668, 1)

```python
from math import gcd,isqrt,lcm
def prime(n):return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def IIletters(R,rr):
  letters={}
  for m in range(1,R//2+1):
    if m%rr==0:continue
    for u in range(1,isqrt(R//(2*m))+1):
      if u%rr==0:continue
      for c in range(1,R//(m*u)+1):
        t=4*m*u*c-1
        v,z=divmod(R*c+u,t)
        if z or v<u or v%rr==0 or c%rr==0:continue
        assert t*v==R*c+u and (4*m*u*v-R)*c==u+v
        letters.setdefault(u*pow(v,-1,R)%R,[]).append((u,v,m,c))
        letters.setdefault(v*pow(u,-1,R)%R,[]).append((v,u,m,c))
  return letters

def valid(p,x,y,z):
    assert min(x,y,z)>0 and (p%4==3 or len({x,y,z})==3)
    assert 4*x*y*z==p*(x*y+x*z+y*z)

def checked(R,r):
    L=IIletters(R,r)
    e=1
    while r**e<R:e+=1
    assert r**e==R
    count=0
    for letter,rows in L.items():
        for u,v,m,c in rows:
            assert gcd(R,u*v*m*c)==1
            g=(u+v)//c
            T,W=4*m*c*u-1,4*m*c*v-1
            assert T%R==letter and T*W==4*m*c*c*R+1
            assert T*g==R+4*m*u*u
            if u<=v: assert T*g<=3*R
            assert (T*g-R)*(T*W-1)==R*(T+1)**2
            a=T%r; b=pow(a,-1,R); t=(T-a)//r
            inv=sum((-r)**j*b**(j+1)*t**j for j in range(e))%R
            assert inv==W%R==pow(T,-1,R)
            valid(R,m*u*v,R*m*c*u,R*m*c*v)
            count+=1
    print(R,len(L),count)
    return L

r=53
assert 8 not in checked(r,r)
L=checked(r**3,r)
bad={letter%(r*r) for letter in L if letter%r==8}
assert bad=={167,1545,1757} and 8 not in bad
for z in (5,7,11,13):checked(z**5,z)
# A real third-power letter projected only modulo the second power.
p=23123521
assert prime(p) and p%840==1 and p%r==r-8
assert (p+167)%r**2==0 and (p+167)%r**3!=0
assert (7,1783,3,2) in L[167]
m,D,f,Q=159,106,167,42791
k=4*m*D; A=(p+f)//k; B=Q*A-D
assert f*Q==4*m*D**2+1 and A*k==p+f and gcd(D,B)==1
valid(p,m*A*B,m*D*A,p*m*D*B)
print("Bad projection",k,A,B)
# Full CRT witness at r=53, s=167.
s=167
M=4*lcm(*range(1,s))
while M%r==0:M//=r
p=1+44902*M
assert prime(r) and prime(s) and p%840==1 and p%r==r-8 and p%s==s-3
assert M*M>p
rem=M
for z in range(2,s):
    if not prime(z) or z==r:continue
    while rem%z==0: rem//=z
    a=r if z==2 else 2
    assert pow(a,p-1,p)==1 and gcd(pow(a,(p-1)//z,p)-1,p)==1
assert rem==1

def divisors(n):
    for t in range(1,isqrt(n)+1):
        if n%t==0:
            yield t
            if t*t<n:yield n//t
O=[];K=[]
for q in range(3,3*r+1,4):
    for a in divisors((q+1)//4):
        for D in divisors((q+1)//(4*a)):
            b,z=divmod(p*D+a,q)
            if z:continue
            m=(q+1)//(4*a*D)
            valid(p,m*a*b,p*m*D*a,p*m*D*b)
            O.append((q,gcd(a,b)))
for h in range(1,s+1):
    for D in divisors(h):
        for f in divisors(4*h*D+1):
            A,z=divmod(p+f,4*h)
            if z:continue
            m=h//D
            Q=(4*h*D+1)//f;B=Q*A-D
            valid(p,m*A*B,m*D*A,p*m*D*B)
            K.append((4*h,gcd(D,B)))
assert min(O)==(3*r,1) and min(K)==(4*s,1)
print("CRT",len(str(p)),min(O),min(K))
```
