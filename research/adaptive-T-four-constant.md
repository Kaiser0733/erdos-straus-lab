# T at index four: the two constant-F exits are impossible

16 December 2026. Standalone candidate case note, extending the endpoint calculation in the O-four note. Not a proof of the conjecture, and not an exclusion of all T cases on its own.

Let \(B=2^u3^v,\ u\ge1,\ v\ge0,\ Y=B^{j!/4},\ P(X)=1+15X^4\). In template T one has positive integer parameters at \(X=Y\):
\[
 Fb=PC+A,\qquad 4ACm=P+F.
\]
Suppose the parameters come from fixed rational functions and work for infinitely many j. Each is a rational polynomial: long division leaves a proper remainder tending to zero and the polynomial part has bounded denominators on integers. The identities hold over \(\mathbb Q[X]\). All parameters are positive everywhere on the real axis, since at the largest real zero they would be nonnegative and the second identity, then the first, excludes any zero. At a prime q the applicable endpoint is 0 if \(q\mid B\), otherwise 1, since Y tends to that value q-adically by Euler's theorem. Each parameter is q-integral at its applicable endpoint.

Consider **F constant, m quadratic, one of A,C quadratic and the other constant**. The quartic \(P+F\) splits as a product of two rational quadratics. Comparing the two monic factors shows
\[
 s=F=60t^4-1,\quad
 L=\frac\lambda2(X^2\pm2tX+2t^2),\quad
 m=\frac\mu2(X^2\mp2tX+2t^2),\quad
 \lambda\mu D=15 ,
\]
where D is the constant among A,C, L the quadratic, and t is a positive integer. Indeed the linear coefficients of the monic factors are opposite, not zero (otherwise constants would have sum zero and positive product); the constant coefficients are equal and then twice the square of the half-linear coefficient. A fourth-power denominator dividing 60 is one. Since s is coprime to B,
\[
    L(1)+16D\equiv0\pmod s\ \ (L=A),\qquad
    16L(1)+D\equiv0\pmod s\ \ (L=C).
\]
Both D and L(1) are units there by \(4L(1)D m(1)=16+s\).

If t is even, every prime in \(L(1)D\), numerator or denominator, has Jacobi symbol +1 modulo s: at 2 use \(s\equiv7\bmod8\), at 3 use \(s\equiv-1\bmod3\) and reciprocity, and at any other prime q use endpoint integrality, \(q\mid16+s\) and reciprocity again. Both congruences require symbol −1, impossible.

For t odd, write \(Q=3^e\), where \(e=v_3(t)\) if \(3\mid B\) and e=0 otherwise. Set \(t=QT,\ V=(s+16)/3=5(1+4t^4)\). Write in reduced form
\[
 \frac{2L(1)}D=3^j\frac{a}{b_0},\qquad
 -6e-1\le j\le2e+1,\qquad a b_0\mid V.
\]
Indeed the 2-integrality of \(L(0),m(0),D\) and the product 15 force \(\lambda,\mu,D\) all odd 2-units. The quadratics in parentheses are odd at 1, are 3-units there, and have valuation \(2e\) at the applicable 3-endpoint. Thus \(v_3(L(1)),v_3(m(1))\ge-2e\), with sum \(1-v_3(D)\), giving the bounds. At all other primes use \(4L(1)D m(1)=3V\). All primes in V are 1 modulo 4, since \(1+4t^4\) is a square plus 1. In particular \(a,b_0\equiv1\bmod4\), and \(3\nmid V\).

Below abbreviate **\(b_0\) by b**, no longer the polynomial b, and use j only for the signed 3-valuation. We will exclude both
\[
 \tag{A}3^j a+32b\equiv0\pmod s,\qquad
 \tag{C}8\cdot3^j a+b\equiv0\pmod s.
\]
The cases \(t=1,3,5,7\) may all be removed by the short exact loop at the end. The estimates below use \(t\ge9\), hence
\(s\ge4859,\ s>59.98\,t^4,\ V/s<0.335,\ (1+16/s)^2<1.007\).

**Useful bound.** For positive integers z,w with \(s\mid za+wb\), if \(za\ge\theta s\) then multiplying by \(3V/a\) gives a positive multiple \(16z+3w bV/a\) of s, hence
\[
 s\ \le\ 16z+\frac{w z^2}{3\theta^2}(1+16/s)^2.
\tag{1}
\]
This uses \(b\le V/a\). If \(16\mid w\), the right side can be divided by 16, since s is odd. The exchanged estimate holds too.

## Nonnegative j

For (A) take \(z=3^j\le3Q^2,\ w=32\). If \(za\ge s/2\), (1) after division by 16 gives \(s\le3Q^2+24Q^4(1+16/s)^2\), impossible. Otherwise the exchanged estimate gives \(s\le512+4096Q^2(1+16/s)^2\), also impossible for \(t\ge9\) since \(Q\le t\).

For (C) put \(z=8\cdot3^j\le24Q^2\). The quotient \((za+b)/s\) is 3 modulo 4 since \(b\equiv1\bmod4\) and \(s\equiv3\bmod4\). Thus \(za>2.6s\), and (1) gives
\(s\le384Q^2+576Q^4(1+16/s)^2/(3\cdot2.6^2)\), impossible.

## Negative j, \(R=3^{-j}\le3Q^4\)

Write \(U=3Q^4/R\). For (A) the two positive multiples of s are \(a+32Rb,\ 5UT^4a+8b\); for (C) they are \(160UT^4a+b,\ 8a+Rb\), using \(60Q^4T^4=s+1\). In either case denote the quotients in the order displayed by H,K and put \((x,y)=(a,b)\) or \((b,a)\), respectively. Then
\[
 (sH-x)(sK-8y)=8(s+1)xy,\qquad H\equiv3\bmod4,\quad K\text{ odd}.
\]
Putting \(l=V/(xy)\) gives
\[
 \tag{2} 3 l=\frac8{HK}+\frac1{yH}+\frac8{xK}+\frac{16}{xy}.
\]
If \(l>1\), then \(l\ge5\). For \(xy\ge5\) the right side is at most \(8/3+1/3+8+16/5<15\); for \(xy=1\) it is at most 27 while \(l=V>1600\). Thus \(l=1,\ xy=V,\ 16/(xy)<0.01\). Equation (2) implies \(K<5\).

If \(K=3\), then \(x\ge5\) gives a right side less than 3, so \(x=1,\ y=V\). Now \(1/3=8/(3H)+1/(yH)+16/y\) implies \(H>8\), hence \(H\ge11\), which makes the right side too small. If \(K=1\), then \(x\ge5\). For \(H\ge7\) the right side is at most \(8/7+1/7+8/5+0.01<3\). For \(H=3\) the equation gives \((x-24)(y-1)=72\). As \(x\equiv1\bmod4\), the candidates are \(x-24=1,9\); both give \(xy\le1825<V\).

## Negative j, \(R=3Q^4 W,\ 3\le W\le Q^2\)

Here \(Q\ge3\). For (A) there are positive integers h,k with
\[
 a+96Q^4W b=sh,\quad 5T^4a+8W b=sk,\quad a+h=12Q^4 k.
\]
The second follows by multiplying the first by \(5T^4\); the last follows by elimination. Since \(k\equiv3\bmod4\), if \(5T^4a<s/2\), then \(8Wb>2.5s\) and (1) applied to the second equation gives
\[
 s\le128W+\frac{320T^4W^2}{3\cdot2.5^2}(1+16/s)^2<s .
\]
So \(a>5.99Q^4\), giving \(8Wb/s<0.05\) by \(b\le V/a\). Hence \(a>35Q^4\), and \(h\le0.335+96\cdot0.335 W/35<1.04W\).

As \(ab\mid V\), the equations give \(b\mid a+16h,\ a\mid8W b+16k\). The product of the quotients is
\[
 8W+16\left(\frac{k}b+\frac{8Wh}a+\frac{16hk}{ab}\right).
\]
The parentheses are a positive integer since ab is odd. But \(a\le8Wb+16k\) and \(a+h=12Q^4 k\) imply \(k/b\le9.04W/(12Q^4-16)<0.086\). Hence the parentheses are smaller than
\(0.086+8\cdot1.04/35+16\cdot1.04\cdot0.086/(35Q^2)<1\).

For (C) the corresponding equations are
\[
 8a+3Q^4 W b=sh,\quad160T^4a+W b=sk,\quad 8a+h=3Q^4 k.
\]
Here \(k\equiv-W\bmod4\), so **\(W/k\le Q^2/3\)**: if \(W=Q^2\) then \(k\ge3\), and otherwise W is at most \(Q^2/3\). If \(160T^4a<0.6ks\), then \(Wb>0.4ks\), and (1) gives
\[
  s\le16W+\frac{160T^4(W/k)^2}{3\cdot0.4^2}(1+16/s)^2<s.
\]
Hence \(a>0.224 k Q^4\), then
\(Wb/(ks)<0.335/(3\cdot0.224 Q^2)<0.056\), then \(a>0.353 k Q^4\).

This time \(b\mid a+2h,\ a\mid Wb+16k\), so the product of the quotients is \(W+2M\) with
\[
  M=\frac{8k}b+\frac{Wh}a+\frac{16hk}{ab}
\]
a positive integer. Modulo 4 the **first** equation gives \(h\equiv W\), so \(M\equiv1\bmod4\). Modulo 3, \(h\equiv a\), so \(3\mid M\) by the factor \(8k(a+2h)\) in the numerator and \(3\mid W\). Thus \(M\ge9\).

On the other hand \(a\le Wb+16k\), so
\[
 \frac k b\le\frac W{0.353Q^4-16}<0.716,\qquad
 \frac{h k} W
 \le\frac{8\cdot0.335}{0.353Q^4-16}
       +\frac{3\cdot0.335}{0.353}<3.07 .
\]
The latter uses \(a\le V/b,\ b\le V/a\) in the first equation. Therefore
\[
 \frac{Wh}a<\frac{3.07}{9\cdot0.353}<0.967,\qquad
 M<8\cdot0.716+0.967+
       \frac{16\cdot0.967}{0.353\cdot81-16}<9 ,
\]
a contradiction.

### Small-case checker

Plain Python 3.8 or newer; integer arithmetic only. The two choices \(e=0,v_3(t)\) are both included because the tested j-intervals are nested.

```python
for t in (1,3,5,7):
    V = 5*(1+4*t**4)
    s = 3*V - 16
    e = 0
    while t % 3**(e+1) == 0:
        e += 1
    for a in range(1,V+1):
        if V % a:
            continue
        for b in range(1,V//a+1):
            if V % (a*b):
                continue
            for j in range(-6*e-1, 2*e+2):
                z = pow(3,j,s)*a
                assert (z+32*b) % s and (8*z+b) % s
print("Small cases excluded.")
```
