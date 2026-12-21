# First aperture need not give a bichromatic edge

This is a counterexample to a *shortcut*, not to Erdős–Straus.

For odd prime p=1 mod 8 call an integer inert if its Legendre symbol at p is −1. The first aperture t is the least x≥1 for which p+x or px+1 has an inert divisor. A stronger test asks for such a divisor L with L=−1 mod x (a direct or mirror graph hit). It is false that the stronger test always works at x=t.

Take p=908041=1081·840+1. Trial division through 952 proves primality, since 952²<p<953². Complete prime factorizations:

    x     p+x                 px+1
    1     2·454021            2·454021
    2     3·302681            3²·201787
    3     2²·227011           2²·13·52387
    4     5·181609            5·97·7489
    5     2·3²·61·827         2·3·11·68791

Only 11 and 68791 in this table are inert. Thus t=5. In the last right entry every inert divisor is one of 11 or 68791 times one of 1,2,3,6. Their residues mod 5 are only 1,2,3, not 4. Both tests fail there.

At x=7 the direct choice L=76 is inert and ≡−1 mod 7, dividing p+7. Put y=(p+7)/76=11948=4·2987 and v=77/7=11. Then p=7yv−7−y, giving the genuine split with distinct denominators (2987·76, p·2987·11, p·2987·11·76).

Self-contained Python check (standard library only):

~~~python
from math import isqrt

def factors(n):
    out = []
    for q in range(2, isqrt(n) + 1):
        while n % q == 0:
            n //= q
            out.append(q)
    if n > 1:
        out.append(n)
    return out

p = 908041
assert factors(p) == [p] and p % 840 == 1
def inert(d):
    return pow(d, (p - 1) // 2, p) == p - 1

for x in range(1, 6):
    for n in (p+x, p*x+1):
        fs = factors(n)
        neg = {q for q in fs if inert(q)}
        assert neg == ({11, 68791} if x == 5 and n == p*x + 1 else set())
        divs = {1}
        for q in fs:
            divs |= {q*d for d in divs}
        assert not any(inert(d) and (d+1) % x == 0 for d in divs)
assert inert(76) and (p+7) % 76 == 0 and 77 % 7 == 0
a, b, c = 227012, 29835503137, 2267498238412
assert 0 < a < b < c and 4*a*b*c == p*(a*b + b*c + c*a)
print("OK")
~~~
