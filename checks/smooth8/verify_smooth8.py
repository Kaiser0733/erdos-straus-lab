"""Check a congruence proof for all 1 + 8 * 3**v * 5**w (v,w >= 0).
Python 3.9+, standard library. Run:
    python3 verify_smooth8.py [smooth8.json]

The search, primality of any supplied factor, and the search's large common
modulus are not trusted. Each arithmetic gate is converted into its actual
congruence on n. Coverage and period tests are then recomputed from scratch.
"""
import base64, json, zlib, sys
from collections import Counter, defaultdict
from functools import lru_cache
from math import gcd, lcm
from pathlib import Path

EDGE = 8
BOUND = 30000
PERIODS = [180, 360, 720, 5040, 15120, 166320, 2162160]


def need(ok):
    if not ok:
        raise ValueError('arithmetic, lift or covering check failed')


def quotient(x,y):
    need(y>0 and x%y==0)
    return x//y


def triple(n,x,y,z):
    need(n>2 and min(x,y,z)>0 and len({x,y,z})==3)
    need(4*x*y*z == n*(x*y + x*z + y*z))


def instance(m,r):
    # One extra integral test, not the proof of all lifts.
    n=r+(BOUND//m+1)*m
    for _ in range(4):
        if n%4 == 1:
            return n
        n+=m
    raise ValueError('no odd lift in the intended class')


def pair(n,s,x,y,kind):
    need(min(x,y)>0 and gcd(x*y,s)==1 and (x+y)%s==0)
    g=gcd(x,y)
    A,B=x//g,y//g
    u=quotient(A+B,s)
    if kind=='I':
        h=quotient(n*s+1,4*A*B)
        triple(n,h*u*A,h*u*B,n*h*A*B)
    else:
        need(kind=='II')
        h=quotient(n+s,4*A*B)
        triple(n,h*A*B,n*h*u*A,n*h*u*B)


def mixed(n,s,d):
    K=quotient(n+s,4)
    need((4*d+1)%s==0)
    triple(n,K,quotient(n*K+n*n*d,s),quotient(n*K+quotient(K*K,d),s))


def gate(rule,small):
    tag=rule[0]
    need(all(type(x) is int for x in rule[1:]))
    if tag=='scale':
        _,q=rule
        need(q in small and q>2)
        return q,0
    if tag=='D':
        _,k,f=rule
        need(k>0 and f>0)
        x=quotient(f+1,4*k)
        r=(-x)%f
        n=instance(f,r)
        y=quotient(n+x,f)
        need(n==4*k*x*y-x-y)
        triple(n,k*x*y,n*k*x,n*k*y)
        return f,r
    need(tag in ('I','II','F','M','B','C','FI'))
    _,s,x,y=rule[:4]
    need(3<=s<=BOUND and s%4==3 and min(x,y)>0 and gcd(x*y,s)==1)
    b=4*lcm(x,y)
    if tag in ('B','M','C'):
        _,_,_,_,t=rule
        need(0<=t<s)
        m=b*s
        r=(-s+b*((t+s)*pow(b,-1,s)%s))%m
        need(r%s==t and (r+s)%b==0)
    else:
        need(len(rule)==4)
        m=b
        r=(-pow(s,-1,b) if tag in ('I','FI') else -s)%m
    need(r%4==1)
    h=r*s+1 if tag in ('I','FI') else r+s
    need(h%b==0)
    n=instance(m,r)
    K,T=(n+s)//4,(n*s+1)//4
    if tag in ('I','II'):
        need((x+y)%s==0)
        pair(n,s,x,y,tag)
    if tag=='FI':
        need((4*x*y+1)%s==0)
        pair(n,s,quotient(T,x),y,'I')
    if tag=='B':
        need((r+4*x*y)%s==0)
        pair(n,s,quotient(K,x),y,'II')
    if tag=='F':
        need((4*x*y+1)%s==0)
        mixed(n,s,x*y)
    if tag=='M':
        need((r*x+y)%s==0)
        mixed(n,s,quotient(K*x,y))
    if tag=='C':
        need((r*r+4*x*y)%s==0)
        mixed(n,s,quotient(K*K,x*y))
    return m,r


def quartic(v,w,P):
    # n=1+24Y^4 with Y possibly odd. Avoid half-integer labels.
    if v%4!=1 or w%4!=0 or w<4 or P%72!=0:
        return False
    y=pow(3,(v-1)//4,95)*pow(5,w//4,95)%95
    if y not in (20,75):
        return False
    if v>=EDGE:
        need(y*(pow(3,P//4,95)-1)%95==0)
    if w>=EDGE:
        need(y*(pow(5,P//4,95)-1)%95==0)
    sign=1 if y==20 else -1
    D=18*(y*y+2*sign*y+2)
    need((4*D+1)%95==0)
    n=1+24*y**4
    need(6*(y*y-2*y+2)*(y*y+2*y+2)==quotient(n+95,4))
    mixed(n,95,D)
    return True


def children(a,P,M):
    if a<EDGE:
        return (a,)
    return tuple(a+i*P for i in range(quotient(M,P)))


def verify(data):
    small=set()
    for row in data['triples']:
        need(all(type(x) is int for x in row))
        triple(*row)
        small.add(row[0])
    checked=0
    # v=0 is elementary for all w. Here all v>=1, including the w=0 edge.
    for v in range(1,BOUND.bit_length()+1):
        for w in range(BOUND.bit_length()+1):
            n=1+8*3**v*5**w
            if n<=BOUND:
                need(n in small)
                checked+=1
    print('small pairs:',checked,'total directly checked triples:',len(small))
    raw=zlib.decompress(base64.b64decode(data['rules_zlib_b64'],validate=True))
    rules=json.loads(raw)
    conditions=[gate(r,small) for r in rules]
    print('rules:',len(rules),dict(sorted(Counter(t[0] for t in rules).items())))
    # Each rule above is valid for n==r mod m and n==1 mod4, n>BOUND.
    # Class membership forces 8*3^v*5^w == r-1 mod m. Test TOTAL
    # invariance under each independent lift, including both fixed axes.
    @lru_cache(None)
    def menu(P,x,y):
        tests=defaultdict(set)
        for m,r in conditions:
            if x and (r-1)*(pow(3,P,m)-1)%m:continue
            if y and (r-1)*(pow(5,P,m)-1)%m:continue
            tests[m].add(r)
        L=lcm(*tests.keys())
        return L,tuple(tests.items())

    used=Counter()
    def covers(v,w,P):
        need(1<=v<EDGE+P and 0<=w<EDGE+P)
        if max(v,w)<EDGE and 1+8*3**v*5**w<=BOUND:
            need(1+8*3**v*5**w in small)
            used['fixed small']+=1
            return True
        if v%3==0 and w%3==0 and P%3==0:
            # Divisor 1+2*3**(v/3)*5**(w/3) is 3 mod 4.
            used['cube']+=1
            return True
        if quartic(v,w,P):
            used['quartic']+=1
            return True
        L,tests=menu(P,v>=EDGE,w>=EDGE)
        n=(1+8*pow(3,v,L)*pow(5,w,L))%L
        for m,accept in tests:
            if n%m in accept:
                used['ordinary']+=1
                return True
        return False

    P=PERIODS[0]
    rows=[(v,w) for v in range(1,EDGE+P) for w in range(EDGE+P)]
    total=0
    for M in PERIODS:
        need(M%P==0)
        if M!=P:
            rows=[(a,b) for v,w in rows for a in children(v,P,M)
                  for b in children(w,P,M)]
        P=M
        need(len(set(rows))==len(rows))
        total+=len(rows)
        left=[(v,w) for v,w in rows if not covers(v,w,P)]
        print('period',P,'examined',len(rows),'deferred',len(left),flush=True)
        rows=left

    # A hint may choose a different final multiplier for each remaining row.
    # Re-test every child in both coordinate directions; no projection
    # heuristic is used or trusted in this checker.
    hints={}
    for a,b,h in data['lifts']:
        need(all(type(x) is int for x in (a,b,h)))
        need(h in (2,3,5,17,19,23,29))
        hints[a,b]=h
    adaptive=Counter()
    for v,w in rows:
        h=hints[v,w]
        adaptive[h]+=1
        M=P*h
        for a in children(v,P,M):
            for b in children(w,P,M):
                need(covers(a,b,M))
                total+=1
    print('adaptive parent counts:',dict(sorted(adaptive.items())))
    print('rows including deferrals:',total,'covered:',dict(used))
    print('PASS: no exponent class remains.')


if __name__=='__main__':
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('smooth8.json')
    verify(json.loads(path.read_text(encoding='utf-8')))
