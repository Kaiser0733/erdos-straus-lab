"""Exact proof certificate: N=1+2^u 3^v 5^w; see companion note.
u,v>=0; w>0 congruent to 2,3,4,5 modulo W_PERIOD.
Python 3.9+, standard library, run without -O. solve(u,v,w) is optional.
"""
from functools import lru_cache
from math import gcd, isqrt
assert __debug__

W_PERIOD = 77_837_760
PERIODS = (12, 60, 180, 360, 720, 5040, 55440, 720720, 2162160, 6486480)
PRIMES = tuple(p for p in range(2, 15001)
               if all(p % d for d in range(2, isqrt(p)+1)))
DIRECT = (
    23, 87, 71, 43, 215, 203, 127, 559, 319, 335, 11, 551, 923, 199,
    1247, 339, 211, 67, 79, 95, 19, 119, 2159, 159, 1595, 2379, 111, 623,
    527, 899, 1055, 131, 7, 31, 2623, 1655, 2911, 1679, 1139, 2135, 791, 6335,
    1967, 3383, 943, 1263, 1311, 287, 4047, 143, 1591, 3479, 631, 5183, 6119, 2599,
    2651, 4147, 12935, 1479, 991, 679, 3587, 371, 4319, 2743, 2359, 1763, 655, 5207,
    10295, 2107, 6215, 3439, 463, 4263, 3059, 9599, 1295, 24395, 3503, 8159, 1519, 2759,
    15775, 219, 4407, 331, 183, 1455, 30175, 4631, 15135, 5339, 2255, 1011, 26543, 407,
    12319, 935, 1403, 4367, 3567, 39, 12383, 25871, 15455, 20679, 471, 6935, 33439, 38703,
    14559, 615, 3219, 5159, 247, 4255, 731, 32879, 4895, 871, 2147, 5655, 543, 6887,
    395, 13051, 779, 5439, 14351, 30783, 5619, 5335, 3471, 7783, 1991, 16891, 8435, 4087,
    1343, 1983, 11135, 399, 3827, 3279, 671, 859, 6351, 3115, 5695, 4711, 3799, 2279,
    3647, 259, 8987, 8967, 6167, 25543, 25675, 323, 911, 6499, 703, 20855, 15575, 5719,
    979, 44099, 12727, 2735, 12207, 35139, 31279, 3443, 4715, 13271, 21515, 9039, 2059, 17935,
    8099, 14531, 33263, 22503, 13079, 15351, 27047, 8439, 33755, 1191, 19135, 7871, 939, 13135,
    8255, 13715, 14663, 1691, 5771, 7543, 14839, 9247, 33799, 4859, 30095, 2703, 14735, 13427,
    10339, 4623, 17071, 36991, 20467, 25259, 47879, 8815, 16523, 7751, 8023, 8583, 271, 16415,
    5543, 16739, 18615, 43043, 4699, 6051, 5963, 19951, 455, 27559, 18779, 37815, 1943, 6083,
    1419, 32015, 38735, 43239, 12543, 10727, 22939, 1271, 13215, 18983, 10015, 2003, 4991, 6019,
    6943, 15407, 37555, 327, 16847, 7023, 7807, 8591, 48415, 9503, 14299, 28423, 41207, 1651,
    16159, 22099, 39479, 2311, 4355, 25531, 36815, 10299, 15479, 14119, 31471, 35967, 38191, 5627,
    5855, 17543, 26751, 22839, 6463, 1159, 17887, 17515, 24747, 9271, 13143, 26999, 6319, 34799,
    4171, 18299, 38915, 2479, 5495, 29319, 9723, 16643, 28187, 1007, 1099, 11543, 9159, 10787,
    4295, 3683, 8711, 36971, 24079, 31243, 18103, 4303, 25415, 39999, 26767, 40051, 44911, 41919,
    23495, 9255, 10947, 17711, 22183, 46815, 1147, 25915, 11723, 20447, 21983, 25899, 35711, 43539,
    1727, 17423, 7503, 21199, 41003, 11687, 47783, 34859, 42679, 13727, 11303, 12719, 18039, 24095,
    38323, 41339, 4187, 14819, 25823, 36047, 4955, 7163, 21471, 30667, 15843, 20435, 46903, 12559,
    42699, 48615, 26599, 26039, 12851, 22591, 35687, 20971, 2019, 2047, 7271, 30383, 12023, 15487,
    22427, 16895, 22187, 29891, 33935, 3999, 24727, 17751, 44943, 14855, 32703, 41019, 48327, 26495,
    45539, 28739, 7239, 20263,
)
PAIRS = (
    19, 31, 3, 35, 7, 87, 11, 71, 15, 199, 43, 143, 127, 23,
    39, 55, 215, 95, 399, 407, 195, 119, 51, 287, 155, 339, 183, 175,
    67, 635, 111, 123, 255, 679, 211, 219, 319, 335, 231, 671, 331, 1055,
    663, 559, 159, 299, 75, 2159, 455, 1271, 1095, 551, 623, 1599, 991, 355,
    575, 1139, 527, 323, 2599, 79, 555, 1335, 1207, 451, 935, 615, 259, 511,
    543, 899, 147, 803, 115, 275, 203, 1263, 4039, 4319, 2019, 131, 651, 915,
    1015, 267, 2759, 1463, 731, 1407, 5855, 427, 1067, 779, 1679, 903, 3819, 3311,
    1023, 539, 1967, 7999, 14399, 1343, 463, 7511, 723, 759, 939, 7199, 9159, 2311,
    2315, 1455, 595, 631, 735, 1247, 1991, 791, 1075, 9399, 2639, 475, 1011, 2035,
    5423, 10295, 6919, 1171, 91, 1375, 703, 7667, 1295, 1419, 3503, 22895, 1851, 4215,
    15479, 16847, 859, 7815, 3439, 871, 1855, 2847, 363, 1267, 2047, 3471, 6951, 1155,
    3239, 4819, 16151, 1199, 10027, 4191, 30799, 375, 2499, 3155, 8711, 1311, 4859, 26599,
    775, 5339, 6935, 10439, 47519, 923, 4163, 4367, 18779, 20895, 247, 1591, 3587, 7059,
    13079, 31875, 4847, 5775, 10535, 2735, 4047, 9299, 9599, 395, 2255, 2387, 4403, 6347,
    1191, 4895, 4955, 5543, 23579, 715, 1235, 1727, 3551, 435, 3175, 3683, 4655, 10095,
    26391, 1775, 29319, 2479, 187, 1615, 2175, 3575, 4331, 4579, 5183, 6479, 8439, 8687,
    14351, 1767, 7271, 8455, 12727, 25879, 41207, 847, 911, 1843, 6419, 11843, 22847, 24119,
    48919, 4631, 1147, 2107, 3007, 3135, 1815, 1887, 3075, 3615, 13575, 291, 3955, 6335,
    7063, 11099, 12083, 12871, 15695, 49775, 1943, 2779, 3479, 3827, 6119, 31119, 875, 30919,
    42799, 483, 1655, 4295, 8927, 9039, 42575, 843, 10127, 10727, 14259, 2015, 2343, 4355,
    11339, 13863, 16359, 20823, 22687, 1687, 2227, 5275, 5627, 9131, 15851, 17143, 31279, 13407,
    1159, 4615, 4879, 8655, 8967, 9455, 14555, 15015, 29419, 1911, 2299, 4975, 5771, 9215,
    11303, 15483, 29459, 34755, 46391, 975, 2147, 3999, 6351, 8979, 9835, 44943, 49175, 391,
    3335, 4495, 5963, 9831, 32039, 471, 2191, 5731, 20951, 5951, 6443, 403, 1547, 3783,
    5763, 7175, 8435, 14119, 39639, 47783, 5735, 39287, 47, 103, 191, 295, 239, 1215,
    535, 59, 815, 99, 1391, 327, 263, 151, 167, 83, 10279, 447, 599, 1783,
    4815, 8783, 303, 3143, 21455, 17683, 383, 495, 2483, 359, 2087, 13679, 1307, 3507,
    4779, 9099, 8675, 695, 591, 5887, 27275, 2679, 755, 959, 491, 28367, 1359, 2399,
    107, 439, 1103, 6639, 767,
)
EXTRA_K = (35,)
assert all(s % 4 == 3 and 3 <= s <= 50000 for s in DIRECT + PAIRS)
assert all(k > 0 for k in EXTRA_K)


@lru_cache(None)
def unit_part(period):
    # q^a | U iff q>=7 prime, q^a<=15000, and both powers are 1.
    u = 1
    for q in PRIMES[3:]:
        z = q
        while z <= 15000 and pow(2, period, z) == pow(3, period, z) == 1:
            u *= q
            z *= q
    assert pow(2, period, u) == pow(3, period, u) == pow(5, W_PERIOD, u) == 1
    return u


def modulus(period, w):
    return 24*5**min(4,w)*unit_part(period)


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


@lru_cache(maxsize=100000)
def pair_test(s,F,h,kind):
    # h=None means the residue H mod s is unavailable.
    assert gcd(s,F) == 1
    for d in divisors(F,True):
        if (d+F)%s == 0:
            return kind+'2',s,F,d,1
        if (4*d+1)%s == 0:
            return ('K1' if kind == 'K' else 'J2'),s,F,d,0
        if h is None:
            continue
        t = h*pow(F,-1,s)%s
        for j,x in enumerate((d, d*t, d*t*t)):
            if (x+h)%s == 0:
                return kind+'2',s,F,d,j
            if kind == 'K' and (4*x+1)%s == 0:
                return 'K1',s,F,d,j
    return None


def witness(n, M, direct_rows):
    assert n%24 == 1
    shared = gcd(n,M)
    if shared > 1:
        q = next(q for q in PRIMES if shared%q == 0)
        seed(q)
        return 'scale',q
    for s,table in direct_rows:
        d = table.get(n%s)
        if d is not None:
            return 'D',s,d
    for s in PAIRS:
        for kind,H in (('K',(n+s)//4), ('J',(n*s+1)//4)):
            F = gcd(H,M//4)
            if F == 1:
                continue
            h = H%s if kind == 'J' or M%s == 0 else None
            ans = pair_test(s,F,h,kind)
            if ans:
                return ans
    for k in EXTRA_K:
        G = gcd(4*k*n+1,M)
        for s in divisors(G):
            if (s+1)%(4*k) == 0:
                return 'D',s,k
    return None


def rows(M):
    return [(s,direct(s)) for s in DIRECT if M%s == 0]


def verify(w):
    # The list is a disjoint collection of exponent classes, not a range cutoff.
    old, left = 1, [(0,0)]
    sizes = []
    for p in PERIODS:
        assert p % old == 0
        M = modulus(p,w)
        dr = rows(M)
        grid = [(a,b) for r,t in left for a in range(r,p,old)
                for b in range(t,p,old)]
        assert len(grid) == len(left)*(p//old)**2
        two = {a:pow(2,p+a,M) for a in {x for x,y in grid}}
        three = {b:pow(3,p+b,M) for b in {y for x,y in grid}}
        left = []
        for a,b in grid:
            n = 1 + (two[a]*three[b]*5**w)%M
            if witness(n,M,dr) is None:
                left.append((a,b))
        sizes.append(len(left))
        if not left:
            break
        old = p
    print("w =",w,"survivors:",sizes,flush=True)
    assert not left, (w,left[:3])


def make(n, proof):
    kind = proof[0]
    if kind == 'scale':
        q = proof[1]
        assert n%q == 0
        return certify(n,*(t*(n//q) for t in seed(q)))
    if kind == 'D':
        s,w = proof[1:]
        k = (s+1)//4
        assert s%4 == 3 and (k*k)%w == (4*n*w+1)%s == 0
        g = gcd(k,w)
        a,c = k//g,w//g
        assert g%c == (n*c+a)%s == 0
        d,b = g//c,(n*c+a)//s
        return certify(n,a*b*d,n*a*c*d,n*b*c*d)
    s,F,d,j = proof[1:]
    H = (n*s+1)//4 if kind == 'J2' else (n+s)//4
    assert H%F == 0 and (F*F)%d == 0
    t = d*(H//F)**j
    assert (H*H)%t == 0
    if kind == 'K1':
        assert (4*t+1)%s == 0
        return certify(n,H,n*(H+n*t)//s,(n*H+H*H//t)//s)
    assert (H+t)%s == 0
    if kind == 'K2':
        return certify(n,H,n*(H+t)//s,n*(H+H*H//t)//s)
    assert kind == 'J2'
    return certify(n,n*H,(H+t)//s,(H+H*H//t)//s)


def solve(u,v,w):
    w0 = w%W_PERIOD
    assert u >= 0 and v >= 0 and w > 0 and w0 in (2,3,4,5)
    n = 1+2**u*3**v*5**w
    if u == 0:
        h = n//2
        return certify(n,h,h+1,h*(h+1))
    if u == 1:
        k = (n+1)//4
        return certify(n,k,n*k+1,n*k*(n*k+1))
    if u == 2:
        return make(n,('K1',3,2,2,0))
    if v == 0:
        return make(n,('scale',3) if n%3 == 0 else ('K2',3,1,1,0))
    for p in PERIODS:
        M = modulus(p,w0)
        proof = witness(n%M,M,rows(M))
        if proof:
            return make(n,proof)
    raise AssertionError((u,v,w))


if __name__ == '__main__':
    for w in (2,3,4,5):
        verify(w)
        for u in range(15):
            for v in range(15):
                solve(u,v,w)
    print("All classes covered; 900 small reconstructions checked.")

