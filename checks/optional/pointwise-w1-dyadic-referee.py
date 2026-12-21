"""Optional companion to 2026-12-16-adaptive-w1-dyadic-code.md.
python3 2026-12-16-pointwise-w1-dyadic-referee.py SOURCE
The source may be an unmodified plain Python .md or .py (renamed).
Relies on upstream 55,440-period proof, not reproduced here.
"""
import sys
from pathlib import Path
from math import gcd, prod, isqrt
from collections import Counter
assert __debug__
s=Path(sys.argv[1]).read_text()
ns={}
exec(s[:s.index('assert run(15')],ns)
D=ns['DIRECT'];B=ns['PAIRS']
assert all(s%4==3 for s in D+B)
assert next(i for i in range(1,79) if pow(3,i,79)==1)==78
assert pow(3,4,79)==2
assert pow(3,2,7)==2
for y in [a for a in range(2,79) if pow(a,39,79)==1]:
 vals=[2,5, y+1, y*y-y+1, y**4-y**3+y*y-y+1,y**8+y**7-y**5-y**4-y**3+y+1]
 assert prod(vals[2:])==y**15+1
 E={1}
 for x,b in zip(vals,[4,2,2,2,2,2]):
  E={(t*pow(x,i,79))%79 for t in E for i in range(0,b+1)}
 assert -pow(4,-1,79)%79 in E
print('all 38 residues pass')
for aa in [1,2,3]:
 z=0
 for jlow,jhigh,M,U in [(4,67,218243025,15),(6,24,147026880>>6,80),(24,51,264188925,80)]:
  for k in range(jlow,jhigh):
   P=M<<k
   case=ns['generate'](M,k,U)
   assert len(case)==3
   q=prod(1+(mm<<(k+c)) for mm,c in case[aa])
   assert pow(2,2*P,q)==pow(3,2*P,q)==1
   assert pow(pow(2,aa&1,q)*pow(3,aa>>1,q),P,q)==q-1
   if U==15:
    assert q%8==1 and q%7 in (5,6)
    assert 15*(q if q%7==5 else 9*pow(q,-1,56))%56 == (-1-15*8*pow(8,-1,7))%56
   else:
    assert q%79 in [15,29,30,37,39,47,58,59,60,63,69,71,74,75,77,78]
    assert any((d*q**i*pow(2*pow(q,-1,79),j,79))%79 in (-40%79,-pow(4,-1,79)%79) for i in range(3) for j in range(3) for d in range(1,401) if 400%d==0)
   z+=1
 print('verified parity',aa,z)
assert 3*((264188925<<51)*(218243025<<67))**2 > 10**48*((264188925<<51)**2+(218243025<<67)**2)
print('verified density')
def sqdiv(F):
 A=[1]
 for q,e in ns['factors'](F):
  A=[a*q**j for a in A for j in range(2*e+1)]
 assert all(F**2%d==0 for d in A)
 return A
def chk(n,L):
 g=gcd(n,L)
 if g>1:
  q=next(p for p in ns['PRIMES'] if g%p==0)
  h,i,j=ns['seed'](q)
  assert len({h,i,j})==3 and min(h,i,j)>0 and 4*h*i*j==q*(i*j+j*h+h*i)
  return 'scale'
 for s in D:
  if L%s==0 and any((4*n*d+1)%s==0 for d in sqdiv((s+1)//4)):return 'D'
 for s in B:
  for typ,H in [('K',(n+s)//4),('J',(s*n+1)//4)]:
   F=gcd(H,L//4)
   if F==1:continue
   assert gcd(F,s)==1
   known=(typ=='J' or L%s==0)
   if known:assert gcd(H,s)==1
   for d in sqdiv(F):
    if (4*d+1)%s==0:return typ+'const'
    if (d+F)%s==0:return typ+'linear'
    if not known:continue
    x=d
    for j in range(3):
     if (H+x)%s==0:return typ+'2'
     if typ=='K' and (4*x+1)%s==0:return 'K1'
     x=x*(H//F)%s
 raise ValueError()
for W,steps in [(15,[3,13,5,17,19,-67]),(80,[2,3,13,17,2,-24,5,23,-51])]:
 P=55440
 for m in steps:
  if m<0:
   P=(P//(P&-P))<<(-m)
   continue
  H=2**14*3**8
  M,L,_=ns['spec'](W,P,m)
  assert L==5*M*H and gcd(M,H)==1 and pow(2,m*P,M)==pow(3,m*P,M)==1
  counts=Counter()
  for i in range(m):
   for j in range(m):
    if i==j==0:continue
    if m==3 and ((i-j if W==15 else 4*i+j)%3!=0) or (W==80 and m==13 and (4*i+j)%13!=0):
      counts['gate']+=1
      continue
    a,b=P*(i or m),P*(j or m)
    assert min(a,b)>=55440
    n=(1+W*pow(2,a,L)*pow(3,b,L))%L
    assert n%120==1
    counts[chk(n,L)]+=1
  assert sum(counts.values())==m*m-1
  print(W,P,m,dict(counts))
  P*=m
 assert P==((218243025<<67) if W==15 else (264188925<<51))
