from itertools import product
from collections import Counter, defaultdict
def mul(U,V):
 R=[0]*(len(U)+len(V)-1)
 for i,x in enumerate(U):
  for j,y in enumerate(V): R[i+j]+=x*y
 return R
def unpack(Z,r,d):
 G=Z[:3]; W=Z[6:]
 if d:
  V=Z[3:6];U=[x-(y<<d) for x,y in zip(G,V)]
 else:
  U=Z[3:6];V=[(x<<r)-y for x,y in zip(G,U)]
 return U,V,W,G
def relation(Z,t,r,d):
 U,V,W,G=unpack(Z,r,d)
 return [u-v for u,v in zip(mul(mul(U,V),W),[G[0]+(1<<t),G[1],G[2],0,15*G[0],15*G[1],15*G[2]])]
def m2(L,k):return sum(((x>>k)&1)<<i for i,x in enumerate(L))
def inc(Z,E,k):return [x+(y<<k) for x,y in zip(Z,E)]
def v(z):
 if not z:return 1000
 return (z&-z).bit_length()-1
def sign(u,w,e,f,k):
 i=v(u);j=v(w)
 if i+3>k or j+3>k:return None
 a=(-u>>i)%8;b=(-w>>j)%8
 return ((a-1)*(b-1)//4+(e+i)*(b*b-1)//8+(f+j)*(a*a-1)//8)%2
def ok(Z,t,r,d,k):
 U,V,W,G=unpack(Z,r,d)
 if k<2 and not all(m2(L,0) for L in [U,V,W,G]):return False
 if (G[0]+(1<<t))%2**min(t+2,k):return False
 bound=max(0,2-v(V[0])-r if v(V[0])<k else 0,2+t+d-2*v(U[0]) if v(U[0])<k else 0)
 if t<7 and r<7:bound=max(bound,2+d-t-2*r)
 if d<7 and v(V[0])<k:bound=max(bound,2+t-d-2*v(V[0]))
 if W[0]%2**min(k,bound):return False
 X=sign(sum(U),sum(V),t+r,t+r-d,k)
 Y=sign(sum(G),sum(W),t,t-d,k)
 if X==0 or Y==0:return False
 return True
Es=list(product([0,1],repeat=9))
def mats(Z,t,r,d):
 R=relation(Z,t,r,d)
 D=defaultdict(list)
 for E in Es:
  s=m2([x-y for x,y in zip(relation(inc(Z,E,1),t,r,d),R)],1)
  D[s].append(E)
 return D

def visit(t,r,d):
 counts=[0]*8;ex=Counter()
 def dfs(Z,k,D):
  counts[k]+=1
  if k==7:
   U,V,W,G=unpack(Z,r,d)
   ex[tuple(m2(L,0) for L in (U,V,W,G))]+=1
   return
  m=m2(relation(Z,t,r,d),k)
  for E in D[m]:
   ZZ=inc(Z,E,k)
   if ok(ZZ,t,r,d,k+1):
    dfs(ZZ,k+1,D)
 for Z in Es:
  if not ok(Z,t,r,d,1) or m2(relation(Z,t,r,d),0):continue
  dfs(Z,1,mats(Z,t,r,d))
 return counts,ex

# Tuples (t, r, d, packed mod-2 pattern) -> lifts surviving modulo 128.
survivors={}
for t in range(9):
 for r,d in [(i,0) for i in range(9)]+[(0,i) for i in range(1,9)]:
  n,x=visit(t,r,d)
  for key,count in x.items():
   survivors[t,r,d,key]=count
print(survivors)
expected={(0,1,0,(4,4,1,1)):8192}
for t,n in enumerate([16384,8192,8192,4096,4096],4):
 expected[t,1,0,(6,6,5,4)]=n
assert survivors==expected

# An actual 2-adic survivor, verified by the Newton criterion.
Z=[24624,22064,5,8,5405,24221,18467,31616,27843]
t,r,d=4,1,0
U,V,W,G=unpack(Z,r,d)
assert v(U[0])==v(V[0])==3 and v(W[0])==0
assert ok(Z,t,r,d,15)
assert sign(sum(U),sum(V),5,5,15)==sign(sum(G),sum(W),4,4,15)==1
assert all(a%32768==0 for a in relation(Z,t,r,d))
# The residuals have degree at most two in each variable separately,
# so central differences compute the exact formal derivatives.
J=[]
for i in [0,1,2,3,4,6,7]:
 E=[int(i==j) for j in range(9)]
 plus=relation([x+y for x,y in zip(Z,E)],t,r,d)
 minus=relation([x-y for x,y in zip(Z,E)],t,r,d)
 J.append([(a-b)//2 for a,b in zip(plus,minus)])
def determinant(A):
 if not A:return 1
 return sum((-1)**j*x*determinant([row[:j]+row[j+1:] for row in A[1:]])
            for j,x in enumerate(A[0]) if x)
D=determinant(J)
assert v(D)==4
print("Hensel seed exact: determinant 2-valuation =",v(D))
