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
 return [u-v for u,v in zip(mul(mul(U,V),W),[G[0]+(1<<t),G[1],G[2],15*G[0],15*G[1],15*G[2],0])]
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
def ok(Z,t,r,d,k,sg=True):
 U,V,W,G=unpack(Z,r,d)
 if (U,V)[orient][2]%(1<<k):return False
 if k<2 and not all(m2(L,0) for L in [U,V,W,G]):return False
 if (G[0]+(1<<t))%2**min(t+2,k):return False
 bound=max(0,2-v(V[0])-r if v(V[0])<k else 0,2+t+d-2*v(U[0]) if v(U[0])<k else 0)
 if t<7 and r<7:bound=max(bound,2+d-t-2*r)
 if d<7 and v(V[0])<k:bound=max(bound,2+t-d-2*v(V[0]))
 if W[0]%2**min(k,bound):return False
 if sg:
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
for orient in range(2):
 rows={}
 for t in range(9):
  for r,d in [(i,0) for i in range(9)]+[(0,i) for i in range(1,9)]:
   n,x=visit(t,r,d)
   if x:rows[t,r,d]=dict(x)
 print(orient,rows,flush=True)
 true={(j,0,0):{((2,6,7,4) if orient==0 else (6,2,7,4)):v} for j,v in enumerate([1024,512,512,256,256,128,128],2)}
 if orient==0:true.update({(0,0,5):{(1,2,4,1):2048},(0,0,7):{(1,4,2,1):1024,(1,2,4,1):2048}})
 if orient==1:true[0,0,7]={(1,2,4,1):16384}
 assert rows==true
from math import isqrt
def primes(m):
 for x in range(3,m+1,2):
  if all(x%d for d in range(3,isqrt(x)+1,2)):yield x
ps=list(primes(16600))
def odddivsq(n):
 n//=n&-n
 D=[1]
 for p in ps:
  if p*p>n:break
  if n%p:continue
  P=1
  while n%p==0:
   n//=p;P*=p*p
  W=D[:]
  while P>1:
   D.extend(z*P for z in W);P//=p
 assert n<ps[-1]**2
 if n>1:D+= [y for z in D for y in (z*n,z*n*n)]
 return D
def candidates(t):
 N=1<<t
 R=isqrt(N)
 for G in range(1,R+1,2):
  Z=N+16*G
  for v in odddivsq(Z):
   F,h=divmod(N+v,G)
   if h:continue
   B,h=divmod(N+Z*Z//v,G)
   if h or B%2:continue
   g=F*B-256
   if g>0 and g%(2*N)==N:yield F,B,g
 for f in range(1,18+2*R):
  v=N*(f+16)**2
  for u in odddivsq(f+16):
   d=u*(f&-f) if f<N else u
   while d<=v and v%d==0:
    G,h=divmod(N+d,f)
    if G>R and G%2 and not h:
     r,h=divmod(256*G+N*(f+32),d)
     if not h and r>=f and (r-f)%2:
      g=f*r-256
      if g>0 and g%(2*N)==N:
       F,B=(f,r) if f%2 else (r,f)
       yield F,B,g
    if f<N or f%2:break
    d*=2
def prime(z):
 return all(z%p for p in range(2,isqrt(z)+1))
def good(p):return prime(p) and pow(15,(p-1)//3,p)!=1
def cache(p):
 # maps (F mod p, F' mod p) via endpoint F, alpha*beta*gamma
 S=set()
 for s in range(p):
  for d in range(p):
   y,w=(s-d)%p,(s+d)%p
   U,V,T=(15*s**3+1)%p,(15*d**3-1)%p,(15*y**3-1)%p
   assert U*V*T
   b=15*w*w*(y+1)*pow(U*V,-1,p)%p
   if not b:continue
   R1=(15*w*(1+s)+15*s*s*d-1)%p
   R2=(15*w*(1-d)+15*s*d*d+1)%p
   for F,D in [(R1*T,V),(R2*T,U)]:
    F=F*pow(D,-1,p)%p
    if not F or (1+16*b)%p==0:continue
    a=(1+16*b)*pow(F,-1,p)%p
    P=(1+16*a)*pow(b,-1,p)%p
    S.add((F,P))
 return S
sieves={}
counts=[]
for t in range(2,33):
 R=list(candidates(t))
 counts.append(len(R))
 print(t,len(R),end=' ')
 for p in range(7,500,3):
  if not R:break
  if not good(p):continue
  if p not in sieves:sieves[p]=cache(p)
  R=[(F,B,g) for F,B,g in R if F*B*(16+F)*(16+B)*g%p==0 or (F%p,B%p) in sieves[p]]
 print(max(sieves),len(R),flush=True)
 assert not R
assert counts==[12,16,7,16,12,19,13,31,23,36,22,66,48,74,36,99,91,154,66,169,169,209,128,252,165,249,174,404,288,421,219]
assert max(sieves)==313
print('All',sum(counts),'cubic endpoint candidates ruled out.')
