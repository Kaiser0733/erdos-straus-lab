from collections import Counter
from math import isqrt
from fractions import Fraction as F
from itertools import product

C = F(405*81,4)
assert 9*C/64**2 < F(17,4)**2
assert (9*C/64)**3 < 267**3 * 3**4
lo,hi=F(1,52),F(11)
assert F(17,4)**2*(lo+F(1,16))**3*F(4,5)< F(89,1000)**2
assert F(17,20)**2*(lo+F(1,16))**3 < 1
assert max((x+F(1,16))**7/x**3 for x in (lo,hi)) < 26**3
assert (267*F(4,5)*26)**3 < F(54,1000)**3*(2**25)**2
assert (267*26)**3 < 25**3*(2**25)**2
assert F(1,20)*2+F(1,100) < 8*(1-F(1,100))*lo
min_gam=F(8*2**25,81)
assert F(82,8)*(1+F(256)/min_gam)+F(32)/min_gam < 11

def divisors2(m):
 for d in range(1,isqrt(m)+1):
  if m%d==0:
   yield d
   if d*d!=m:yield m//d

def v3(x):
 k=0
 while x%3==0:x//=3;k+=1
 return k

def valuations(x):
 p=2
 while p*p<=x:
  e=0
  while x%p==0:x//=p;e+=1
  if e:yield p,e
  p+=1
 if x>1:yield x,1

def classify(N,G,S,f,j):
 assert min(N,G,S,f,j)>0 and G%2
 assert N*S==8*(f*j-324) and G*S==81*f+j+324
 if 52*G<=N:return 0
 W=G+N//16
 if W%3 or v3(G+N)!=1:return 1
 k=v3(S)
 if k>=4 or v3(j+162)!=k or v3(f+2)<k+1:return 2
 DG,DW,CW=1,1,1
 for p,vv in valuations(G):
  if p>3:
   e=int(p==5)
   DG*=p**max(0,4*((vv+e)//4)-e)
 for p,vv in valuations(W):
  if p>3:
   e=int(p==5)
   DW*=p**max(0,4*((vv+e)//6)-e)
   CW*=p**(2*((vv+e)//3))
 X=405*CW*S
 Y=16*N*min(j+162,81*(f+2))
 U=min(DG, (4*X-1)//(5*Y))
 if U==0:return 3
 assert U>0
 if 100*DW*U<64*N and X*81*DW*DW*U<=25*Y*(64*N)**2:return 4
 return 5

counts=Counter()
total=set()
A=[(f,tuple(divisors2(81*(f+2)**2))) for f in range(1,21)]
B=[(j,tuple(divisors2((j+162)**2))) for j in range(1,1621)]
for t in range(4,25):
 N=1<<t
 for f,ds in A:
  for d in ds:
   if (d+N//8)%f:continue
   G=(d+N//8)//f
   S=81*(f+2)**2//d
   j=G*S-81*(f+4)
   if G%2==0 or j<=0:continue
   row=(N,G,S,f,j)
   assert row not in total
   total.add(row);counts[classify(*row)]+=1
 for j,ds in B:
  for d in ds:
   if (d+81*N//8)%j:continue
   G=(d+81*N//8)//j
   S=(j+162)**2//d
   if (G*S-j)%81:continue
   f=(G*S-j)//81-4
   if G%2==0 or f<=20:continue
   row=(N,G,S,f,j)
   assert row not in total
   total.add(row);counts[classify(*row)]+=1
assert len(total)==3330 and counts==Counter({0:735,1:1771,2:479,3:302,4:43})
print("Independent candidate census and gates:",len(total),dict(counts))
