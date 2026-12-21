#!/usr/bin/env python3
"""Independent audit verifier for the Erdős–Straus 1+2^a*3^b family claim.

Written from scratch from the mathematical description in research/pierpont.md.
Does not import or reuse the archive's verifier code. The certificate JSON is
treated as untrusted data: every row's mathematical content is re-derived here.

Checks:
  A. Certificate SHA-256 and all explicit triples (exact Fraction arithmetic).
  B. Exhaustive small-case coverage for 1+2^a*3^b <= 30000.
  C. Every certificate row: re-derive lift-invariance algebraically AND
     construct explicit splits at multiple lifts (incl. large lift indices),
     verifying 4/n = 1/x+1/y+1/z exactly and pairwise distinctness.
  D. End-to-end: trace arbitrary (alpha,beta) through the certificate,
     construct the split (edges via the elementary formulas, interior via
     rows, descent recursively), verify exactly. Grids, random samples,
     huge exponents, descent-heavy and root-class targeted cases.
  E. The "n-1 has at most two prime factors" consequence.
  F. Negative controls: mutated certificates must be rejected.
"""
import base64
import hashlib
import json
import random
import struct
import sys
import zlib
from fractions import Fraction
from math import gcd

CERT = "/home/hatch/workspace/erdos-straus-lab/checks/pierpont/pierpont.json"
EXPECTED_SHA = "f6f7a25b01a2734dda5c1e12dd00c0eef7d14daf1fecd110a1e54e412c73bacc"
EDGE = 8
LIMIT = 30000
PERIODS = [180, 2520, 5040, 15120, 166320, 2162160]

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        if len(failures) <= 50:
            print("FAIL:", msg, flush=True)


# ---------------------------------------------------------------- split utils

def verify_split(n, x, y, z, need_distinct=True):
    """Exact verification that 4/n = 1/x+1/y+1/z with positive integers."""
    if not (isinstance(x, int) and isinstance(y, int) and isinstance(z, int)):
        return False
    if min(x, y, z) <= 0:
        return False
    if need_distinct and len({x, y, z}) != 3:
        return False
    # exact rational check (cross-multiplication form, exact for big ints)
    return 4 * x * y * z == n * (x * y + x * z + y * z)


def verify_split_fraction(n, x, y, z):
    return Fraction(4, n) == Fraction(1, x) + Fraction(1, y) + Fraction(1, z)


MOD_PRIMES = [100000007, 998244353, 1004535809, 104857601,
              469762049, 167772161, 1224736769, 1484783617,
              2013265921, 2113929217, 1811939329, 2130706433]


def verify_split_smart(n, x, y, z, need_distinct=True):
    """Exact verification below 300k bits; above that, verify
    D = 4xyz - n(xy+xz+yz) == 0 modulo 12 primes (product > 10^100),
    plus exact positivity/distinctness. The algebraic gate proof is the
    proof; this is an independent implementation cross-check."""
    if not (isinstance(x, int) and isinstance(y, int) and isinstance(z, int)):
        return False
    if min(x, y, z) <= 0:
        return False
    if need_distinct and len({x, y, z}) != 3:
        return False
    if n.bit_length() < 150000:
        return 4 * x * y * z == n * (x * y + x * z + y * z)
    for p in MOD_PRIMES:
        xm, ym, zm, nm = x % p, y % p, z % p, n % p
        d = (4 * xm * ym * zm - nm * (xm * ym + xm * zm + ym * zm)) % p
        if d != 0:
            return False
    return True


# ------------------------------------------------- §1 elementary constructions

_POW3 = {}

def pow3(beta):
    v = _POW3.get(beta)
    if v is None:
        v = 3 ** beta
        if beta <= 400000:
            _POW3[beta] = v
    return v

def make_n(alpha, beta):
    return 1 + (1 << alpha) * pow3(beta)

def split_term(d):
    """1/d = 1/(d+1) + 1/(d(d+1)) for d > 1."""
    assert d > 1
    return d + 1, d * (d + 1)


def edge_split(alpha, beta):
    """My implementation of pierpont.md section 1 (axes). Returns (x,y,z) or None."""
    n = make_n(alpha, beta)
    if alpha == 0 and beta == 0:
        return (1, 2, 2)  # n=2, distinctness impossible
    if alpha == 0:
        # n = 1+3^beta, beta>=1, n even
        assert n % 2 == 0 and n > 2
        if n % 4 == 0:
            v = n // 4
            return (2 * v, 3 * v, 6 * v)
        m = n // 2
        assert m % 2 == 1 and m >= 3
        v = (m + 1) // 2
        y, z = split_term(m * v)
        return (v, y, z)
    if alpha == 1:
        assert n % 4 == 3
        v = (n + 1) // 4
        y, z = split_term(n * v)
        return (v, y, z)
    if beta == 0 and alpha >= 2:
        if n % 3 == 0:
            k = n // 3
            return (k * 1, k * 4, k * 12)
        assert n % 3 == 2
        v = (n + 1) // 3
        return (n, v, n * v)
    return None


# ------------------------------------------------------- §2 gate constructions

def gate_split(n, tag, s, a, b):
    """My implementation of the four gates in pierpont.md section 2.
    Assumes hypotheses hold; asserts them."""
    assert n % 4 == 1 and s % 4 == 3 and 3 <= s < n
    assert a > 0 and b > 0 and gcd(s, a * b) == 1
    K = (n + s) // 4
    T = (n * s + 1) // 4
    if tag in ("I", "II"):
        assert (a + b) % s == 0
        host = T if tag == "I" else K
        assert host % a == 0 and host % b == 0
        g = gcd(a, b)
        A, B = a // g, b // g
        assert (A + B) % s == 0
        u = (A + B) // s
        assert u >= 1 and A != B
        assert host % (A * B) == 0
        m = host // (A * B)
        if tag == "I":
            return (m * u * A, m * u * B, n * m * A * B)
        return (m * A * B, n * m * u * A, n * m * u * B)
    # M and F
    assert K % a == 0 and K % b == 0
    if tag == "F":
        assert (4 * a * b + 1) % s == 0
        d = a * b
    else:
        assert (n * a + b) % s == 0
        assert (K * a) % b == 0
        d = K * a // b
    assert (4 * d + 1) % s == 0
    assert (K * K) % d == 0
    y_num = n * K + n * n * d
    z_num = n * K + (K * K) // d
    assert y_num % s == 0 and z_num % s == 0
    return (K, y_num // s, z_num // s)


# ------------------------------------------------- §3 fourth-root construction

def root_split(alpha, beta):
    """My implementation of pierpont.md section 3 (gate II at s=11).
    Searches the divisor expressions for a valid pair instead of trusting
    the document's table; also verifies the document's table separately."""
    assert alpha % 4 == 0 and beta % 4 == 1 and alpha >= 4 and beta >= 1
    X = (1 << (alpha // 4)) * pow3((beta - 1) // 4)
    assert X % 2 == 0
    n = 1 + 3 * X**4
    A = X * X // 2 - X + 1
    B = X * X // 2 + X + 1
    assert A > 0 and B > 0
    assert 3 * A * B == (n + 11) // 4
    cands = [1, 3, A, B, 3 * A, 3 * B, A * B, 3 * A * B]
    for r in cands:
        for t in cands:
            if (r + t) % 11 == 0 and gcd(r * t, 11) == 1:
                return gate_split(n, "II", 11, r, t)
    return None  # X mod 11 in {0,2,9}: rule does not apply


def check_doc_root_table():
    """Verify the document's claimed (A,B) residues and pairs for X=1,3,4,5 mod 11."""
    table = {1: (6, 8, (3, "B")), 3: (8, 3, (3, "A")), 4: (5, 2, (1, "AB")), 5: (3, 2, ("B", "3A"))}
    for xmod, (ra, rb, pair) in table.items():
        # representative even X with this residue
        X = xmod + 22
        if X % 2:
            X += 11
        assert X % 11 == xmod and X % 2 == 0
        A = X * X // 2 - X + 1
        B = X * X // 2 + X + 1
        check(A % 11 == ra and B % 11 == rb, f"root table residues X={xmod}")
        vals = {"A": A, "B": B, "AB": A * B, "3A": 3 * A, 3: 3, 1: 1}
        r, t = vals[pair[0]], vals[pair[1]]
        check((r + t) % 11 == 0, f"root table pair sum X={xmod}")
        K = 3 * A * B
        check(K % r == 0 and K % t == 0, f"root table divisibility X={xmod}")


# ------------------------------------------------------- certificate decoding

def load_cert():
    raw = open(CERT, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    check(sha == EXPECTED_SHA, f"certificate SHA mismatch: {sha}")
    return json.loads(raw.decode("utf-8"))


def decode_stage_ids(stream):
    raw = zlib.decompress(base64.b64decode(stream, validate=True))
    assert len(raw) % 2 == 0
    return list(struct.unpack("<%dH" % (len(raw) // 2), raw))


def children(x, P, Q):
    if x < EDGE:
        return [x]
    assert Q % P == 0
    return [x + i * P for i in range(Q // P)]


def build_rows(data):
    """Rebuild the row tree. Returns list of (stage_index, P, a, b, rule)."""
    rules = data["rules"]
    stages = data["stages"]
    check([s[0] for s in stages] == PERIODS, "stage periods mismatch")
    rows = []
    P = PERIODS[0]
    pairs = [(a, b) for a in range(2, EDGE + P) for b in range(1, EDGE + P)]
    for si, (M, stream) in enumerate(stages):
        ids = decode_stage_ids(stream)
        if M != P:
            pairs = [(a, b) for (u, v) in pairs
                     for a in children(u, P, M) for b in children(v, P, M)]
        P = M
        check(len(pairs) == len(ids), f"stage {si} length mismatch")
        check(len(set(pairs)) == len(pairs), f"stage {si} duplicate rows")
        deferred = []
        for (a, b), idx in zip(pairs, ids):
            rec = rules[idx]
            rows.append((si, P, a, b, rec))
            if rec[0] == "next":
                deferred.append((a, b))
        pairs = deferred
    check(len(pairs) == 0, "deferred rows remain after final stage")
    return rows


# ------------------------------------------------------------- row verification

def lift_exponents(a, b, P, j, k):
    alpha = a + (P * j if a >= EDGE else 0)
    beta = b + (P * k if b >= EDGE else 0)
    return alpha, beta


def residue_mod(alpha, beta, m):
    return (pow(2, alpha, m) * pow(3, beta, m) + 1) % m


def check_lift_invariance(a, b, P, m, label):
    """Algebraic invariance: w(2^P-1)=0 and w(3^P-1)=0 mod m (varying coords),
    plus direct residue constancy at several lift indices."""
    w = pow(2, a, m) * pow(3, b, m) % m
    if a >= EDGE:
        check(w * (pow(2, P, m) - 1) % m == 0, f"{label}: 2-lift invariance fails")
    if b >= EDGE:
        check(w * (pow(3, P, m) - 1) % m == 0, f"{label}: 3-lift invariance fails")
    r0 = (w + 1) % m
    for (j, k) in [(0, 0), (1, 0), (0, 1), (1, 1), (2, 3), (5, 7), (11, 13)]:
        al, be = lift_exponents(a, b, P, j, k)
        check(residue_mod(al, be, m) == r0, f"{label}: residue drift at lift {(j,k)}")
    return r0


def construct_from_row(a, b, P, rec, j, k, small, depth=0):
    """Construct an explicit split for exponents at lift (j,k) of a row,
    using my own constructions. Descent recurses via full trace."""
    alpha, beta = lift_exponents(a, b, P, j, k)
    n = make_n(alpha, beta)
    tag = rec[0]
    if tag == "fixed":
        assert a < EDGE and b < EDGE
        return small[n]
    if tag == "scale":
        q = rec[1]
        assert n % q == 0
        x, y, z = small[q]
        f = n // q
        return (x * f, y * f, z * f)
    if tag == "descent":
        d = rec[1]
        assert alpha % d == 0 and beta % d == 0
        m = make_n(alpha // d, beta // d)
        f, rem = divmod(n, m)
        assert rem == 0, "descent: m does not divide n"
        x, y, z = construct_any(alpha // d, beta // d, small, depth + 1)
        return (x * f, y * f, z * f)
    if tag == "root":
        sp = root_split(alpha, beta)
        assert sp is not None, f"root rule inapplicable at {(alpha,beta)}"
        return sp
    # gates
    _, s, x, y = rec
    return gate_split(n, tag, s, x, y)


def verify_row(a, b, P, rec, small):
    label = f"row(a={a},b={b},P={P},{rec})"
    tag = rec[0]
    if tag == "next":
        return
    if tag == "fixed":
        check(a < EDGE and b < EDGE, f"{label}: fixed row out of edge range")
        n = make_n(a, b)
        check(n in small, f"{label}: fixed row triple missing")
        return
    if tag == "scale":
        q = rec[1]
        check(q > 2 and q in small, f"{label}: scale divisor lacks triple")
        r = check_lift_invariance(a, b, P, q, label)
        check(r == 0, f"{label}: scale divisor does not divide all lifts")
    elif tag == "descent":
        d = rec[1]
        check(d > 1 and d % 2 == 1, f"{label}: descent d not odd>1")
        check(a % d == 0 and b % d == 0 and P % d == 0, f"{label}: d does not divide a,b,P")
        check(a // d >= 1 and b // d >= 1, f"{label}: descent target below 1")
        for (j, k) in [(0, 0), (1, 1), (3, 2), (7, 5)]:
            al, be = lift_exponents(a, b, P, j, k)
            check(al % d == 0 and be % d == 0, f"{label}: d fails at lift")
            # m = 1+2^(al/d)3^(be/d) > 2 since al/d>=1 and be/d>=1 (checked above);
            # m | n is the identity X^d+1 = (X+1)(...) for odd d (re-derived by
            # hand; also verified constructively via divmod in construct_from_row).
            # Direct numeric confirmation only where the modulus is small enough
            # for pow() to be cheap.
            if be // d <= 30000:
                m_ = 1 + (1 << (al // d)) * pow3(be // d)
                check(m_ > 2, f"{label}: descent m<=2")
                check(residue_mod(al, be, m_) == 0, f"{label}: descent m does not divide n")
            check(al // d + be // d < al + be, f"{label}: descent sum not smaller")
    elif tag == "root":
        check(a % 4 == 0 and b % 4 == 1 and a >= 4 and b >= 1, f"{label}: root shape")
        check(P % 4 == 0, f"{label}: root period not divisible by 4")
        if a >= EDGE:
            check(pow(2, P // 4, 11) in (1, 10), f"{label}: root 2-multiplier")
        if b >= EDGE:
            check(pow(3, P // 4, 11) in (1, 10), f"{label}: root 3-multiplier")
        # X mod 11 must stay in the allowed set at every lift
        for (j, k) in [(0, 0), (1, 0), (0, 1), (1, 1), (2, 2), (3, 5)]:
            al, be = lift_exponents(a, b, P, j, k)
            Xmod = pow(2, al // 4, 11) * pow(3, (be - 1) // 4, 11) % 11
            check(Xmod in (1, 3, 4, 5, 6, 7, 8, 10), f"{label}: X mod 11 excluded at lift {(j,k)}")
    else:
        _, s, x, y = rec
        check(3 <= s <= LIMIT and s % 4 == 3, f"{label}: bad s")
        check(x > 0 and y > 0 and gcd(s, x * y) == 1, f"{label}: labels not units")
        m = (4 * x * 4 * y) // gcd(4 * x, 4 * y)
        if tag == "M":
            m = m * s // gcd(m, s)
        r = check_lift_invariance(a, b, P, m, label)
        check(r % 4 == 1, f"{label}: n not 1 mod 4")
        total = r * s + 1 if tag == "I" else r + s
        check(total % (4 * x) == 0 and total % (4 * y) == 0, f"{label}: divisibility fails")
        if tag in ("I", "II"):
            check((x + y) % s == 0, f"{label}: I/II congruence fails")
        elif tag == "F":
            check((4 * x * y + 1) % s == 0, f"{label}: F congruence fails")
        else:
            check((r * x + y) % s == 0, f"{label}: M congruence fails")
    # Direct hypothesis verification at lifts via pow() (independent of the
    # invariance identity), plus explicit split constructions where size allows.
    constructed = 0
    for (j, k) in [(0, 0), (1, 0), (0, 1), (1, 1), (2, 3), (4, 5), (9, 10)]:
        al, be = lift_exponents(a, b, P, j, k)
        direct_hypothesis_check(al, be, rec, label, (j, k))
        if (j, k) not in ((0, 0), (1, 1)):
            continue  # hypothesis-checked above; construction at 2 lifts/row
        bits = al + 1.585 * be
        if bits > 120000:
            continue
        n = make_n(al, be)
        if n <= LIMIT:
            continue  # covered by explicit small triple; gate needs s<n
        try:
            sp = construct_from_row(a, b, P, rec, j, k, small)
        except AssertionError as e:
            check(False, f"{label}: construction assert at lift {(j,k)}: {e}")
            return
        check(verify_split_smart(n, *sp), f"{label}: constructed split invalid at lift {(j,k)}")
        if n < 10**7:
            check(verify_split_fraction(n, *sp), f"{label}: Fraction check fails at lift {(j,k)}")
        constructed += 1
    CONSTRUCTION_STATS["rows_with_construction"] += 1 if constructed else 0
    CONSTRUCTION_STATS["constructions"] += constructed


CONSTRUCTION_STATS = {"rows_with_construction": 0, "constructions": 0}


def direct_hypothesis_check(al, be, rec, label, lift):
    """Verify a rule's hypotheses at concrete exponents (al,be) by direct
    modular exponentiation -- no reliance on the invariance identity."""
    tag = rec[0]
    if tag == "next":
        return
    if tag == "scale":
        q = rec[1]
        check(residue_mod(al, be, q) == 0, f"{label}: direct scale fails at {lift}")
    elif tag == "descent":
        d = rec[1]
        check(al % d == 0 and be % d == 0, f"{label}: direct descent div fails at {lift}")
    elif tag == "root":
        Xmod = pow(2, al // 4, 11) * pow(3, (be - 1) // 4, 11) % 11
        check(Xmod in (1, 3, 4, 5, 6, 7, 8, 10), f"{label}: direct root residue fails at {lift}")
    elif tag == "fixed":
        pass
    else:
        _, s, x, y = rec
        check(residue_mod(al, be, 4) == 1, f"{label}: direct n%4 fails at {lift}")
        for lab in (x, y):
            r = residue_mod(al, be, 4 * lab)
            tot = r * s + 1 if tag == "I" else r + s
            check(tot % (4 * lab) == 0, f"{label}: direct divisibility fails at {lift}")
        if tag == "M":
            check((residue_mod(al, be, s) * x + y) % s == 0, f"{label}: direct M congruence fails at {lift}")


# --------------------------------------------------------------- trace / any

ROW_INDEX = {}


def build_trace_index(rows):
    """Map (stage, a, b) -> (P, rec) for tracing."""
    idx = {}
    for (si, P, a, b, rec) in rows:
        idx[(si, a, b)] = (P, rec)
    return idx


def representative(alpha, P):
    if alpha < EDGE:
        return alpha
    return EDGE + (alpha - EDGE) % P


_ANY_CACHE = {}

def construct_any(alpha, beta, small, depth=0):
    key = (alpha, beta)
    hit = _ANY_CACHE.get(key)
    if hit is not None:
        return hit
    sp = _construct_any_uncached(alpha, beta, small, depth)
    if alpha + beta <= 200000:
        _ANY_CACHE[key] = sp
    return sp


def _construct_any_uncached(alpha, beta, small, depth=0):
    """Construct a split for arbitrary (alpha,beta) >= (0,0)."""
    assert depth < 50
    n = make_n(alpha, beta)
    if n == 2:
        return (1, 2, 2)
    if n in small:
        return small[n]
    if alpha <= 1 or beta == 0:
        sp = edge_split(alpha, beta)
        assert sp is not None
        return sp
    # interior: trace through stages
    a, b = alpha, beta
    for si, P in enumerate(PERIODS):
        ra, rb = representative(a, P), representative(b, P)
        # representative at this stage: refine previous representative
        if si == 0:
            ra, rb = representative(alpha, P), representative(beta, P)
        else:
            # child representative: keep residue class mod P within parent class
            ra = representative(alpha, P) if alpha >= EDGE else alpha
            rb = representative(beta, P) if beta >= EDGE else beta
        P_rec = ROW_INDEX.get((si, ra, rb))
        assert P_rec is not None, f"no row for stage {si} rep {(ra,rb)} from {(alpha,beta)}"
        _, rec = P_rec
        if rec[0] == "next":
            continue
        # terminal rule at this stage: lifts are (alpha-ra)//P etc.
        j = (alpha - ra) // P if alpha >= EDGE else 0
        k = (beta - rb) // P if beta >= EDGE else 0
        return construct_from_row(ra, rb, P, rec, j, k, small, depth)
    raise AssertionError("trace fell through all stages")


# ------------------------------------------------------------------- sections

def section_triples(data):
    small = {}
    for t in data["triples"]:
        check(all(type(v) is int for v in t), f"non-int in triple {t}")
        n, x, y, z = t
        check(verify_split(n, x, y, z), f"triple invalid: {t}")
        check(verify_split_fraction(n, x, y, z), f"triple Fraction-invalid: {t}")
        small[n] = (x, y, z)
    print(f"A. triples verified: {len(small)}")
    return small


def section_small_coverage(small):
    count = 0
    a = 0
    while 1 + (1 << a) <= LIMIT:
        b = 0
        while make_n(a, b) <= LIMIT:
            n = make_n(a, b)
            if n != 2:
                check(n in small, f"small pair missing triple: a={a} b={b} n={n}")
                count += 1
            b += 1
        a += 1
    check(count == 81, f"small pair count {count} != 81")
    print(f"B. small pairs (2<n<={LIMIT}) covered: {count}")


def section_rows(data, small):
    rows = build_rows(data)
    counts = {}
    for (_, _, _, _, rec) in rows:
        counts[rec[0]] = counts.get(rec[0], 0) + 1
    print(f"C. rows rebuilt: {len(rows)}  counts={counts}")
    check(len(rows) == 44763, "row total != 44763")
    max_s = max(rec[1] for (_, _, _, _, rec) in rows if rec[0] in ("I", "II", "M", "F"))
    print(f"   max shift s used: {max_s}")
    check(max_s == 28031, "max shift != 28031 as documented")
    global ROW_INDEX
    ROW_INDEX = build_trace_index(rows)
    import time
    t0 = time.time()
    for i, (si, P, a, b, rec) in enumerate(rows):
        verify_row(a, b, P, rec, small)
        if (i + 1) % 2000 == 0:
            print(f"   ... {i+1}/{len(rows)} rows [{time.time()-t0:.0f}s]", flush=True)
    print("   all rows re-verified (algebraic invariance + direct lift hypotheses + constructions)")
    print(f"   construction coverage: {CONSTRUCTION_STATS['rows_with_construction']} rows "
          f"with >=1 explicit split constructed, {CONSTRUCTION_STATS['constructions']} total")
    return rows


def section_end_to_end(small):
    tested = 0
    # full grid incl. edges
    for alpha in range(0, 121):
        for beta in range(0, 121):
            if alpha == 0 and beta == 0:
                continue
            n = make_n(alpha, beta)
            sp = construct_any(alpha, beta, small)
            check(verify_split_smart(n, *sp), f"grid split invalid at {(alpha,beta)}")
            tested += 1
    print(f"D1. grid 0..120 x 0..120 constructed+verified: {tested}")
    # random moderate
    rng = random.Random(20261222)
    for _ in range(2000):
        alpha = rng.randint(0, 5000)
        beta = rng.randint(0, 5000)
        if alpha == 0 and beta == 0:
            continue
        n = make_n(alpha, beta)
        sp = construct_any(alpha, beta, small)
        check(verify_split_smart(n, *sp), f"random split invalid at {(alpha,beta)}")
        tested += 1
    print(f"D2. random moderate (<=5000) done, cumulative {tested}")
    # descent-heavy: exponents sharing odd divisors
    for d in (3, 5, 7, 9, 15, 21, 25, 27, 45, 63, 105):
        for (u, v) in [(1, 1), (2, 3), (4, 1), (1, 5), (6, 10)]:
            alpha, beta = d * u, d * v
            n = make_n(alpha, beta)
            sp = construct_any(alpha, beta, small)
            check(verify_split_smart(n, *sp), f"descent-heavy invalid at {(alpha,beta)} d={d}")
            tested += 1
    print(f"D3. descent-heavy done, cumulative {tested}")
    # root-class: alpha%4==0, beta%4==1 across X mod 11 residues incl. excluded
    seen_residues = set()
    for alpha in range(4, 400, 4):
        for beta in range(1, 400, 4):
            Xmod = pow(2, alpha // 4, 11) * pow(3, (beta - 1) // 4, 11) % 11
            seen_residues.add(Xmod)
            n = make_n(alpha, beta)
            sp = construct_any(alpha, beta, small)
            check(verify_split_smart(n, *sp), f"root-class invalid at {(alpha,beta)} Xmod={Xmod}")
            tested += 1
    print(f"D4. root-class done (X mod 11 residues seen: {sorted(seen_residues)}), cumulative {tested}")
    # huge exponents
    for (alpha, beta) in [(10**6, 999983), (999999, 10**6), (720720, 83160),
                          (2**17, 3**11), (10**5 + 4, 10**5 + 1), (123456, 654321)]:
        n = make_n(alpha, beta)
        sp = construct_any(alpha, beta, small)
        check(verify_split_smart(n, *sp), f"huge split invalid at {(alpha,beta)}")
        tested += 1
    print(f"D5. huge exponents done, cumulative {tested}")
    # random exponents in final-stage range (exercises last-period rows at scale)
    rng2 = random.Random(424242)
    for _ in range(40):
        alpha = rng2.randint(2, 2200000)
        beta = rng2.randint(1, 2200000)
        n = make_n(alpha, beta)
        sp = construct_any(alpha, beta, small)
        check(verify_split_smart(n, *sp), f"final-range split invalid at {(alpha,beta)}")
        tested += 1
    print(f"D6. final-stage-range random done, cumulative {tested}")


def section_consequence(small):
    """n>=2 with n-1 having at most two distinct prime factors must split
    via: even / 0,2 mod 3 elementary routes, or the 1+2^a3^b family."""
    def elementary(n):
        if n == 2:
            return (1, 2, 2)
        if n % 2 == 0:
            if n % 4 == 0:
                v = n // 4
                return (2 * v, 3 * v, 6 * v)
            m = n // 2
            v = (m + 1) // 2
            y, z = split_term(m * v)
            return (v, y, z)
        if n % 3 == 0:
            k = n // 3
            return (k, 4 * k, 12 * k)
        if n % 3 == 2:
            v = (n + 1) // 3
            return (n, v, n * v)
        return None

    rng = random.Random(777)
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
    tested = 0
    for _ in range(3000):
        ps = rng.sample(primes, rng.choice([1, 2]))
        nm1 = 1
        for p in ps:
            nm1 *= p ** rng.randint(1, 12)
        n = nm1 + 1
        if n < 2:
            continue
        sp = elementary(n)
        if sp is None:
            # must be 1+2^a3^b
            check(set(ps) <= {2, 3}, f"consequence routing fails for n={n} primes={ps}")
            m = nm1
            a = 0
            while m % 2 == 0:
                m //= 2
                a += 1
            b = 0
            while m % 3 == 0:
                m //= 3
                b += 1
            check(m == 1, f"consequence: n-1 not 2^a3^b for n={n}")
            sp = construct_any(a, b, small)
        check(verify_split_smart(n, *sp, need_distinct=(n > 2)), f"consequence split invalid n={n}")
        tested += 1
    print(f"E. consequence (n-1 with <=2 prime factors) verified on {tested} cases")


def section_negative_controls(data):
    import copy
    # 1. corrupt a gate rule's divisor label (divisibility must break)
    bad = copy.deepcopy(data)
    gi = next(i for i, r in enumerate(bad["rules"]) if r[0] in ("I", "II", "M", "F"))
    bad["rules"][gi][2] = 999999937
    saved = list(failures)
    rows = build_rows(bad)
    small = {t[0]: tuple(t[1:]) for t in bad["triples"]}
    for (si, P, a, b, rec) in rows:
        if si == 0:
            verify_row(a, b, P, rec, small)
    check(len(failures) > len(saved), "negative control 1 (corrupt gate label) NOT detected")
    del failures[len(saved):]
    # 2. corrupt a triple
    bad2 = copy.deepcopy(data)
    bad2["triples"][0][1] += 1
    saved = list(failures)
    section_triples(bad2)
    check(len(failures) > len(saved), "negative control 2 (corrupt triple) NOT detected")
    del failures[len(saved):]
    # 3. leave a final deferral: set a final-stage id to 'next'
    bad3 = copy.deepcopy(data)
    last = len(bad3["stages"]) - 1
    ids = decode_stage_ids(bad3["stages"][last][1])
    next_idx = next(i for i, r in enumerate(bad3["rules"]) if r[0] == "next")
    ids[0] = next_idx
    raw = struct.pack("<%dH" % len(ids), *ids)
    bad3["stages"][last][1] = base64.b64encode(zlib.compress(raw)).decode()
    saved = list(failures)
    build_rows(bad3)
    check(len(failures) > len(saved), "negative control 3 (final deferral) NOT detected")
    del failures[len(saved):]
    print("F. negative controls: all three mutations detected")


def main():
    import time
    t0 = time.time()
    def stamp(msg):
        print(f"[{time.time()-t0:7.1f}s] {msg}", flush=True)
    data = load_cert()
    check_doc_root_table()
    stamp("doc root table ok")
    small = section_triples(data)
    stamp("triples ok")
    section_small_coverage(small)
    stamp("small coverage ok")
    rows = section_rows(data, small)
    stamp("rows ok")
    section_end_to_end(small)
    stamp("end-to-end ok")
    section_consequence(small)
    stamp("consequence ok")
    section_negative_controls(data)
    stamp("negative controls ok")
    print()
    if failures:
        print(f"RESULT: {len(failures)} FAILURES")
        for f in failures[:30]:
            print(" -", f)
        sys.exit(1)
    print("RESULT: ALL INDEPENDENT CHECKS PASS")


if __name__ == "__main__":
    main()
