# Executable audit of the local dictionary
16 December 2026. Python 3.9+, no dependencies. This is an exact finite audit, not proof of the analytic estimates or a universal menu obstruction at the small example. The source (`2026-12-16-persistent-farey-nonsquare-obstruction.md`) states the precise claims.

The first loop enumerates both base letters. For Type I take a≤b and use 4mca b=c+r(a+b), c≤a+b, so 4mca≤2r+2. For Type II one has r≥2mab. The witness search uses trial division to prove primality, computes the least nonresidue exactly, exhausts both marker searches through their first successes and cross-multiplies both triples. Finally, all seven ET reductions are checked for a,b≤11 and f≤45 on unit profiles at r∈{3,5,7,11,13,17,19,23}, using the literal lifts w=2,…,r−1. These are incidences, not counts of distinct classes. Neither an infinite exclusion nor a many-digit lifting estimate is inferred from them.

```python
from math import gcd, isqrt,lcm
def prime(n):return n>=2 and all(n%i for i in range(2,isqrt(n)+1))
def letters(r):
  I=set(); II=set()
  for a in range(1,r//2+1):
    for m in range(1,(2*r+2)//(4*a)+1):
      for c in range(1,(2*r+2)//(4*m*a)+1):
        f=4*m*c*a-r
        if f<=0 or (r*a+c)%f: continue
        b=(r*a+c)//f
        if b<a or (a+b)%c or gcd(r,m*a*b*c)>1:continue
        assert 4*m*a*b-1==r*((a+b)//c)
        I.update([-a*pow(b,-1,r)%r,-b*pow(a,-1,r)%r])
      for b in range(a, r//(2*m*a)+1):
        g=4*m*a*b-r
        if g<=0 or (a+b)%g: continue
        c=(a+b)//g
        if gcd(r,m*a*b*c)>1:continue
        II.update([-a*pow(b,-1,r)%r,-b*pow(a,-1,r)%r])
  return I,II
r,w,s,t=17,5,23,29
assert pow(w,(r-1)//2,r)==r-1
I,II=letters(r)
assert w not in I|II
L=lcm(840,4*lcm(*range(1,t)))
while L%r==0:L//=r
while L%s==0:L//=s
p=1
for x,n in ((w,r),(-2,s),(-3,t)):
    p+=L*((x-p)*pow(L,-1,n)%n)
    L*=n
while not prime(p):p+=L
print('r,I,II,p,modulus',r,sorted(I),sorted(II),p,L)
assert p%840==1 and p%r==w
for a in range(2,r):
    assert pow(a,(p-1)//2,p)==1
assert pow(r,(p-1)//2,p)==p-1
hits=[]
def abc(x,y,z):
    assert 4*x*y*z==p*(x*y+x*z+y*z)
    assert len({x,y,z})==3
    print((x,y,z))
for i in range(1,(s+1)//4+1):
    q=4*i-1
    for D in range(1,i+1):
        if i%D:continue
        for a in range(1,i//D+1):
            if i%(D*a) or (p*D+a)%q:continue
            m=i//(a*D);b=(p*D+a)//q
            assert q>=s
            abc(m*a*b,p*m*D*a,p*m*D*b)
            hits.append(('O',q))
for i in range(1,t+1):
    k=4*i
    for D in range(1,i+1):
        if i%D:continue
        m=i//D
        for f in range(1,k*D+2):
            if (k*D+1)%f or (p+f)%k:continue
            Q=(k*D+1)//f
            A=(p+f)//k;B=Q*A-D
            assert k>=4*t
            abc(m*A*B,m*D*A,p*m*D*B)
            hits.append(('Mx',k))
assert ('O',s) in hits and ('Mx',4*t) in hits
print('hits',hits)
# Test the ET families on finite unit profiles; zeros/holes here never certify an infinite exclusion.
from math import gcd
from collections import Counter
from itertools import product
H=Counter()
def split(x):
    rj=1
    while x%r==0:x//=r;rj*=r
    return x,rj
def P(x):
    d,n=split(x)
    return (1+d*((w-1)*pow(d,-1,n)%n))%x
def check(kind,m,a,b,c,g,n,inverted=False):
    assert n>1 and split(n)[0]==1 and gcd(m*a*b*c,n)==1
    assert a+b==c*g
    vv=(-a*pow(b,-1,n))%n
    if inverted:vv=pow(vv,-1,n)
    if kind=='I':
        assert 4*m*a*b==n*g+1
        x,y,z=n*m*a*b,m*c*a,m*c*b
        assert (vv-w)%n==0
    else:
        assert 4*m*a*b==n+g
        x,y,z=m*a*b,n*m*c*a,n*m*c*b
        j=0; u=n
        while u>1:j+=1;u//=r
        assert (vv-w)%r**((j+1)//2)==0
    assert 4*x*y*z==n*(x*y+x*z+y*z)
    H[family]+=1
def O(m,a,b):
    q=4*m*a*b-1
    assert (b*P(q)+a)%q==0
    g,n=split(q)
    assert (a+b)%g==0
    check('I',m,a,b,(a+b)//g,g,n)
def M(m,D,f):
    k=4*m*D
    assert (P(k)+f)%k==0 and (k*D+1)%f==0
    Q=(k*D+1)//f
    h,E=split(m*D);c,J=split(D)
    assert (f+1)%(4*h)==0 and (Q+1)%(4*h)==0
    a,b=(f+1)//(4*h),(Q+1)//(4*h)
    assert (a+b)%c==0 and h%c==0
    check('II',h//c,a,b,c,(a+b)//c,E*J)
def L(a,b,g,inv):
    d=gcd(a,b);a//=d;b//=d
    if a%r:a,b=b,a
    A,n=split(a);c=(a+b)//g
    assert (g+1)%(4*A*b)==0 and (a+b)%g==0 and (b+c)%A==0
    check('II',(g+1)//(4*A*b),b,c,A,(b+c)//A,n,inv)
for r in [3,5,7,11,13,17,19,23]:
  for w in range(2,r):
    for a,b,f in product(range(1,12),range(1,12),range(1,46)):
        k=4*a*b
        if (4*a*a*b+1)%f==0 and (P(k)+f)%k==0:
            family='I1'; M(b,a,f)
        if gcd(f,k)==1 and (P(k)+f)%k==0:
            if (a*P(f)+b)%f==0:
                family='I2'
                if f%r:L(a,b,f,False)
                else:O((f+1)//k,b,a)
            if (P(f)**2+4*a*a*b)%f==0:
                family='I3'
                assert f%r
                M(b,a,f)
            if (P(f)+4*a*a*b)%f==0:
                family='II3'
                if f%r:M(b,a,f)
                else:O(b,a,(f+1)//k)
        if (a+b)%f==0 and gcd(f,k)==1:
            if (f*P(k)+1)%k==0:
                family='I4'; L(a,b,f,True)
            if (P(k)+f)%k==0:
                family='II1'; L(a,b,f,False)
        if (f+1)%k==0 and (P(f)+4*a*a*b)%f==0:
            family='II2'; O(b,a,(f+1)//k)
assert len(H)==7
print('ET incidences',dict(sorted(H.items())))
```

Observed:

```text
r,I,II,p,modulus 17 [3, 6, 11, 14] [10, 11, 12, 14] 11211015816001 9316358251200
(2924612821566, 67266094896006, 16393940299127868250338783)
(10564198597930347085094690, 2802753954001, 1225447037359592339658366010)
hits [('O', 23), ('Mx', 116)]
ET incidences {'I1': 10, 'I2': 39, 'I3': 10, 'I4': 10, 'II1': 10, 'II2': 29, 'II3': 39}
```
