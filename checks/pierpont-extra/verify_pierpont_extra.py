"""Verify the free-factor variant of the Pierpont cover (see proof for domain).
Python >=3.9, no dependencies. Usage: python3 verify_pierpont_extra.py [pierpont_extra.json]
No factorisation, primality test, or search program is trusted by this check.
"""
import base64, json, struct, zlib
from collections import Counter
from math import gcd, lcm
from pathlib import Path
import sys

EDGE = 8
LIMIT = 30000
PERIODS = [180, 2520, 5040, 15120, 166320, 2162160]


def require(value):
    if not value:
        raise ValueError("failed arithmetic or coverage check")


def triple(n, x, y, z):
    require(min(x, y, z) > 0 and len({x, y, z}) == 3)
    require(4*x*y*z == n*(x*y+x*z+y*z))


def div(x,y):
    require(y > 0 and x % y == 0)
    return x // y


def instantiate(n, tag, s, a, b):
    # A convenient extra cross-check. The modular tests below, not just
    # this instance, establish the hypotheses throughout a whole class.
    require(n > s and n % 4 == 1)
    if tag in ('I', 'II'):
        h = gcd(a, b)
        A, B = a//h, b//h
        u = div(A+B,s)
        if tag == 'I':
            m = div(n*s+1,4*A*B)
            triple(n, m*u*A, m*u*B, n*m*A*B)
        else:
            m = div(n+s,4*A*B)
            triple(n, m*A*B, n*m*u*A, n*m*u*B)
    else:
        K = div(n+s,4)
        d = a*b if tag == 'F' else div(K*a,b)
        require((4*d+1) % s == 0)
        triple(n,K,div(n*K+n*n*d,s),div(n*K+div(K*K,d),s))


def residue(a,b,P,m):
    # Direct period verification on the actual gate modulus, not the
    # large common modulus or the exponent-period search heuristic.
    require(m > 0)
    w = pow(2,a,m)*pow(3,b,m) % m
    if a >= EDGE:
        require(w*(pow(2,P,m)-1) % m == 0)
    if b >= EDGE:
        require(w*(pow(3,P,m)-1) % m == 0)
    return (w+1) % m


def root11(a,b,P):
    require(a >= 4 and b >= 1 and a % 4 == 0 and b % 4 == 1)
    require(P % 4 == 0)
    if a >= EDGE:
        require(pow(2,P//4,11) in (1,10))
    if b >= EDGE:
        require(pow(3,P//4,11) in (1,10))
    start = pow(2,a//4,11)*pow(3,(b-1)//4,11) % 11
    require(start in (1,3,4,5,6,7,8,10))
    for x in {start,(-start)%11}:
        # Both signs must work. X is even. Check by an even lift of x.
        X = x + (11 if x % 2 else 0) + 22
        n = 1+3*X**4
        A,B = X*X//2-X+1,X*X//2+X+1
        require(3*A*B == div(n+11,4))
        D = [1,3,A,B,3*A,3*B,A*B,3*A*B]
        good = [(r,t) for r in D for t in D if (r+t)%11 == 0 and gcd(r*t,11)==1]
        require(bool(good))
        instantiate(n,'II',11,*good[0])


def gate(a,b,P,rec):
    tag, s, x, y = rec
    require(tag in ('I','II','M','F'))
    require(3 <= s <= LIMIT and s%4 == 3 and min(x,y)>0 and gcd(s,x*y)==1)
    m = lcm(4*x,4*y)
    if tag == 'M':
        m = lcm(m,s)
    r = residue(a,b,P,m)
    require(r % 4 == 1)
    total = r*s+1 if tag == 'I' else r+s
    require(total % (4*x) == total % (4*y) == 0)
    if tag in ('I','II'):
        require((x+y)%s == 0)
    elif tag == 'F':
        require((4*x*y+1)%s == 0)
    else:
        require((r*x+y)%s == 0)
    # This lift just checks the integer identity and distinctness;
    # the universal argument uses the residue checks and the written proof.
    instantiate(r+(LIMIT//m+1)*m,tag,s,x,y)


def children(x, P, Q):
    if x < EDGE:
        return (x,)
    return tuple(x+i*P for i in range(div(Q,P)))


def cube63(a,b,P):
    require(a>=3 and b>=6 and a%3 == b%3 == P%3 == 0)
    if a>=EDGE:
        require(pow(2,P//3,7)==1)
    if b>=EDGE:
        require(pow(3,P//3,7)==1)
    require(pow(2,a//3-1,7)*pow(3,b//3,7)%7 == 1)
    for v in range(63):
        if v%7 == 1 and v%9 == 0:
            require((2*(v*v-2*v+4)+1)%63 == 0)
            Y = v+63
            instantiate(1+8*Y**3, 'II',63,1,2*(Y*Y-2*Y+4))


def modulus(rules):
    Q = lcm(4,3,7,11)
    for r in rules:
        if r[0] == 'scale':
            Q = lcm(Q,r[1])
        elif r[0] in ('I','II','F','M'):
            tag,s,a,b = r
            Q = lcm(Q,4*a,4*b,s if tag=='M' else 1)
        else:
            require(r[0] in ('next','root','cube'))
    return Q


def free_exponent(Q):
    # E is a multiple of phi(l^v) at every prime power exactly dividing Q.
    E = lcm(12,18)
    t = Q
    f = []
    for p in range(2,100001):
        if t%p == 0:
            power = 1
            while t%p == 0:
                power *= p
                t //= p
            f.append((p,power))
            E = lcm(E,power-power//p)
        if t == 1:
            break
    require(t == 1 and E%12==0 and E%18==0)
    require(all(E%(power-power//p) == 0 for p,power in f))
    print('Q =',Q)
    print('E =',E,'; number of distinct primes of Q =',len(f))
    # The E/12 power of a unit is +/-1 mod 7 since 6 divides E/6.
    require(all(pow(x,E//12,7) in (1,6) for x in range(1,7)))
    return E


def verify(data):
    small = {}
    for n,x,y,z in data['triples']:
        require(all(type(t) is int for t in (n,x,y,z)))
        triple(n,x,y,z)
        small[n] = (x,y,z)
    Q = modulus(data['rules'])
    E = free_exponent(Q)
    require(Q%lcm(4,3,7,11)==0)
    # Z is positive, a unit modulo Q, Z**12 == 1 mod Q, Z == +/-1 mod 7.
    # Thus if Z > 1 it is odd, hence at least 3 and Z**12 > LIMIT.
    require(3**12 > LIMIT)
    require(all(pow(x,3,11) in (1,10) for x in range(1,11) if pow(x,12,11)==1))
    require(all(pow(x,4,7)==1 for x in (1,6)))
    # All n in the finite range, including a=0 and b=0, necessarily Z=1.
    small_pairs = 0
    a = 0
    while 1+2**a <= LIMIT:
        b = 0
        while 1+2**a*3**b <= LIMIT:
            n = 1+2**a*3**b
            if n != 2:
                require(n in small)
                small_pairs += 1
            else:
                require(a == b == 0)
            b += 1
        a += 1
    print('small positive-exponent or axis pairs with 2 < n <= 30000:',small_pairs)
    # The written proof covers a=0, a=1 and b=0 for all sizes.
    # Here a>=2, b>=1, including every fixed edge from these bounds to 7.
    rules = data['rules']
    require([stage[0] for stage in data['stages']] == PERIODS)
    P = PERIODS[0]
    pairs = [(a,b) for a in range(2,EDGE+P) for b in range(1,EDGE+P)]
    total_tests = 0
    all_counts = Counter()
    for M, stream in data['stages']:
        # Only row assignments are compressed. One little-endian uint16
        # per exponent row, in the deterministic order below.
        raw = zlib.decompress(base64.b64decode(stream, validate=True))
        ids = struct.unpack('<'+'H'*(len(raw)//2),raw)
        require(type(M) is int and M%P == 0)
        if M != P:
            pairs = [(a,b) for u,v in pairs
                     for a in children(u,P,M) for b in children(v,P,M)]
        P = M
        require(len(pairs) == len(ids) == len(set(pairs)))
        left = []
        for (a,b), index in zip(pairs,ids):
            require(2 <= a < EDGE+P and 1 <= b < EDGE+P)
            require(type(index) is int and 0 <= index < len(rules))
            rec = rules[index]
            require(rec and all(type(v) is int for v in rec[1:]))
            tag = rec[0]
            all_counts[tag] += 1
            if tag == 'next':
                left.append((a,b))
            elif tag == 'scale':
                _, q = rec
                require(Q%q==0 and q > 2 and q in small and residue(a,b,P,q) == 0)
            elif tag == 'cube':
                cube63(a,b,P)
            elif tag == 'root':
                root11(a,b,P)
            else:
                t,s,i,j = rec
                require(Q%(4*i) == Q%(4*j) == 0 and (t!='M' or Q%s == 0))
                gate(a,b,P,rec)
        print('period',P,'examined',len(pairs),'deferred',len(left))
        total_tests += len(pairs)
        pairs = left
    require(len(pairs) == 0)
    print('rule entries:',len(rules),'arithmetic triples:',len(small))
    print('row count including deferrals:',total_tests,dict(sorted(all_counts.items())))
    print('PASS: no outstanding exponent class.')


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('pierpont_extra.json')
    verify(json.loads(path.read_text(encoding='utf-8')))
