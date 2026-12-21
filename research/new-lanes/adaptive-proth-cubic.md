# Exact cube-root cutoff for 3·2^m+1, and a positive-density set of bases

December 16, 2026. Candidate theorem, no priority claim. This strengthens the fourth-root upper bound in the earlier Proth work. The square-root impossibility proof is in the separate index-three note.

**Elementary statement.** Let H be positive and even, \(H\equiv\pm2\bmod5\), and impose either
1. \(H\bmod7\in\{2,3,4,5\}\), or
2. \(7\nmid H\) and \(H\bmod19\in\{\pm7,\pm11\}\).

For **every** \(m\ge1,\ N=3H^m+1\) has three distinct positive denominators for \(4/N\). This includes \(H=2\). A finite menu of rational functions in \(((N-1)/3)^{1/3}\) suffices, but no finite menu of rational functions even in both \(\sqrt N\) and \(\sqrt{N-1}\) suffices. The first alternative alone gives explicit bases of density 4/35. A density amplification below gives at least 24/95 of all positive H for this exact index-3 property. The statements are about every integer value, not only prime outputs.

## Congruence exits

For a row with \(Q=4acd-1\) and \(Q\mid cN+a\), put \(b=(cN+a)/Q\). Use the triple
\[
 (abd,\ Nacd,\ Nbcd).
\]
The identity follows upon multiplication by \(Nabcd\), since \(4abcd=cN+a+b\).

* If \(4\nmid m\), the powers of H modulo 5 give \(N\equiv0,2,3\bmod5\). At 0 scale (2,4,20) for 5 by N/5. At 2 use \((a,c,d)=(1,2,2)\), \(Q=15\); at 3 use \((2,1,2)\), \(Q=15\). Both divisibilities use \(N\equiv1\bmod3\). In the first row N=7 would give b=1, so use (2,15,210) for 7 itself. Otherwise b>1 in that row. In the second b is odd, hence not 2. In both b<N and the entries are distinct.
* If \(4\mid m,\ 3\nmid m\), in case 1 the fourth power of H has order 3 modulo 7. Thus \(H^m\equiv2,4\bmod7\), so \(N\equiv0,-1\bmod7\). At 0 scale (2,15,210) by N/7. At −1 use \((1,1,2)\), \(Q=7\).
* In the same exponent range in case 2, \(H^4\) has order 3 modulo 19, so \(H^m\equiv7,11\bmod19\) and \(N\equiv3,15\bmod19\). At 15 use \((1,5,1)\), \(Q=19\); at 3 use \((1,6,4)\), \(Q=95\), valid also modulo 5 since \(N\equiv4\bmod5\). Throughout the last two bullets \(N\ge49\), and \(1<b<N\) gives distinct positive denominators.

## Two cubic rows for the remaining exponents

When \(12\mid m\), set
\[
 T=H^{m/3},\quad A=T+3,\quad C=T^2-3T+9 .
\]
Then \(N=3T^3+1,\ 3AC=N+80,\ T\equiv0\bmod8,\ T\equiv1\bmod5,\ T\bmod7\in\{1,2,4\}\). Use
\[
 (f,e)=
 \begin{cases}
 (21A,C/7)&T\equiv1,2\bmod7,\\
 (7C,3A/7)&T\equiv4\bmod7 .
 \end{cases}
\]
The first case uses \(C\equiv(T-1)(T-2)\bmod7\), and the second uses \(7\mid A\). In both rows f≡−1 mod40 by the two congruences at 8 and 5. Put
\[
 c=(f+1)/40,\qquad b=ce-2 .
\]
Since \(fe=N+80\), we have \(40b=N+e\), and since \(b+2=ce\) the triple is
\[
 \boxed{(10b,\ 10cN,\ 5bcN)}.
\]
The entries are strictly increasing: \(2<b<N\) from \(N\ge12289,\ 1\le e\le N+80\). For instance \(m=12,\ H=2\) gives \(N=12289\) and \((3080,1228900,189250600)\).

## Lower bound

For every even H, \(P(t)=3t^2+1,\ t_j=H^{j!}\) satisfies the general quadratic obstruction in the index-three note. Indeed \(P(t_j)\) is eventually 1 at every fixed prime power whose prime divides H, and eventually 4 at all other fixed prime powers. These are unit squares, since 2|H. Moreover \(P(t_j)\) is eventually nonsquare: if \(z^2-1=3H^{2j!}\), allocate the full prime powers of \(H^{2j!}\) to \(z\pm1\) as in that note, except that the larger 2-part is allowed a loss of one factor 2. One of the coprime groups of base factors must exceed \(\sqrt H\), so its \(2j!\)-th power, even divided by 2, eventually exceeds \(z+1\). The impossibility follows because \(\sqrt{P(t_j)-1}=\sqrt3\,t_j\). Thus **three is the least single root index** in the indicated finite-menu model. This does not give lower bounds for arbitrary adaptive algorithms.

## Density amplification

We may relax \(H\equiv\pm2\bmod5\) to \(5\nmid H\) if for v=0 and v=1 there is a prime \(q_v\equiv5\bmod8\) with \(H^{2^v}\equiv-1\bmod q_v\). Only the first congruence bullet needs a change: for m of exact 2-adic valuation v use \(q=q_v\). Then \(N\equiv-2\bmod q\), so \(3q\mid N+2\). Choose \(a=2,\ c=1,\ d=(3q+1)/8,\ Q=3q\). Now \(b=(N+2)/(3q)\) is positive and odd and less than N, hence b≠a and the entries are distinct. These q's may depend on the base H but not on m.

For each v=0,1 such a prime exists for a density-one set of H. For any finite sample of primes q≡5 mod8, the proportion missing every congruence is exactly \(\prod_q(1-r_v/q)\) in the natural-density limit by the Chinese remainder theorem, with \(r_0=1,\ r_1=2\) since −1 has exactly two square roots at those primes. The product tends to zero by divergence of the reciprocal sum in that class, e.g. the fixed-modulus prime number theorem and partial summation (see [Elsholtz–Tao](https://arxiv.org/pdf/1107.1010), (A.13)–(A.14)). A union of the two exceptional sets still has density zero. The remaining simultaneous restrictions on H therefore supply a subset of bases of density
\[
 \frac12\frac45\left(\frac47+\frac27\frac4{19}\right)=\frac{24}{95}.
\]
This means one such base works for **every exponent**, not merely density-one many exponents. This is a different direction of counting from the fixed-shift-23 result.

## Supporting exact test

```python
def standard(N,a,c,d):
    Q=4*a*c*d-1
    assert (c*N+a)%Q==0
    b=(c*N+a)//Q
    return a*b*d,N*a*c*d,N*b*c*d
def solve(H,m):
    N=3*H**m+1
    if N==7:return 2,15,210
    if m%4:
        if N%5==0:return tuple(k*(N//5) for k in (2,4,20))
        return standard(N,*{2:(1,2,2),3:(2,1,2)}[N%5])
    if m%3:
        if H%7 in (2,3,4,5):
            if N%7==0:return tuple(k*(N//7) for k in (2,15,210))
            return standard(N,1,1,2)
        return standard(N,*{3:(1,6,4),15:(1,5,1)}[N%19])
    T=H**(m//3)
    A=T+3
    C=T*T-3*T+9
    f,e=(7*C,3*A//7) if T%7==4 else (21*A,C//7)
    assert f*e==N+80 and (f+1)%40==0
    c=(f+1)//40; b=c*e-2
    return 10*b,10*c*N,5*b*c*N
count=0
for H in range(2,1331,2):
    if H%5 not in (2,3) or H%7==0:continue
    if H%7 not in (2,3,4,5) and H%19 not in (7,8,11,12):continue
    for m in range(1,61):
        N=3*H**m+1;x,y,z=solve(H,m)
        assert min(x,y,z)>0 and len({x,y,z})==3
        assert 4*x*y*z==N*(x*y+x*z+y*z)
        count+=1
print(count,"exact triples")
```

Output: 10,080 exact triples. The finite test supports the formulas and is not used to infer the result at unbounded exponents.
