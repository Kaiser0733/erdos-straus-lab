"""A finite proof search for 4/(1 + 64 * 3**alpha * 5**beta).

All arithmetic is integral. Python 3.9+ standard library. Do not run with -O.
Each listed exponent pair is the least representative of a rectangular
progression, except coordinates < EDGE, which are fixed (never lifted).
Optional search only. The separate verifier independently reconstructs
all exponent rows, checks the rules and their period conditions, and
rejects any remaining class. Run without -O, redirect stdout to a file.
"""
from math import gcd, isqrt, lcm
from functools import lru_cache
from collections import Counter
assert __debug__
EDGE = 8
MAX_SHIFT = 30000
PRIME_LIMIT = 100000


def primes(n):
    ok = bytearray([1])*(n+1)
    for p in range(2, n+1):
        if ok[p]:
            yield p
            for j in range(p*p, n+1, p):
                ok[j] = 0


PRIMES = tuple(primes(PRIME_LIMIT))


@lru_cache(maxsize=60000)
def divisors(n):
    assert n > 0
    values = [1]
    for r in PRIMES:
        if r*r > n:
            break
        if n % r == 0:
            last = values[:]
            while n % r == 0:
                n //= r
                last = [a*r for a in last]
                values += last
    if n > 1:
        values.extend([a*n for a in values])
    return tuple(values)


def actual_triple_ok(n, tri):
    a, b, d = tri
    return (0 < min(tri) and len(set(tri)) == 3
            and 4*a*b*d == n*(a*b + b*d + a*d))


@lru_cache(None)
def explicit(n):
    """Only small actual inputs and scale divisors; not the modular proof."""
    if n == 2:
        return (1, 2, 2)
    assert n > 2
    for x in range(n//4 + 1, 3*n//4 + 1):
        s, h = 4*x-n, n*x
        # For an exact two-term residual, (s*y-h)(s*z-h)=h**2.
        for d in divisors(h*h):
            if d > h or (h+d) % s:
                continue
            y, a = divmod(h+d, s)
            z, b = divmod(h+h*h//d, s)
            if not a and not b and actual_triple_ok(n, (x,y,z)):
                return (x,y,z)
    raise AssertionError(('small unsolved', n))


UFIX=6
@lru_cache(None)
def moddata(period):
    L = (2**15)*(3*5)**EDGE
    active = [2,3,5]
    for r in PRIMES:
        if r < 7:
            continue
        prime_power = r
        while pow(3,period,prime_power)==pow(5,period,prime_power)==1:
            if prime_power == r:
                active.append(r)
            L *= r
            prime_power *= r
    return L,tuple(active),pow(3,period,L),pow(5,period,L)

def congruence(a,b,period):
    L,active,step3,step5=moddata(period)
    w = (pow(3,a,L)*pow(5,b,L)<<UFIX)%L
    if a >= EDGE:
        L = gcd(L, w*(step3-1))
    if b >= EDGE:
        L = gcd(L, w*(step5-1))
    assert L%4==0
    r = (1+w)%L
    return r,L,active

@lru_cache(None)
def fastmod(L,qcap):
    A=2**15*3**8*5**8
    for q in PRIMES:
        if q>qcap:break
        if q<7 or L%q:continue
        b=q
        while L%(b*q)==0:
            b*=q
        A*=b
    return gcd(L,A)

@lru_cache(None)
def rough(L):
    return tuple(p for p in PRIMES if p<500 and L%p==0)
def gateX(r,L,cap):
    h=L//4
    for s in range(3,cap+1,4):
        # For I and II small divisor pair
        for tag,size in [('II',(r+s)//4),('I',(r*s+1)//4)]:
            g=gcd(size,h)
            if g==1:continue
            G=divisors(g)
            E={a%s:a for a in G if gcd(a,s)==1}
            if len(E)>1:
                for t,x in E.items():
                    if (-t)%s in E:return tag,s,x,E[-t%s]
            for t,x in E.items():
                u=-pow(4*t,-1,s)%s
                if u in E:return ('F' if tag=='II' else 'FI'),s,x,E[u]
                if tag=='II' and L%s==0:
                    v=-t*r%s
                    if v in E:return 'M',s,x,E[v]
                    w=(r*r*u)%s
                    if w in E:return 'C',s,x,E[w]
                    w=(r*u)%s
                    if w in E:return 'B',s,x,E[w]
    return None
def testpair(a,b,P,cap,count=None):
    r,L,active=congruence(a,b,P)
    G=gcd(r,L)
    if G>1:return 'scale',next(q for q in active if G%q==0)
    start=(100,120) if P>30000 else (1000,0)
    for q,t in ([start,(281,400),(1103,800),(100000,cap)] if P>30000 else [(100000,cap)]):
        if t>cap:t=cap
        h=L if q==100000 else fastmod(L,q)
        x=r%h
        rec=gateX(x,h,t)
        if rec:
           if count is not None:count[(q,rec[0])]+=1
           return rec
        if q==281 or q==100000:
            for k in range(1,min(t//4,120)+1):
                g=gcd(4*k*x+1,h)
                if g<=1:continue
                f=next((d for d in divisors(g) if (d+1)%(4*k)==0),None)
                if f:
                    if count is not None:count[(q,'D')]+=1
                    return 'D',k,f
    return None

def children(a,P,M):
    return (a,) if a<EDGE else range(a,EDGE+M,P)
import sys, json, time
from collections import Counter

def ordinary(raw,a,b,P):
    if raw[0] in ('M','C','B') and len(raw)==4:
        s=raw[1]
        return raw+((1+64*pow(3,a,s)*pow(5,b,s))%s,)
    return raw

def base_rows():
    counts=Counter()
    rows=[(a,b) for a in range(1,180+EDGE) for b in range(EDGE+180)]
    P=180
    for M,cap in [(180,300),(360,400),(720,500),(5040,1200),(15120,2000),
                  (166320,4000),(2162160,5500)]:
        if M!=P:
            rows=[(a,b) for x,y in rows for a in children(x,P,M) for b in children(y,P,M)]
        P=M
        kept=[]
        for a,b in rows:
            if max(a,b)<EDGE and 1+64*3**a*5**b<=MAX_SHIFT:
                continue
            raw=testpair(a,b,P,cap)
            if raw is None:
                kept.append((a,b))
            else:
                rule=ordinary(raw,a,b,P)
                if rule:counts[rule]+=1
        print('base',P,len(rows),len(kept),len(counts),file=sys.stderr,flush=True)
        rows=kept
    return rows,counts,P

def finish(rows,counts,P):
    import base64,zlib
    if rows:raise ValueError(('uncovered',rows[:5]))
    triples=set(rec[1] for rec in counts if rec[0]=='scale')
    for a in range(1,MAX_SHIFT.bit_length()+1):
        for b in range(MAX_SHIFT.bit_length()+1):
            n=1+64*3**a*5**b
            if n<=MAX_SHIFT:triples.add(n)
    verified=[[q,*explicit(q)] for q in sorted(triples)]
    rules=[r for r,c in counts.most_common()]
    encoded=base64.b64encode(zlib.compress(json.dumps(rules,separators=(',',':')).encode(),9)).decode()
    print('rules',len(rules),'triples',len(verified),file=sys.stderr,flush=True)
    return json.dumps(dict(triples=verified,rules_zlib_b64=encoded),separators=(',',':'))

if __name__ == '__main__':
    print(finish(*base_rows()))
