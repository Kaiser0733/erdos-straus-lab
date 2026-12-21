# Projective dyadic certificates for the two w=1 corners

16 December 2026. **Finite congruence proof candidate**, extending the previously checked two-corner bound in adaptive-w1-dyadic.md. No general Erdős–Straus proof, no priority claim, no assumptions about large primes. The separate adaptive-w1-projective-code.md is plain Python 3.9+; keep assertions enabled. The numerical bound below concerns only the indicated family.

## Statement

For nonnegative integers \(u,v\), every \(N=1+5\cdot2^u3^v\) has a split \(4/N=1/x+1/y+1/z\) with three distinct positive integer denominators, except possibly in the following two regions:

* **Both** \(u,v-1\) are **positive** multiples of \(P_{15}=6329047725\cdot2^{148}\).
* **Both** \(u-4,v\) are **positive** multiples of \(P_{80}=5019589575\cdot2^{150}\).

Every member of the family with \(0\le u,v\le P_{15}\) is covered, **including** the endpoints. Indeed the first region requires \(v\ge P_{15}+1\), and \(P_{80}>P_{15}\). Since even the smaller lower bound for N in these regions is \(1+15\cdot6^{P_{15}}\), and \(6^4>10^3\), the result also covers all members at most \(10^{3P_{15}/4}\). The potential exception set in the exponent grid has upper density at most \(P_{15}^{-2}+P_{80}^{-2}<3\cdot10^{-109}\). This counts exponent pairs in increasing squares, not primes, and is not a probability assertion.

## 1. Starting point and added odd factors

By **adaptive-w1-dyadic.md**, including its initial and axis checks, it suffices to treat \(N=1+WX\), \(X=2^a3^b\), with:

|W|offsets \(a,b\)|known common divisor of both positive offsets|
|---|---|---|
|15|\(u,v-1\)|\(218243025\cdot2^{67}\)|
|80|\(u-4,v\)|\(264188925\cdot2^{51}\)|

We first use the same ordinary lifting rules, but allow unit prime powers up to 200000 instead of 100000. All code for this extension appears in the companion checker; the proof of the ordinary rules, including when no inverse for the unknown residue is required, is unchanged. In detail, use \(P=218243025\cdot2^{24}, m=29\) at 15, and \(P=264188925\cdot2^{24}, m=19\) at 80. Check all nonzero pairs \(0\le i,j<m\) corresponding to \((a,b)\equiv(Pi,Pj)\bmod Pm\). For clarity, there are two special cases at 15:

1. \((i,j)=(16,10)\): the checker subdivides this pair by checking all \(23^2\) pairs \((16P+29Pk,10P+29P\ell)\bmod 29\cdot23P\). None is the zero pair, and none is left out. This is a subdivision of a nonzero child, **not** a claim that the period may be multiplied globally by 23.
2. \((i,j)=(1,2)\): put \(A=1,\ C=200,\ F=1362559\). The common residue check gives \(4AC\mid N+F\) and \(F\mid NC+A\). Write \(b_0=(NC+A)/F,\ t=(N+F)/(4AC)\). A direct split is
\[
                  (Nb_0Ct,\ ACt,\ Ab_0t).
\]
Indeed \(4ACtb_0=Nb_0+NC+A\). All three entries are positive and distinct, as \(N>F\) gives \(b_0>C\), and \(NC>A\).

Thus any remaining pair must have \(Pm\mid a,b\). Combining with the stronger known powers of two by lcm gives the starting periods \(M2^j\) in the next step: \(M=6329047725,\ j=67\) at 15 and \(M=5019589575,\ j=51\) at 80.

## 2. Projective doubling with a residual odd relation

Write \(P=M2^j,\ a=PA,\ b=PB\). At each doubling we need to handle all A,B not both even. The old moving-root gates, proved in **adaptive-proth15.md** and **adaptive-torsion79.md**, let us assume the linear relation
\[
 B\equiv c A \pmod r,\qquad (r,c)=(3,1)\text{ at 15},\quad (39,-4)\text{ at 80}.
\]
In fact those gates already give splits unless the relation holds for \(a/g,b/g\) with \(g=\gcd(a,b)\). Multiplying that relation by \(g/P\) yields the displayed one without requiring \(g/P\) to be a unit. The converse is not needed.

Up to multiplication by an odd unit modulo 64, every pair not both even has exactly one of the following 96 orientations:
\[
          (1,v),\ 0\le v<64;\qquad (u,1),\ 0\le u<64,\ u\text{ even}.
\]
Normalize on the first coordinate when odd and otherwise on the second. Thus \((A,B)\equiv\lambda(u,v)\bmod64\) for some odd \(\lambda\). This normalization is **only** modulo 64; the relation modulo r is used on the actual A,B.

For each j the checker gives a short list of pairwise coprime integers \(q=1+d2^j>1\), each \(1\bmod8\) and coprime to 6. The lists store the d's only. No primality assumption is made. For each q it verifies
\[
 x=2^{rP},\qquad y=3^{rP},\qquad
 x^{64}=y^{64}=1,\qquad 2^{64P}3^{64cP}=1\pmod q.
\]
The negative exponent at 80 is legitimate since \(3\) is invertible. Now the key sign test at orientation \((u,v)\) is simply
\[
                            x^u y^v\equiv-1\pmod q .
\]
When it succeeds, \(X^r=x^A y^B\equiv(-1)^\lambda=-1\). Also
\[
 X^{64}=(2^{64P}3^{64cP})^A(y^{64})^{(B-cA)/r}\equiv1\pmod q .
\]
Since r is odd, taking an inverse of r modulo 64, necessarily odd, proves \(X\equiv-1\bmod q\). This argument does not assume a cyclic unit group, or that every square root of 1 is a sign.

For each orientation, start with residue set \(\{1\}\). For every successful sign test append to the existing set all its members multiplied by q, modulo 7 or 79 as applicable. Thus each produced residue is represented by the product Q of a subset of the successful q's. Pairwise coprimality gives \(Q\mid X+1\), and \(Q\equiv1\bmod8\). The checker verifies that one residue always satisfies the earlier dyadic exit:

* At 15, \(Q\equiv5,6\bmod7\). Use \(d=Q\) if the residue is 5 and \(d=(X+1)/Q\) otherwise. Then \(15d\mid N+14,\ N+15d\equiv0\bmod56\). With \(b_0=(N+14)/(15d),\ t=(N+15d)/56\), take \((Nb_0t,14t,14b_0t)\).
* At 80, \(K=(N+79)/4=20(X+1)\equiv40\bmod79\). The computed residue provides \(w=d Q^i((X+1)/Q)^\ell\) with \(d\mid400,\ i,\ell\in\{0,1,2\}\), giving \(w\mid K^2\) and either \(4w\equiv-1\) or \(w\equiv-40\bmod79\). These are the two explicit splits of **adaptive-torsion79.md**, §1.

The integrality, positivity and distinctness checks for these exits are exactly those of **adaptive-w1-dyadic.md**.

## 3. Replay and scope

The checker applies this doubling at every \(j=67,\ldots,147\) at 15, and at every \(j=51,\ldots,149\) at 80. Thus the powers of two left over are \(2^{148}\) and \(2^{150}\), respectively. Exact output, ordered as W, number of doublings, number of orientation checks, resulting period:

```
15 81 7776 2258279690633038619788303851835936673830446812469657600
80 99 9504 7164197639249639759328412219617454275600038163696844800
```

For extensions: search for factors \(1+d2^j\) with \(d=2^e h\), usually taking small \(e\) and \(h\mid rM\), occasionally allowing extra small odd multipliers. Filter by the three modular identities, then keep a few covering products for the orientations. The saved checker does not trust this search, only the final integer lists. The first obstacle in the smaller-period row is \(j=148\); the current search has no all-orientation certificate there. A proof that every future level admits suitable factors is absent.