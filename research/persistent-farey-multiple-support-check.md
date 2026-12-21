# Executable check of the mixed support identities
16 December 2026. Python 3.9+, standard library only. Companion to `2026-12-16-persistent-farey-multiple-support.md`.

This script tests mixed records with small parameters a,b or a,d from 1 to 50, odd f from 1 to 249, and S={3,5,7,11,13,17,19,23}. The I2 test restricts to coprime a,b for convenience, not as a proof assumption. A pair of flags after the family name says A>1 and B>1. The last digit for Z records denotes one of the three branches in §4. Each output row gives the incidence count and the first sample (a,b,f,A,B) or (a,d,f,A,C) in that group. This verifies algebra and branch coverage only; it cannot certify an infinite exclusion.

```python
from math import gcd,isqrt
from collections import Counter
from itertools import product
S=(3,5,7,11,13,17,19,23)
def split(x):
    y=x
    for l in S:
        while x%l==0:x//=l
    return y//x,x
def works(x,M):
    return all(pow(x,(l-1)//2,l)==l-1 for l in S if M%l==0)
H=Counter()
examples={}
def mark(key,data):
    H[key]+=1
    examples.setdefault(key,data)
def mixedL(a,b,f):
    A,g=split(f)
    B1,u=split(a);B2,w=split(b)
    if g>1 and (a+b)%g:return
    if (f+1)%(4*u*w):return
    if not (works(-b*pow(a,-1,A),A) and works(-f,B1*B2)):return
    if a>b:B1,B2,u,w=B2,B1,w,u
    t=(f+1)//(4*u*w)
    c=(a+b)//g
    X=4*t*c*u-A*B2;Y=4*t*c*w-A*B1
    assert X*w==A*B1*u+c and X*Y==A*A*B1*B2+4*t*c*c
    assert X*g==4*t*B1*u*u+B2
    assert 3*u*t*c<=2*A*B2
    key=('I2',A>1,B1*B2>1)
    mark(key,(a,b,f,A,B1*B2))
def mixedZ(a,d,f):
    A,g=split(f)
    U,u=split(a);V,m=split(d)
    B=U*V;C=U*U*V
    if (4*a*a*d+1)%g or (f+1)%(4*u*m):return
    if not works(-f,B):return
    Q=(4*a*a*d+1)//g
    assert (Q+A)%(4*u*m)==0
    t=(f+1)//(4*u*m);w=(Q+A)//(4*u*m)
    T=4*m*t*w-A*C
    assert T>0 and T*u==A*t+w and g*w==C*u+t
    assert Q*t==A*C*u+w
    assert g*T==C+4*m*t*t and Q*T==A*A*C+4*m*w*w
    assert g*Q==4*m*C*u*u+1 and f==A*g
    if w>=A*t:
       case=1;assert m*t*u*T<=A*C
    elif m*u*w>=A:
       case=2;assert m*w*u*T<=A*A*C
    else:
       case=3;assert min(m*w,m*u,w*u)**3<A*A
    for tag,j in [('I3',2),('II3',1)]:
       # For I3 (a,d stand for c,d), require at least one
       # nonsquare root at each prime; roots lift at odd primes.
       if all(any(pow(x,(l-1)//2,l)==l-1 and
              (pow(x,j,l)+4*a*a*d)%l==0 for x in range(1,l))
              for l in S if A%l==0):
           key=(tag,A>1,B>1,case)
           mark(key,(a,d,f,A,C))
for a,b,f in product(range(1,51),range(1,51),range(1,250,2)):
    if gcd(4*a*b,f)!=1:continue
    if gcd(a,b)==1:mixedL(a,b,f)
    mixedZ(a,b,f)
for k in sorted(H): print(k,H[k],examples[k])
assert all(any(k[0]==tag and k[1] and k[2] for k in H)
           for tag in ['I2','I3','II3'])
assert all(any(len(k)==4 and k[1] and k[2] and k[3]==j for k in H)
           for j in [1,2,3])
```

Observed:

```text
('I2', False, True) 16 (1, 46, 47, 1, 23)
('I2', True, False) 31 (1, 1, 3, 3, 1)
('I2', True, True) 648 (1, 3, 55, 55, 3)
('I3', False, True, 1) 48 (4, 46, 31, 1, 23)
('I3', False, True, 2) 22 (1, 23, 31, 1, 23)
('I3', True, True, 1) 596 (1, 5, 3, 3, 5)
('I3', True, True, 2) 215 (1, 5, 7, 7, 5)
('I3', True, True, 3) 71 (1, 3, 7, 7, 3)
('II3', False, True, 1) 48 (4, 46, 31, 1, 23)
('II3', False, True, 2) 22 (1, 23, 31, 1, 23)
('II3', True, False, 2) 6 (4, 4, 63, 63, 1)
('II3', True, False, 3) 30 (1, 1, 3, 3, 1)
('II3', True, True, 1) 528 (1, 15, 7, 7, 15)
('II3', True, True, 2) 304 (1, 9, 7, 7, 9)
('II3', True, True, 3) 87 (1, 3, 55, 55, 3)
```
