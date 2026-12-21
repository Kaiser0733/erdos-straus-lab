"""A finite proof search for 4/(1 + 2**alpha * 3**beta).

All arithmetic is integral. Python 3.9+ standard library. Do not run with -O.
Each listed exponent pair is the least representative of a rectangular
progression, except coordinates < EDGE, which are fixed (never lifted).
The audit below checks each certificate at the level of modular conditions,
not by assuming the represented n is prime. See companion proof for why
these conditions give distinct positive integer denominators.
"""
from math import gcd, isqrt, lcm
from functools import lru_cache
from collections import Counter
import base64, json, struct, zlib
import sys

def status(*args,**kwargs):
    print(*args, file=sys.stderr, **kwargs)

RULES = {("next",): 0}
STAGES = []
SMALL = {}

def emit(record):
    return RULES.setdefault(record,len(RULES))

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
                SMALL[n] = [x,y,z]
                return (x,y,z)
    raise AssertionError(('small unsolved', n))


def small_cases():
    count = 0
    for a in range(MAX_SHIFT.bit_length()+1):
        for b in range(MAX_SHIFT.bit_length()+1):
            n = 1 + 2**a * 3**b
            if 2 < n <= MAX_SHIFT:
                assert actual_triple_ok(n, explicit(n))
                count += 1
    status('Direct small cases:', count, flush=True)


@lru_cache(None)
def moddata(period):
    assert period % 180 == 0
    L = (2*3)**EDGE
    active = [2, 3]
    for r in PRIMES:
        if r < 5:
            continue
        prime_power = r
        while pow(2, period, prime_power) == pow(3, period, prime_power) == 1:
            if prime_power == r:
                active.append(r)
            L *= r
            prime_power *= r
    return L, tuple(active), pow(2,period,L), pow(3,period,L)


def congruence(a, b, period):
    L, active, step2, step3 = moddata(period)
    w = pow(2,a,L)*pow(3,b,L) % L
    # Restrict the modulus to the part on which each allowed lift preserves w.
    if a >= EDGE:
        L = gcd(L, w*(step2-1))
    if b >= EDGE:
        L = gcd(L, w*(step3-1))
    assert L % 4 == 0
    r = (1+w) % L
    assert r % 4 == 1
    return r, L, active


def gate(r, L, cap):
    """Return (channel, shift, first divisor, second divisor), or None."""
    for s in range(3, cap+1, 4):
        if gcd(r,s) != 1:
            continue
        for channel, size in [('II',(r+s)//4), ('I',(r*s+1)//4)]:
            g = gcd(size,L//4)
            if g == 1:
                continue
            divs = divisors(g)
            E = {a % s:a for a in divs}
            for a in divs:
                if -a % s in E:
                    return channel,s,a,E[-a % s]
            if channel != 'II':
                continue
            for a in divs:
                if L % s == 0 and -r*a % s in E:
                    return 'M',s,a,E[-r*a % s]
                target = -pow(4*a,-1,s) % s
                if target in E:
                    return 'F',s,a,E[target]
    return None


def audit_gate(r,L,record):
    tag,s,a,b = record
    assert 3 <= s <= MAX_SHIFT and s % 4 == 3
    assert a > 0 and b > 0 and gcd(s,a*b) == 1
    if tag == 'I':
        # Need 4a and 4b to divide n*s+1 for every n == r mod L.
        assert (r*s+1) % (4*a) == (r*s+1) % (4*b) == 0
        assert L*s % (4*a) == L*s % (4*b) == 0
    else:
        assert (r+s) % (4*a) == (r+s) % (4*b) == 0
        assert L % (4*a) == L % (4*b) == 0
    if tag == 'M':
        assert (r*a+b) % s == L*a % s == 0
    elif tag == 'F':
        assert (4*a*b+1) % s == 0
    else:
        assert tag in ('I','II') and (a+b) % s == 0


def fourth(a,b,period):
    if a % 4 or b % 4 != 1:
        return False
    assert a >= 4 and b >= 1
    # X**2 has the same residue modulo 11 for every lift.
    assert pow(2,period//2,11) == pow(3,period//2,11) == 1
    x = pow(2,a//4,11)*pow(3,(b-1)//4,11) % 11
    for y in (x,-x):
        A,B = (6*y*y+y+1)%11,(6*y*y-y+1)%11
        D = [1,3,A,B,3*A,3*B,A*B,3*A*B]
        n = (1+3*y**4)%11
        if not any((i+j)%11 == 0 for i in D for j in D):
            return False
        assert n != 0 and all(gcd(d,11)==1 for d in D)
    return True


def certify(a,b,period,cap):
    assert 2 <= a < EDGE+period and 1 <= b < EDGE+period
    if a < EDGE and b < EDGE:
        n = 1 + 2**a * 3**b
        assert actual_triple_ok(n, explicit(n))
        return ('fixed',)
    odd = gcd(a,b,period)
    while odd % 2 == 0:
        odd //= 2
    if odd > 1:
        return ('descent',odd)
    if fourth(a,b,period):
        return ('root',)
    r,L,active = congruence(a,b,period)
    g = gcd(r,L)
    if g > 1:
        q = next(p for p in active if g % p == 0)
        assert q > 2 and actual_triple_ok(q, explicit(q))
        return ('scale',q)
    rec = gate(r,L,cap)
    if not rec:
        return None
    audit_gate(r,L,rec)
    return rec


def children(a, old, new):
    if a < EDGE:
        return (a,)
    return range(a, EDGE+new, old)


def check(pairs,period,cap,name=''):
    counts = Counter()
    records = []
    remaining = []
    for a,b in pairs:
        verdict = certify(a,b,period,cap)
        counts[verdict[0] if verdict else "next"] += 1
        records.append(emit(verdict or ("next",)))
        if verdict is None:
            remaining.append((a,b))
    status(name, 'period',period, 'cap',cap, 'tested',sum(counts.values()),
          'remain',len(remaining), 'counts',dict(counts),flush=True)
    raw = struct.pack('<'+'H'*len(records),*records)
    STAGES.append([period,base64.b64encode(zlib.compress(raw,9)).decode()])
    return remaining


def lift(prev, old, new, cap):
    assert new % old == 0
    return check(((a,b) for x,y in prev
                  for a in children(x,old,new) for b in children(y,old,new)),new,cap)


def start():
    small_cases()
    period = 180
    pool = ((a,b) for a in range(2,EDGE+period) for b in range(1,EDGE+period))
    R = check(pool,period,1200)
    status('initial remainder',R,flush=True)
    R = lift(R,period,2520,4000)
    R = lift(R,2520,5040,4000)
    status('5040 remainder',R,flush=True)
    return R

if __name__ == '__main__':
    R = start()
    R = lift(R,5040,15120,5500)
    R = lift(R,15120,166320,8500)
    R = lift(R,166320,2162160,MAX_SHIFT)
    status("Final:",R)
    assert not R

    result={"rules":list(RULES),"triples":sorted([[n]+list(t) for n,t in SMALL.items()]),"stages":STAGES}
    print(json.dumps(result,separators=(",",":")))
