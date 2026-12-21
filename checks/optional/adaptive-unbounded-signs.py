"""Check a concrete k=2, L=2 simultaneous signature certificate by integer arithmetic."""
from math import isqrt,lcm,prod
assert __debug__
k,L,R=2,2,7*79
def prime(q):
    return q>1 and all(q%p for p in range(2,isqrt(q)+1))
sets={'A':[],'B':[],'C':[]}
for j in range(2,1000000,2):
    q=R*j-1
    if q%8!=1: continue
    if q%32==17 and q%15==1 and pow(2,(q-1)//4,q)==q-1:tag='A'
    elif q%16==9 and q%3==2 and q%5==1:tag='B'
    elif q%16==9 and q%3==1 and q%5==2:tag='C'
    else:continue
    if len(sets[tag])<L and prime(q):sets[tag].append(q)
    if all(len(s)==L for s in sets.values()):break
assert all(len(s)==L for s in sets.values())
Q=sum(sets.values(),[])
M=lcm(*[(q-1)//((q-1)&-(q-1)) for q in Q])
print(sets,M)
P=M<<k
for A in range(1,5):
 for B in range(4):
  for C in range(4):
   if A%2==B%2==C%2==0:continue
   tag='B' if B%2 else ('C' if C%2 else 'A')
   for q in sets[tag]:
    assert (q+1)%R==0 and q%8==1
    assert (pow(2,P*A,q)*pow(3,P*B,q)*pow(5,P*C,q))%q==q-1
print("All 56 normalized residue triples modulo 4 checked.")
