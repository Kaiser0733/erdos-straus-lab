import sys, json, zlib, base64, struct, hashlib
from itertools import product
from collections import Counter
from functools import lru_cache
from math import gcd,lcm

if not __debug__:
    raise RuntimeError("Run without Python optimization: this verifier uses assert.")

def eq(n,tr):
    x,y,z=tr
    return n>2 and min(tr)>0 and len({x,y,z})==3 and 4*x*y*z==n*(x*y+x*z+y*z)
def div(x,b):
    q,r=divmod(x,b)
    assert r==0, (x,b)
    return q
def triple(n,rule):
    tag,s,a,b=rule
    K=div(n+s,4)
    if tag in ("I","II"):
        g=gcd(a,b); A=a//g; B=b//g
        u=div(A+B,s)
        m=div(div(n*s+1,4) if tag=="I" else K,A*B)
        if tag=="I": return (m*u*A,m*u*B,n*m*A*B)
        return (m*A*B,n*m*u*A,n*m*u*B)
    d=div(K*a,b) if tag=="M" else a*b
    return (K,div(n*K+n*n*d,s),div(n*K+div(K*K,d),s))
def root_rule(a,b):
    X=2**(a//4)*3**((b-1)//4)
    A=X*X//2-X+1; B=X*X//2+X+1
    v=X%11
    if v>5: A,B=B,A; v=11-v
    s,t={1:(3,B),3:(3,A),4:(1,A*B),5:(B,3*A)}[v]
    return ("II",11,s,t)
def lown(a,b,maxn):
    return a+b<=maxn.bit_length() and 2**a*3**b+1<=maxn
def each_corner(a,b,P):
    return product((a,) if a<8 else (a,a+P),
                   (b,) if b<8 else (b,b+P))
def invariant(a,b,P,m):
    vals={((pow(2,i,m)*pow(3,j,m))+1)%m for i,j in each_corner(a,b,P)}
    assert len(vals)==1,(a,b,P,m,vals)
    return vals.pop()

def verify(data):
    assert set(data)=={"rules","triples","stages"}
    rule=data["rules"]; verifytriple={}
    for n,x,y,z in data["triples"]:
        assert n not in verifytriple and eq(n,(x,y,z)), (n,x,y,z)
        verifytriple[n]=(x,y,z)
    smalls={2**a*3**b+1 for a in range(16) for b in range(11)
            if 2<2**a*3**b+1<=30000}
    assert len(smalls)==81 and smalls<=verifytriple.keys()
    assert (1,2,2).count(2)==2 and 4*1*2*2==2*(1*2+1*2+2*2)
    direct=0
    triples_by_tag=Counter()
    nonunit=Counter()
    low_gates=[]
    root_cases=Counter()
    stages=data["stages"]
    assert [r[0] for r in stages]==[180,2520,5040,15120,166320,2162160]
    Pold=180
    deferred=list(product(range(2,188),range(1,188)))
    finishes={}
    for P,enc in stages:
        J=div(P,Pold)
        rows=list((a+i*Pold,b+j*Pold)
                    for a,b in deferred for i in range(J if a>=8 else 1)
                    for j in range(J if b>=8 else 1))
        assert all(2<=a<8+P and 1<=b<8+P for a,b in rows)
        assert len(rows)==len(set(rows))
        zs=zlib.decompressobj()
        barr=zs.decompress(base64.b64decode(enc,validate=True))+zs.flush()
        assert zs.eof and not zs.unused_data and len(barr)==2*len(rows)
        ix=tuple(u[0] for u in struct.iter_unpack('<H',barr))
        deferred=[]
        for (a,b),i in zip(rows,ix):
            assert 0<=i<len(rule)
            spec=rule[i]; tag=spec[0]
            if tag=="next":
                deferred.append((a,b))
                continue
            finishes[a,b,P]=tuple(spec)
            if tag=="fixed":
                n=2**a*3**b+1
                assert a<8 and b<8 and n in verifytriple
            elif tag=="scale":
                d=spec[1]
                assert d in verifytriple and invariant(a,b,P,d)==0
            elif tag=="descent":
                d=spec[1]
                assert d>=3 and d%2 and all(i%d==0 and j%d==0
                      for i,j in each_corner(a,b,P))
                assert a//d>=1 and b//d>=1
            elif tag=="root":
                rs=set()
                for i,j in each_corner(a,b,P):
                    assert i>=4 and i%4==0 and j%4==1
                    rs.add(pow(2,i//4,11)*pow(3,(j-1)//4,11)%11)
                positive=min(rs)
                assert rs<={positive,(-positive)%11}
                for v in {positive,(-positive)%11}:
                    sign = v>5
                    w=11-v if sign else v
                    assert w in [1,3,4,5]
                    A=(6*v*v-v+1)%11
                    B=(6*v*v+v+1)%11
                    if sign: A,B=B,A
                    su,sv={1:(3,B),3:(3,A),4:(1,A*B),5:(B,3*A)}[w]
                    assert (su+sv)%11==0 and su%11 and sv%11
                root_cases[min(positive,11-positive)]+=1
            else:
                assert tag in ("I","II","M","F"), (tag,a,b,P)
                _,s,u,v=spec
                assert 3<=s<=30000 and s%4==3 and u>0 and v>0 and gcd(s,u*v)==1
                m=lcm(4*u,4*v,s if tag=="M" else 1)
                n0=invariant(a,b,P,m)
                residue=n0*s+1 if tag=="I" else n0+s
                assert residue%(4*u)==residue%(4*v)==0,(a,b,P,spec,n0)
                assert {"I":u+v,"II":u+v,"M":n0*u+v,"F":4*u*v+1}[tag]%s==0
                if lown(a,b,30000):
                    low_gates.append((a,b,tag))
                if tag in ("M","F"):
                    mod=lcm(m,s)
                    n1=invariant(a,b,P,mod) if tag=="M" else (2**a if a<8 else pow(2,a,s))*(3**b if b<8 else pow(3,b,s))+1
                    nonunit[tag]+=gcd(n1,s)>1
            if a+b<=512:
                n=2**a*3**b+1
                if tag in ("I","II","M","F","root") and n>30000:
                    got=triple(n,root_rule(a,b) if tag=="root" else spec)
                    assert eq(n,got),(a,b,P,spec)
                    direct+=1
                    triples_by_tag[tag]+=1
        print(P,len(rows),len(deferred))
        Pold=P
    assert not deferred
    print("exact representative cross products", direct,dict(triples_by_tag))
    print("min representative <= 30000 uses fixed-small path",len(low_gates))
    print("root classes",dict(root_cases))
    print("M/F nonunit representatives",dict(nonunit))
    print("verified small triples",len(smalls),"and total explicit",len(verifytriple))
    return finishes,verifytriple


def choose(a,b,fin,explicit):
    n=2**a*3**b+1
    if n==2: return (1,2,2)
    if a==0:
        if n%4==0:
            m=n//4
            return (2*m,3*m,6*m)
        m=n//2; x=(m+1)//2; d=m*x
        return (x,d+1,d*(d+1))
    if a==1:
        x=(n+1)//4; d=n*x
        return (x,d+1,d*(d+1))
    if b==0:
        if n%3==0: return (n//3,4*n//3,4*n)
        d=(n+1)//3
        return (n,d,n*d)
    if n<=30000: return explicit[n]
    for P in (180,2520,5040,15120,166320,2162160):
        a0=a if a<8 else 8+((a-8)%P)
        b0=b if b<8 else 8+((b-8)%P)
        r=fin.get((a0,b0,P))
        if r is None: continue
        tag=r[0]
        if tag=="fixed": return explicit[n]
        if tag=="scale":
            d=r[1]; ns=div(n,d)
            return tuple(ns*v for v in explicit[d])
        if tag=="descent":
            d=r[1]; u=div(a,d); v=div(b,d)
            ns=div(n,2**u*3**v+1)
            return tuple(ns*z for z in choose(u,v,fin,explicit))
        return triple(n,root_rule(a,b) if tag=="root" else r)
    raise ValueError((a,b))

def inspect(fin,explicit):
    for a,b in product(range(81),repeat=2):
        if a or b:
            assert eq(2**a*3**b+1,choose(a,b,fin,explicit)),(a,b)
    print("full 0..80 exponent grid excluding n=2 verifies",81**2-1)
    assert eq(30021,triple(30021,("F",3,1,2)))
    print("nonunit F synthetic check", triple(30021,("F",3,1,2)))

if __name__=="__main__":
    raw=open(sys.argv[1],"rb").read()
    print("certificate sha256",hashlib.sha256(raw).hexdigest())
    fin, explicit=verify(json.loads(raw))
    if len(sys.argv)==2:
        inspect(fin,explicit)
    elif len(sys.argv)==4:
        a,b=map(int,sys.argv[2:])
        if min(a,b)<0:raise ValueError("Exponents must be nonnegative integers")
        n=2**a*3**b+1
        ans=choose(a,b,fin,explicit)
        assert (n==2 and ans==(1,2,2)) or eq(n,ans)
        if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)
        print("n =",n)
        print("split =",ans)
    else:
        raise ValueError("Usage: python3 referee.py certificate.json [alpha beta]")