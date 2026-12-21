"""Cyclotomic-transfer certificate. Integer arithmetic, standard Python 3.9+.
Run without -O. No external primality oracle or data files are used.
"""
from itertools import product
from math import gcd, isqrt, prod
assert __debug__

B = 27468
ROWS = {
    # u mod 20: (shift, F | K, t = num/den [times K if vary], vary, type)
    4:  (431, 1446, 482, 3, True, 1),
    8:  (75,   131, 131, 1, False, 1),
    12: (51,   341, 341, 1, False, 2),
    16: (335, 1209, 47151, 1, False, 1),
}


def split(n, s, t, kind=1):
    assert s % 4 == 3 and n % 4 == 1 and n > s
    k = (n+s)//4
    assert t > 0 and k*k % t == 0 and gcd(s,t) == 1
    if kind == 1:
        assert (4*t+1)%s == 0
        yp, zp = n*(k+n*t), n*k+k*k//t
    else:
        assert kind == 2 and (k+t)%s == 0
        yp, zp = n*(k+t), n*(k+k*k//t)
    assert yp%s == zp%s == 0
    y,z = yp//s,zp//s
    assert min(y,z) > k and y != z and 4*k*y*z == n*(k*y+k*z+y*z)
    return k,y,z


def phi10(y):
    return y**4-y**3+y*y-y+1


def order_three(a,y,m):
    s = 4*a-1
    assert a > 0 and y >= 1 and m > 0 and m%10 == 5
    assert (y*y+y+1)%s == 0
    t = a*(y+1)*phi10(y)**2
    return split(1+4*a*y**m,s,t)


def every(u):
    assert u > 0
    n = 1+80*B**u
    assert n%840 == 1
    if u%5 == 0:
        m = 5
        while (u//m)%3 == 0:
            m *= 3
        return order_three(20,B**(u//m),m)
    if u%2:
        return split(n,79,2113)
    if u%4 == 2:
        return split(n,79,425000)
    s,F,A,D,vary,kind = ROWS[u%20]
    k = (n+s)//4
    assert k%F == 0
    return split(n,s,A*(k if vary else 1)//D,kind)


def row_proof():
    assert B == 2**2*3**2*7*109 and (80*B)%840 == 0
    assert B%79 == 55 and (B*B+B+1)%79 == 0
    for f,t in ((B+1,2113),(B*B+1,425)):
        assert f%t == 0
    assert (20*2113)**2 % 2113 == (20*425)**2 % 425000 == 0
    assert (4*2113+1)%79 == (4*425000+1)%79 == 0
    for r,(s,F,A,D,vary,kind) in ROWS.items():
        # Induction in u += 20: the powers need not be units at every prime.
        T = 4*F*(s if vary or kind == 2 else 1)
        assert 80*B**r*(B**20-1)%T == 0
        n = 1+80*B**r
        k = (n+s)//4
        assert k%F == 0
        if vary:
            assert F%A == F%D == 0
        else:
            assert D == 1 and F*F%A == 0
        split(n,s,A*(k if vary else 1)//D,kind)


def isprime_small(q):
    return q > 1 and all(q%d for d in range(2,isqrt(q)+1))


def prime_example():
    p = 1+80*B**90
    fac = {2:184,3:180,5:1,7:90,109:90}
    assert all(isprime_small(q) for q in fac)
    assert p-1 == prod(q**e for q,e in fac.items())
    assert pow(59,p-1,p) == 1
    assert all(gcd(pow(59,(p-1)//q,p)-1,p) == 1 for q in fac)
    assert pow(B,6,79) == 1 and pow(B,2,79) == 23
    z = every(90)
    assert z == order_three(20,B**2,45) and z[0] == (p+79)//4
    print("Prime digits:",len(str(p)), "mod 840:",p%840,
          "denominator digits:",[len(str(x)) for x in z])


def fs(y):
    f = (y+1,y*y-y+1,phi10(y),
         y**8+y**7-y**5-y**4-y**3+y+1)
    assert min(f)>0 and prod(f)==y**15+1
    return f


def unpack(y,key):
    i,j,*v = key
    return 2**i*5**j*prod(t**e for t,e in zip(fs(y),v))


def lookup():
    table = {}
    for y in range(2,79):
        if pow(y,39,79) != 1:
            continue
        for key in product(range(5),range(3),*(range(3),)*4):
            t = unpack(y,key)
            if (4*t+1)%79 == 0:
                assert (20*(y**15+1))**2 % t == 0
                table[y] = key
                split(1+80*y**15,79,t)
                break
        assert y in table, y
    assert len(table) == 38
    return table


def general_79(b,u,table):
    assert b > 1 and b%79 not in (0,1,78) and u>0 and u%30 == 0
    e = u//5
    for q in (3,13):
        while e%q == 0:
            e //= q
    m = u//e
    assert e%2 == 0 and gcd(e,39) == 1 and m%30 == 15
    y = b**e
    return split(1+80*b**u,79,unpack(y,table[y%79]))


if __name__ == '__main__':
    row_proof()
    for u in range(1,121):
        every(u)
    prime_example()
    assert isprime_small(79)
    table = lookup()
    print("79-residue witnesses:",len(table))
    for u in (30,90,390):
        for b in range(2,78):
            general_79(b,u,table)
    print("All checks passed.")

