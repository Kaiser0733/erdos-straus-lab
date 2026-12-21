"""Verify n=0 exclusion in pointwise-T-four-at-three-zero.md. Python 3 only.

Run: python3 verify_T_four_at_three_zero.py. Here H = G and g = j in
the note. Each f-branch and g-branch enumerates a complete divisor list.
"""

from collections import Counter


def factorint(x):
    assert x > 0
    primes = {}
    p = 2
    while p*p <= x:
        while x % p == 0:
            primes[p] = primes.get(p, 0) + 1
            x //= p
        p += 1 if p == 2 else 2
    if x > 1:
        primes[x] = primes.get(x, 0) + 1
    return primes


def divisors(x):
    out = [1]
    for p, e in factorint(x).items():
        out = [d*p**i for d in out for i in range(e+1)]
    return out


def gen_end(J=81, t_max=24, limit=20):
    # The two ranges are disjoint by the test f>limit in branch two.
    small_f = [(f, divisors(J*(f+2)**2)) for f in range(1, limit+1)]
    small_g = [(g, divisors((g+2*J)**2)) for g in range(1, limit*J+1)]
    for t in range(4, t_max+1):
        N = 2**t
        for f, ds in small_f:
            for d in ds:
                H, r = divmod(d+N//8, f)
                if r or H % 2 == 0:
                    continue
                S = J*(f+2)**2 // d
                g = H*S - J*(f+4)
                if g > 0:
                    yield N, H, S, f, g
        for g, ds in small_g:
            for d in ds:
                H, r = divmod(d+J*N//8, g)
                if r or H % 2 == 0:
                    continue
                S = (g+2*J)**2 // d
                f, r = divmod(H*S-g, J)
                f -= 4
                if not r and f > limit:
                    yield N, H, S, f, g


def ord3(x):
    assert x > 0
    t = 0
    while x % 3 == 0:
        x //= 3
        t += 1
    return t


def q3filter(N, H, S, f, g, J=81):
    assert H*S == J*f+g+4*J and N*S == 8*(f*g-4*J)
    if H*52 <= N:
        return "g_small"
    W = H+N//16
    if W % 3 or (H+N) % 9 == 0:
        return "q3H"
    if (ord3(S) >= 4 or ord3(g+2*J) != ord3(S)
            or ord3(f+2) < 1+ord3(S)):
        return "q3S"
    M = min(g+2*J, J*(f+2))
    CW = DW = DH = 1
    for p, e in factorint(W).items():
        if p in (2, 3):
            continue
        a = int(p == 5)
        CW *= p**(2*((e+a)//3))
        DW *= p**max(0, 4*((e+a)//6)-a)
    for p, e in factorint(H).items():
        if p in (2, 3):
            continue
        a = int(p == 5)
        DH *= p**max(0, 4*((e+a)//4)-a)
    X = 405*CW*S
    Y = 16*N*M
    upper = min(DH, (4*X-1)//(5*Y))
    if upper < 1:
        return "coarse"
    if 100*9*DW*upper < 9*64*N:
        if X*(9*DW)**2*upper <= 25*Y*(64*N)**2:
            return "cusp"
    return None


if __name__ == "__main__":
    results = Counter(q3filter(*row) for row in gen_end())
    print("exclusions:", results, "residual:", results[None])
    assert results == Counter(q3H=1771, g_small=735, q3S=479,
                              coarse=302, cusp=43)
