"""Independent projected lift checker. Requires the conclusion of adaptive-w1-dyadic.md.
Python 3.9+, keep assertions enabled. No external packages."""
from math import gcd, prod, isqrt
from functools import lru_cache
assert __debug__
PRIMES=tuple(q for q in range(2,200001)
             if all(q%p for p in range(2,isqrt(q)+1)))
DIRECT=[447,695,1103,1115,1475,2519,4031,9311,12287,14103,18863,23319,36959,41967,65799,83039,96491]
PAIRS=[3,7,11,15,23,31,35,39,47,51,55,59,63,71,79,83,87,91,95,99,103,107,115,119,127,139,143,167,175,191,199,211,215,219,223,231,239,251,255,263,271,275,279,287,291,299,303,307,311,319,323,327,335,339,355,375,383,391,395,399,415,419,439,463,467,479,495,507,511,515,523,527,535,539,551,567,579,599,623,639,647,655,659,663,679,687,699,719,755,759,803,831,899,911,943,959,975,983,1007,1083,1095,1103,1111,1135,1151,1199,1219,1239,1259,1283,1311,1319,1403,1427,1439,1463,1475,1483,1487,1523,1571,1599,1607,1631,1655,1659,1679,1711,1727,1799,1871,1895,1939,1991,1999,2103,2107,2123,2159,2275,2375,2383,2591,2623,2655,2675,2735,2799,2879,2927,2975,2999,3031,3059,3159,3163,3199,3239,3351,3383,3455,3519,3775,3839,3911,4359,4463,4535,4655,4931,4975,5039,5167,5279,5327,5403,5703,6215,6383,6431,6799,6959,7075,7119,7199,7271,7351,7423,7991,8099,8135,8895,9023,9215,9287,9487,9839,9879,10199,10603,10847,11591,11663,12239,12351,12711,13039,13227,13499,13751,13823,14047,16135,16775,18359,18863,20195,20283,20459,23823,25595,27575,30863,32415,36231,36239,37835,45359,45939,48287,52127,64103,70987,110851,118079,148319,151455,153599,156383,186203,326879]
assert all(s%4==3 for s in DIRECT+PAIRS)
def unit_part(period):
    # q^a | U iff q>=7 prime, q^a<=200000, and both powers are 1.
    u = 1
    for q in PRIMES[3:]:
        z = q
        while z <= 200000 and pow(2, period, z) == pow(3, period, z) == 1:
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


def lift(W,P,m,U=0,V=0):
 M,L,d=spec(W,P,m)
 assert P%30==0 and pow(2,P*m,M)==pow(3,P*m,M)==1
 dr=[(s,direct(s)) for s in DIRECT if L%s==0]
 X=[pow(2,U,M)]
 Y=[pow(3,V,M)]
 B=pow(2,P,M);C0=pow(3,P,M)
 for k in range(m-1):X.append(X[-1]*B%M);Y.append(Y[-1]*C0%M)
 for i in range(m):
  for j in range(m):
   x,y=U+P*i,V+P*j
   if (x,y)==(0,0) or gate(x,y,P*m,W):continue
   n=1+d*X[i]*Y[j]%L
   assert n%120==1
   if W==15 and m==29 and (i,j)==(1,2):
    A,C,F=1,200,1362559
    assert L%(4*A*C)==L%F==0
    assert (n+F)%(4*A*C)==(n*C+A)%F==0
   elif W==15 and m==29 and (i,j)==(16,10):
    lift(W,P*m,23,x,y)
   else:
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

def project(W,M,start,rows):
 r,c=(3,1) if W==15 else (39,-4)
 R,Z=choices(W)
 pairs=[(1,v) for v in range(64)]+[(u,1) for u in range(0,64,2)]
 for j,row in enumerate(rows,start):
  P=M<<j
  Q=1;data=[]
  for d in row:
   q=1+(d<<j)
   assert q>1 and q%8==1 and gcd(q,Q)==gcd(q,6)==1
   Q*=q
   x,y=pow(2,r*P,q),pow(3,r*P,q)
   assert pow(x,64,q)==pow(y,64,q)==1
   assert pow(2,64*P,q)*pow(3,c*64*P,q)%q==1
   data.append((q,x,y))
  for u,v in pairs:
   F={1}
   for q,x,y in data:
    if pow(x,u,q)*pow(y,v,q)%q==q-1:F|={q*f%R for f in F}
   assert any(f in Z for f in F),(W,j,u,v,F)
 print(W,len(rows),len(rows)*len(pairs),M<<(start+len(rows)))
 return M<<(start+len(rows))

ROWS15=[[1020,7106,243542,3616598700],[780,16150],[684,15950],[15444,461890],[156,650,2090,172260],[64090,248820],[170,1836],[10,33060,504900],[9350,33660],[58,5508],[50,302940],[8398,34452],[36,168300,1030370],[22,22620],[26,297540],[660,1980],[540,15950,18734],[130,348],[3060,7106,9350,32604],[11700,93670],[170,204,1430,9900,157586],[190,3876,11050,97812],[468,468350,504900],[108,5434,32604,51300],[157586,168300],[58,130,11628],[110,23868],[228,234900,639540],[54230,97812],[228,5700,29172],[2508,87516],[1870,77220],[950,453492],[19380,25740,41470],[15660,177650,6088550],[58,348,12540],[11220,29700],[540,550,41470],[2090,26100],[540,2244,5434],[3420,33060,54230],[780,74100,21918780],[96900,13394810],[190,612],[1740,3460860],[418,9396,2076516],[13260,27170,163020],[1020,2052,56100],[684,1044,7956,4988412],[442,14820],[12350,24650,128700],[17100,41470],[3060,9180],[8398,195228],[8700,37620],[2244,24310,33060,3460860],[780,19140,3672238680],[396,2052,209950],[374,34884],[32604,64090],[198900,23637900],[130,3828,1467180],[8430300,197269020],[7524,209950],[27170,585684],[348,60610],[900,3060,198900],[1870,3420,11484,19380],[1020,2210],[4212,4930,174420],[19380,26676,2309450],[26100,58140],[639540,6182220],[5148,723319740],[396,195228],[58,684,113100],[5916,27170],[27550,77220,564300],[494,15660,33060],[34,6612,29172],[2210,15300]]
ROWS80=[[14,350,18564,19380],[322,5700],[228,1140,1190],[70,2964],[350,29700],[190,1140],[7106,9900],[17388,32890],[2340,15470,34034,41990],[190,420,2002,16380,20196],[770,6900,11340],[238,322,3094,62244,119340],[506,924,4862,34884],[12,74290],[1190,1428],[442,8580,21420],[7106,10010,28980],[46,3276,1505350],[156,660,3458,27170,46046],[1260,3850],[156,2090],[598,1932,9828],[1836,92378,393300],[6300,11050],[2772,3542],[5508,6118,100980],[27170,39780,64260],[598,1428,2530,13860],[2244,8316,738530],[4522,29172,445740],[26,204,374,9660],[190,9900,12012],[540,1190,9614],[10,2926,5100,173052],[3060,9350],[11700,50830],[204,350,3300],[190,21420],[468,41990],[108,4284,5434],[14,47196],[252,58786],[110,170,494,2340],[154,228,5460],[350,8316],[4788,5700,23940],[1260,2508,53820],[77350,361284,624910],[950,25116,69300],[442,4186,20748],[14630,36036,88550],[322,12540],[4862,14364,46046],[2508,3850],[2090,14820],[540,77350],[3420,4692,15470,104006],[780,2530,11628,12012,284050],[7106,78660,96900],[612,1150,2530,51612,298452],[3542,46046,161460],[20748,77350],[770,118404],[1020,11362,21850,23100,32292],[684,2244,1200914],[38038,75348],[12350,23460,1352078],[3094,17100,77350,89100],[3060,5720330],[152950,170170,359100,612612],[1404,86450],[2484,50830],[324,2100,16380],[22,2052,10260,13090,50050,64260,209950],[3588,1151150],[22,21252],[9660,12650,15180,164450],[130,6118,53820,406980],[506,1596,20196,1883700],[442,639540],[494,20700,27170],[87780,103740,135850],[12650,30590,89700],[1870,19380,215050],[4862,71604],[3588,42900,58786,284050],[770,42228],[780,1260,4620],[9350,18564,41580,1151150],[5148,5508,7980,48070,300300],[1430,164220],[684,4284,6118,32292],[276,1190],[646,3910,27300,77220],[350,160550,168300],[5460,77350],[170,9614,15300],[46332,51612,108108,304980,358020,782782,1144066],[15180,23100,1243550]]
M15,M80=218243025,264188925
M15=lift(15,M15<<24,29)>>24
M80=lift(80,M80<<24,19)>>24
assert project(15,M15,67,ROWS15)==6329047725<<148
assert project(80,M80,51,ROWS80)==5019589575<<150
