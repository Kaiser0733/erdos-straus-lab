"""w=1 dyadic lift. Python 3.9+, assertions enabled.
Depends on the two-corner reduction, elementary Proth-15 gate, and torsion-79 lemma."""
from math import gcd, prod, isqrt
from functools import lru_cache
assert __debug__
PRIMES=tuple(q for q in range(2,100001)
             if all(q%p for p in range(2,isqrt(q)+1)))
DIRECT=[79,131,151,159,303,371,395,471,911,1007,1383,1919,2519,3131,3247,3647,4295,4927,6419,6943,11843,12207,17423,35139,38719,41159,91519]
PAIRS=[3,7,11,15,19,23,31,43,47,55,59,63,71,79,83,87,91,95,103,107,111,119,127,143,155,159,167,179,191,203,215,231,239,251,255,271,303,319,323,335,339,355,383,407,419,451,459,467,471,479,495,511,519,527,539,547,551,559,579,599,607,623,635,639,647,655,659,679,687,759,779,791,803,815,899,935,943,959,971,975,983,995,1007,1039,1055,1059,1123,1143,1151,1199,1219,1227,1259,1311,1343,1359,1403,1419,1463,1479,1551,1679,1727,1799,1839,1871,2019,2159,2279,2483,2519,2639,2679,2751,2855,2927,2975,3239,3471,3939,4319,4331,4463,4523,4655,4847,5119,5339,5703,5855,6035,6335,6635,7199,8127,8655,9119,9215,9299,10735,10799,10863,11399,11935,14259,15519,16559,19239,24119,60735,233295]
assert all(s%4==3 for s in DIRECT+PAIRS)
def unit_part(period):
    # q^a | U iff q>=7 prime, q^a<=100000, and both powers are 1.
    u = 1
    for q in PRIMES[3:]:
        z = q
        while z <= 100000 and pow(2, period, z) == pow(3, period, z) == 1:
            u *= q
            z *= q
    assert pow(2, period, u) == pow(3, period, u) == 1
    return u




@lru_cache(maxsize=30000)
def divisors(n, square=False):
    # All inputs are supported on PRIMES, verified here.
    assert n >= 1
    out = [1]
    for q in PRIMES:
        if q*q > n:
            break
        if n % q:
            continue
        e = 0
        while n % q == 0:
            n //= q
            e += 1
        out = [a*q**j for a in out for j in range((1+int(square))*e+1)]
    if n > 1:
        assert n in PRIMES
        out = [a*n**j for a in out for j in range(2+int(square))]
    return tuple(out)


def certify(n, x, y, z):
    assert n > 1 and min(x,y,z) > 0
    assert 4*x*y*z == n*(x*y+x*z+y*z)
    if len({x,y,z}) < 3:
        assert n >= 26
        if y == z:
            a,t = y,x
        elif x == y:
            a,t = x,z
        else:
            a,t = x,y
        h = a//2
        b = h+1
        c = (a if a%2 else h)*b
        x,y,z = b,c,t
    assert min(x,y,z) > 0 and len({x,y,z}) == 3
    assert 4*x*y*z == n*(x*y+x*z+y*z)
    return x,y,z


@lru_cache(None)
def seed(q):
    assert q in PRIMES and q >= 3
    for x in range(q//4+1, 3*q//4+1):
        h, s = q*x, 4*x-q
        for d in divisors(h,True):
            y, r = divmod(h+d,s)
            z, t = divmod(h+h*h//d,s)
            if r == t == 0 and len({x,y,z}) == 3:
                return certify(q,x,y,z)
    raise AssertionError(q)


@lru_cache(None)
def direct(s):
    return {-pow(4*d,-1,s) % s: d for d in divisors((s+1)//4,True)}



@lru_cache(maxsize=9000)
def factors(n):
    assert n>0
    out=[]
    for q in PRIMES:
        if q*q>n:break
        if n%q:continue
        e=0
        while n%q==0:
            n//=q
            e+=1
        out.append((q,e))
    if n>1:
        assert n in PRIMES
        out.append((n,1))
    return out


@lru_cache(maxsize=2000)
def residues(F,s,power):
    # Avoid enumerating huge sets of divisors when F is very smooth.
    E={1}
    for q,e in factors(F):
        E={a*pow(q,j,s)%s for j in range(power*e+1) for a in E}
    return E


def pair(s,F,h,kind):
    assert gcd(F,s)==1
    E=residues(F,s,2)
    i=-pow(4,-1,s)%s
    if -F%s in E or i in E:return True
    if h is None:return False
    assert gcd(h,s)==1
    k=F*pow(h,-1,s)%s
    for j in (1,k,k*k):
        if (-h*j)%s in E or (kind=='K' and (i*j)%s in E):return True
    return False


def witness(n,M,dr):
    shared=gcd(n,M)
    if shared>1:
        seed(next(q for q in PRIMES if shared%q==0))
        return True
    for s,tab in dr:
        if n%s in tab:return True
    for s in PAIRS:
        for tag,H in (('K',(n+s)//4),('J',(n*s+1)//4)):
            F=gcd(H,M//4)
            if F>1 and pair(s,F,H%s if tag=='J' or M%s==0 else None,tag):
                return True
    return False


def gate(a,b,P,W):
 for q in ([3] if W==15 else [3,13]):
  x,y,z=a,b,P
  while x%q==y%q==z%q==0:
   x//=q;y//=q;z//=q
  if z%q==0 and ((x-y if W==15 else 4*x+y)%q):return True
 return False


@lru_cache(None)
def spec(W,P,m):
 J=P*m;M=unit_part(J)
 zz=5
 while J%(4*zz)==0:zz*=5
 M*=zz;old=2**14*3**8;L=M*old*5
 return M,L,W*old*pow(old,-1,M)%L

def lift(W,P,m):
 M,L,d=spec(W,P,m)
 assert P%30==0 and pow(2,P*m,M)==pow(3,P*m,M)==1
 dr=[(s,direct(s)) for s in DIRECT if L%s==0]
 for i in range(m):
  for j in range(m):
   if (i,j)==(0,0) or gate(P*i,P*j,P*m,W):continue
   n=1+d*pow(2,P*i,M)*pow(3,P*j,M)%L
   assert n%120==1
   assert witness(n,L,dr),(W,P,m,i,j)
 return P*m


@lru_cache(None)
def choices(W):
 if W==15:return (7,{5:0,6:1})
 T={}
 for q in range(1,79):
  for i in (0,1,2):
   for r in range(3):
    for d in range(1,401):
     if 400%d:continue
     v=(pow(q,i,79)*pow(2*pow(q,-1,79)%79,r,79)*d)%79
     if v in (-40%79,-pow(4,-1,79)%79):T[q]=(d,i,r)
 return (79,T)
@lru_cache(None)
def divs(M):
 V=[1]
 for p in range(3,400,2):
  h=1
  while M%p==0:
   h*=p;M//=p
  D=V[:]
  while h>1:
   V.extend(u*h for u in D);h//=p
 assert M==1
 return sorted(V)
SMALL=prod(x for x in range(3,500,2) if all(x%p for p in range(3,isqrt(x)+1,2)))
def generate(M,j,W):
 R,E=choices(W)
 D={a:{1:()} for a in (1,2,3)};out={}
 for m in divs(M):
  for c in range(1,6):
   T=m<<j;q=1+(T<<c)
   if q%R in (0,1) or (q>500 and gcd(q,SMALL)>1):continue
   if c==1 and q%3==1:continue
   if c>1 and q%3==2:continue
   p=pow(2,T,q)
   if p not in (1,q-1):continue
   r=pow(3,T,q)
   if r not in (1,q-1) or r*p==1:continue
   for a in list(D):
    if ((a&1 and p!=1)+((a>>1) and r!=1))%2!=1:continue
    Q=D[a]
    for x,F in list(Q.items()):
     y=x*q%R
     if y in Q or any(gcd(1+(mm<<(j+cc)),q)>1 for mm,cc in F):continue
     Q[y]=F+((m,c),)
     if y in E:out[a]=Q[y];D.pop(a);break
   if not D:return out
 return D

def dyad(W,P):
 j=(P&-P).bit_length()-1
 assert j>=4 and (P%6==0 if W==15 else P%78==0)
 R,E=choices(W)
 case=generate(P>>j,j,W)
 assert set(case)=={1,2,3} and all(type(v)==tuple for v in case.values()),(W,P,case)
 for a,F in case.items():
  q=1
  for m,c in F:
   v=1+(m<<(j+c))
   assert gcd(q,v)==1
   assert pow(2,2*P,v)==pow(3,2*P,v)==1
   assert pow(2,P*(a&1),v)*pow(3,P*(a>>1),v)%v==v-1
   q*=v
  assert q%8==1 and q%R in E
 return 2*P

def run(W,stages):
 P=55440
 for m in stages:
  if m>0:P=lift(W,P,m)
  else:
   while (P&-P)<(1<<(-m)):P=dyad(W,P)
  print(W,m,P,flush=True)
 return P

assert run(15,[3,13,5,17,19,-67])==218243025<<67
assert run(80,[2,3,13,17,2,-24,5,23,-51])==264188925<<51
