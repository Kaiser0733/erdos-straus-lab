#!/usr/bin/env python3
"""Independent finite audit of the anchor-lattice candidate. Python 3.9+, stdlib.
Trial division and full divisor scans are for testing, NOT the asymptotic runtime claim.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd, isqrt
import sys


@lru_cache(maxsize=200000)
def divisors(n):
    assert n > 0
    ds, i = [1], 2
    while i * i <= n:
        if n % i == 0:
            old = ds[:]
            power = 1
            while n % i == 0:
                power *= i
                n //= i
                ds.extend(power * d for d in old)
        i += 1 if i == 2 else 2
    if n > 1:
        ds.extend([d * n for d in ds])
    return ds


def direct(m, n):
    ans = set()
    for X in range(n // m + 1, (3 * n) // m + 1):
        r, R = m * X - n, n * X
        d = gcd(r, R)
        r, R = r // d, R // d
        for u in divisors(R * R):
            if u <= R and (R + u) % r == 0 and (R + R * R // u) % r == 0:
                Y, Z = (R + u) // r, (R + R * R // u) // r
                if Y >= X:
                    ans.add((X, Y, Z))
    return ans


def floor_sum(N, M, P, Q):
    if not N:
        return 0
    c, P = divmod(P, M)
    d, Q = divmod(Q, M)
    total = c * N * (N - 1) // 2 + d * N
    J = (P * (N - 1) + Q) // M
    return total if not J else total + N * J - floor_sum(J, P, M, M - Q + P - 1)


def base(A, V, ma):
    return V * ((-A * pow(V, -1, ma)) % ma)


def anchor(m, A, B, C, F, G, a):
    U, V, ma = gcd(A, B), gcd(B, C), m * a
    x, y = base(A, V, ma), base(C, U, ma)
    lt, ht = (F - x - 1) // (ma * V) + 1, (2 * F - x - 1) // (ma * V)
    lz, hz = (G - y - 1) // (ma * U) + 1, (2 * G - y - 1) // (ma * U)
    if lt > ht or lz > hz:
        return None
    inv = pow(A * U, -1, a)
    R, S = (-C * V * inv) % a, ((x * y - A * C) // ma * inv) % a

    def count(h):
        N = h - lt + 1
        return (floor_sum(N, a, -R, hz - R * lt - S)
                - floor_sum(N, a, -R, lz - 1 - R * lt - S))

    if not count(ht):
        return None
    lo, hi = lt, ht
    while lo < hi:
        mid = (lo + hi) // 2
        if count(mid):
            hi = mid
        else:
            lo = mid + 1
    t = lo
    z0 = lz + (R * t + S - lz) % a
    f, g = x + ma * V * t, y + ma * U * z0
    assert F <= f < 2 * F and G <= g < 2 * G
    assert (f * g - A * C) % (ma * a) == 0
    return f, g


def pack(m, n, X, Y, Z):
    (A, x), (B, y), (C, z) = [(n // gcd(n, t), t // gcd(n, t)) for t in (X, Y, Z)]
    D = gcd(x, y, z)
    a, s, b = gcd(x, z) // D, gcd(x, y) // D, gcd(y, z) // D
    f, g = m * x - A, m * z - C
    U, V = gcd(A, B), gcd(B, C)
    assert x == D * a * s and y == D * b * s and z == D * a * b
    assert m * D * a * b * s == A * b + B * a + C * s and A * b >= B * a >= C * s
    assert f * g == m * D * B * a * a + A * C
    assert f % V == g % U == 0 and gcd(m * a, A * C) == 1
    return A, B, C, D, a, s, b, f, g


def large(m, n, A, B, C, D, a, s, b, f, g):
    U, V = gcd(A, B), gcd(B, C)
    return (min(a * s, D * s) ** 2 * m > n and
            f * f > 9 * m * V * V * n and g * g > 9 * m * U * U * n)


def reconstruct(m, n, A, B, C, a, f, g):
    D, rd = divmod(f * g - A * C, m * B * a * a)
    if D <= 0 or rd:
        return None
    s, rs = divmod(f + A, m * D * a)
    b, rb = divmod(g + C, m * D * a)
    if s <= 0 or b <= 0 or rs or rb:
        return None
    X, Y, Z = n // A * D * a * s, n // B * D * b * s, n // C * D * a * b
    if (X <= Y <= Z and m * X * Y * Z == n * (X * Y + X * Z + Y * Z)
            and (A, B, C, D, a, s, b, f, g) == pack(m, n, X, Y, Z)):
        return X, Y, Z
    return None


def dy(x):
    return 1 << (x.bit_length() - 1)


def enumerate_box(m, n, A, B, C, F, G, stats, force=False):
    U, V = gcd(A, B), gcd(B, C)
    anchors, answers = {}, set()
    for a in range(1, isqrt((9 * n - 1) // m) + 1):
        if gcd(a, A * C) != 1:
            continue
        point = anchor(m, A, B, C, F, G, a)
        if point is None:
            continue
        anchors[a] = point
        f0, g0 = point
        H = C * f0 + A * g0
        # Zero linear form: do not loop over v or w.
        for D in divisors(H + 2 * A * C):
            P = m * D * B * a * a + A * C
            if not F * G <= P < 4 * F * G:
                continue
            for f in divisors(P):
                g = P // f
                if not (F <= f < 2 * F and G <= g < 2 * G and C * f + A * g == H):
                    continue
                sol = reconstruct(m, n, A, B, C, a, f, g)
                if sol and (force or large(m, n, *pack(m, n, *sol))):
                    answers.add(sol)
                    stats["zero shifted" if f != f0 else "anchor"] += 1
    # Nonzero form: this loop is outside the a loop.
    if not anchors:
        return answers
    K = isqrt(24 * 24 * n // m)
    vcap = min(K - 1, (F - 1) // (m * min(anchors) * V))
    for v in range(-vcap, vcap + 1):
        W = min(K // (1 + abs(v)), 1 + (G - 1) // (m * min(anchors) * U))
        for w in range(1 - W, W):
            c = abs(C * V * v + A * U * w)
            if not c:
                continue
            for a in divisors(c):
                if a not in anchors:
                    continue
                f0, g0 = anchors[a]
                f, g = f0 + m * a * V * v, g0 + m * a * U * w
                if not (F <= f < 2 * F and G <= g < 2 * G):
                    continue
                sol = reconstruct(m, n, A, B, C, a, f, g)
                if sol and (force or large(m, n, *pack(m, n, *sol))):
                    answers.add(sol)
                    stats["axis" if not v or not w else "both"] += 1
    return answers

def fact3(n):
    for x in divisors(n):
        for y in divisors(n // x):
            yield x, y, n // x // y


def small_cases(m, n, A, B, C):
    U, V = gcd(A, B), gcd(B, C)
    for AS in range(1, isqrt(n // m) + 1):
        for a in divisors(AS):
            s = AS // a
            if B * a < C * s:
                continue
            for f in divisors(B * a + C * s):
                if (A + f) % (m * AS) == 0:
                    yield a, f, (A + f) // s * ((B * a + C * s) // f) - C
    for DS in range(1, isqrt(n // m) + 1):
        for s in divisors(DS):
            D = DS // s
            for f in divisors(A * B + m * D * C * s * s):
                a, r = divmod(A + f, m * DS)
                if not r and not (B * a + C * s) % f:
                    yield a, f, m * D * a * ((B * a + C * s) // f) - C
    for f in range(base(A, V, m) or m * V, min(2 * A, isqrt(9 * m * n * V * V)) + 1, m * V):
        for D, a, s in fact3((A + f) // m):
            if B * a >= C * s and (B * a + C * s) % f == 0:
                yield a, f, m * D * a * ((B * a + C * s) // f) - C
    for g in range(base(C, U, m) or m * U, isqrt(9 * m * n * U * U) + 1, m * U):
        for D, a, b in fact3((g + C) // m):
            if A * b >= B * a and (A * b + B * a) % g == 0:
                yield a, m * D * a * ((A * b + B * a) // g) - A, g


def big_boxes(m, n, A, B, C):
    U, V = gcd(A, B), gcd(B, C)
    # f <= 2A; a < 3A/(mL); b <= 2Ba/f, hence g <= Ba(1+2A/f).
    lowf = 1 + isqrt(9 * m * n * V * V)
    lowg = 1 + isqrt(9 * m * n * U * U)
    maxa = isqrt((9 * A * A - 1) // (m * n))
    maxg = B * maxa * (2 * A + lowf) // lowf
    F = dy(lowf)
    while F <= 2 * A and lowf <= 2 * A:
        G = dy(lowg)
        while G <= maxg and lowg <= maxg:
            yield F, G
            G *= 2
        F *= 2


def solve(m, n, stats):
    ds = divisors(n)
    small, big = set(), set()
    for A, B, C in product(ds, repeat=3):
        # gcd(A,B,C)=1 since n divides lcm(X,Y,Z) for reduced m/n.
        if 3 * A < m or gcd(A, B, C) != 1:
            continue
        for a, f, g in small_cases(m, n, A, B, C):
            if f > 0 and g > 0:
                sol = reconstruct(m, n, A, B, C, a, f, g)
                if sol:
                    small.add(sol)
        for F, G in big_boxes(m, n, A, B, C):
            stats["visited boxes"] += 1
            big.update(enumerate_box(m, n, A, B, C, F, G, stats))
    assert not (small & big)
    return small, big


def stress_degeneracies():
    # Force selected small tuples through the extra relaxed-anchor reconstruction
    # even though the normal small-case logic already covers them.
    for m, n, sol, v, w in [
        (1, 1, (2, 4, 4), 0, 1),
        (1, 2, (5, 5, 10), 1, 0),
        (1, 15, (36, 40, 72), 1, -1)
    ]:
        A, B, C, D, a, s, b, f, g = pack(m, n, *sol)
        F, G, U, V = dy(f), dy(g), gcd(A, B), gcd(B, C)
        f0, g0 = anchor(m, A, B, C, F, G, a)
        assert (f - f0, g - g0) == (m * a * V * v, m * a * U * w)
        if n == 15:
            assert C * V * v + A * U * w == 0
        assert sol in enumerate_box(m, n, A, B, C, F, G, Counter(), force=True)
    print("Forced axis and shifted-zero checks passed.", flush=True)


def audit(limit):
    stats = Counter()
    for n in range(1, limit + 1):
        for m in range(1, 3 * n + 1):
            if gcd(m, n) != 1:
                continue
            target = direct(m, n)
            want_big = {sol for sol in target if large(m, n, *pack(m, n, *sol))}
            small, big = solve(m, n, stats)
            assert target == (small | big) and want_big == big, (m, n, target ^ (small | big), want_big ^ big)
            stats["inputs"] += 1
            stats["solutions"] += len(target)
            stats["large"] += len(big)
    print("PASS", limit, stats, flush=True)


if __name__ == "__main__":
    stress_degeneracies()
    audit(int(sys.argv[1]) if len(sys.argv) > 1 else 75)
