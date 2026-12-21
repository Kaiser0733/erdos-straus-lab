"""Referee check of the 96-orientation lifts in adaptive-w1-projective-plus.
Run python3 2026-12-16-pointwise-w1-projective-plus-referee.py SOURCE
where SOURCE is the plain Python source (adaptive-w1-projective-plus-code.md).
This verifier takes only the integer lists ROWS15 and ROWS80; it does not
run the supplied source. Earlier ordinary lifts use the companion checker's
tests. Run this script with assertions enabled.

Rather than the r-th power sign argument, choose a CRT representative
(a,b+64h) satisfying b+64h = ca mod r for each projective orientation.
Confirm X = -1 modulo the complete chosen product. All true pairs are odd
multiples of that representative plus combinations of (64,64c), (0,64r).
Both increments are tested directly modulo the same product; an odd power
retains the minus sign. Only the outcome 5 or 6 at 7, or a sufficient K
test at 79, is admitted. The exact integer density bound is also checked.
"""
import sys,ast
from pathlib import Path
assert __debug__
def rows(src,tag):
 s=next(t.split("=",1)[1] for t in src.splitlines() if t.startswith(tag+"="))
 return ast.literal_eval(s)
src=Path(sys.argv[1]).read_text()
ROWS15,ROWS80=rows(src,"ROWS15"),rows(src,"ROWS80")
assert (len(ROWS15),len(ROWS80))==(170,170)
def choices(W):
 if W==15:return 7,{5,6}
 return 79,{x for x in range(1,79) if
  any(d*x**i*pow(2*pow(x,-1,79),j,79)%79 in (-40%79, -pow(4,-1,79)%79)
   for d in range(1,401) if 400%d==0 for i in range(3) for j in range(3))}

from math import gcd,prod
pp=[1018976683725<<318,436704293025<<320]
assert pp[0]<pp[1]
assert 10**216*sum(p*p for p in pp)<5*prod(p*p for p in pp)
for W,M,start,rows,r,c in [(15,1018976683725,148,ROWS15,3,1),(80,436704293025,150,ROWS80,39,-4)]:
 R,Z=choices(W)
 seen=set()
 table={}
 for a in range(64):
  for b in range(64):
   if (a|b)%2==0:continue
   w=a if a%2 else b
   x,y=pow(w,-1,64)*a%64,pow(w,-1,64)*b%64
   seen.add((x,y))
   table[(a,b)]=(x,y,w)
 assert len(seen)==96 and len(table)==3072
 count=0
 for j,row in enumerate(rows,start):
  P=M<<j
  # CRT lift each representative to the odd relation directly.
  for a,b in seen:
   bb=b+64*((c*a-b)*pow(64,-1,r)%r)
   assert (bb-c*a)%r==0
   F={1}
   for d in row:
    q=1+(d<<j)
    if pow(2,a*P,q)*pow(3,bb*P,q)%q==q-1:F.update([f*q for f in F])
   good=next(f for f in F if f%R in Z)
   assert pow(2,a*P,good)*pow(3,bb*P,good)%good==good-1 and good%8==1
   assert pow(2,64*P,good)*pow(3,64*c*P,good)%good==1
   assert pow(3,64*r*P,good)==1
   count+=1
 print(W,count)