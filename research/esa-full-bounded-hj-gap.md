# A logarithmic depth gap for every fixed HJ length cap on full Type II witnesses

**16 December 2026. Elementary reduction plus Dirichlet–Linnik construction; no priority claim.** This extends the scope of [the length-at-most-three gap](esa-full-short-gap.md) in a different direction. At length at most three that earlier result excluded all Legendre-negative HJ words. Here at greater lengths we exclude only *actual normalized ordinary Type II witnesses*. Negative sign alone is not a witness. These are primes with known splits, not counterexamples.

## Statement

For every fixed length cap \(L\ge3\), there are a fixed prime \(r\) and a fixed true Type II witness at ordinary modulus \(r\), in the sense that its small coordinates are constant throughout the construction, with this property. For every sufficiently large \(T\) one can find a prime \(p\equiv1\bmod840\), \(\log p\asymp T\), such that:

1. \(r\) is the smallest full Type II ordinary modulus for \(p\).
2. Every full Type II ordinary modulus \(q\le T\) has a negative HJ word of length greater than \(L\).
3. A genuine Type II ordinary modulus \(v\in(T,2T]\) has a length-two word.

In fact, given any coordinate bound \(B\), the construction can force \(\min(a,c)>B\) in every exact primitive normalized witness
\[
q=4Dac-1\le T,\qquad qb=pc+a
\]
while retaining one fixed \(r\). Positivity and the \(p\)-free first denominator \(Dab\) are part of the true Type II condition. No hypothesis about the unbounded HJ search is needed.

## The shifted positive-lift identity

Suppose \(X,Y,A,m,s,u,v\ge1\), \(N>1\), \(v\) is a unit modulo \(N\), and
\[
 XY=NA+1,\quad X+s=Am,\quad X\equiv-u/v\bmod N.
\]
Put \(vX+u=Ni,\ uY+v=Nt\), where \(i,t\ge1\); the latter exists since \(iY-vA=(uY+v)/N\). Substitution into \(X+s=Am\) gives
\[
m=\frac{u(Ni-u+vs)}{iNt-iv-ut},\qquad
H=tm-u=\frac{uv(i+st)}{iNt-iv-ut}.
\]
The denominator is positive because \(m>0\) and its numerator is positive. Hence \(H\ge1\) and
\[
N=\frac ui+\frac vt+\frac{uv}{H}\left(\frac s i+\frac1t\right)
 \le u+v+uv(s+1).
\]
This is the additive-shift version of [the positive-lift lemma](short-hj-positive-local-lift.md).

## Construction

Choose \(a_0\ge B(B+2)\), put \(c_0=a_0+1\), and choose a prime \(r\equiv-1\bmod 4a_0c_0\) by Dirichlet. Write
\[
r=4D_0a_0c_0-1,\quad w=4D_0a_0-1,\quad r=(a_0+1)w+a_0>Bw(B+2)+1.
\]
In particular \(1<w<r\). Given \(T\gg r\), take \(M=\operatorname{lcm}(1,\ldots,T)\), \(r^J\parallel M\). Prescribe \(p\equiv w\bmod r^J,\ p\equiv1\bmod M/r^J\). Also choose \(v\in(T,2T]\) prime \(3\bmod4\) and require \(p\equiv-1\bmod v\), as in the earlier note. CRT gives a reduced class \(h\) modulo \(Mv\). Refine it to the class with least positive representative \(h+Mv\) modulo \(2Mv\). Since \(Mv\) is even it remains reduced. Linnik gives a prime \(p\) here with \(\log p\asymp T\), using \(\log M\sim T\). Ordinary fixed-modulus PNT gives \(v\).

At \(r\), \(b=(pc_0+a_0)/r\) is integral because \(wc_0+a_0=r\). It is positive and large, coprime to \(a_0,c_0\) by reducing the identity modulo them, and \(p\nmid D_0a_0b\). The triple \((D_0a_0 b,pD_0a_0c_0,pD_0bc_0)\) is an exact split. The normalized Type II character rule from [the full CF note](esa-full-cf-character.md) gives \((r/p)=-1\). Away from \(r\), all primes \(\le T\) are residues at \(p\) by reciprocity (including 2), so \(r\) is the smallest possible witness. At \(v\), \(v\mid p+1\) gives the true ordinary witness \(a=c=1,\ D=(v+1)/4,\ b=(p+1)/v\) and length 2.

For any true \(q\le T\), the same character rule gives \((q/p)=-1\), so \(q=NA,\ N=r^j>1\) with \(j\) odd. Assume \(s=\min(a,c)\le B\) and put \(X=\max(a,c)\). Then
\[
X(4Ds)=NA+1,\qquad A\mid a+c=X+s.
\]
The latter holds because \(p\equiv1\bmod A\) and \(q\mid pc+a\). Modulo \(N\), the same divisibility gives \(X\equiv-s/w\) if \(X=c\), or \(X\equiv-ws\) if \(X=a\). Apply the identity with \((u,v)=(s,w)\) or \((ws,1)\) respectively; both choices have \(uv=sw\). Since \(sw+1\ge s+w\), it gives
\[
r\le N\le sw(s+2)+1\le Bw(B+2)+1,
\]
contrary to the choice of \(r\). 

For the length conclusion use [the exact ordinary length formula](esa-full-cf-length-formula.md). If \(a,c>1\), put \(s=\min(a,c)\), \(t=\max(a,c)\bmod s\). The HJ length is \(3+S(s/t)\), with \(S\) the sum of regular CF digits. For a regular positive digit \(d\), the digit matrix \(\left(\begin{smallmatrix}d&1\\1&0\end{smallmatrix}\right)\) is entrywise at most the \(d\)-th power of the all-one-digit matrix \(\left(\begin{smallmatrix}1&1\\1&0\end{smallmatrix}\right)\); compare Fibonacci entries. Thus \(s\le F_{S+1}\). Take \(B=F_{L-2}\) (and if \(a=1\) or \(c=1\), the minimum is 1 anyway). The fixed witness at \(r\) has HJ length \(a_0+3\), whereas all \(q\le T\) fail the length cap.

## A growing length cap

Let \(L_0\) be any admissible Linnik exponent and choose \(0<\gamma<\beta/(4L_0)\), \(0<\beta<1\). The same construction may take \(B=\lfloor T^\gamma\rfloor\) and \(a_0=B(B+2)\) for each \(T\), then select \(r\) by Linnik rather than just Dirichlet. Thus
\[
 r\ll (4a_0(a_0+1))^{L_0}\ll T^{4L_0\gamma}\ll T^\beta.
\]
The constants in the second application of Linnik, to \(p\), are uniform in these data. Hence \(r\) is a genuine smallest ordinary Type II modulus well below \(T\asymp\log p\), but every genuine \(q\le T\) must have
\[
 \min(a,c)\gg (\log p)^\gamma,\qquad
 \operatorname{length}_{HJ}(p/q)\ge \left(\frac{\gamma}{\log\varphi}+o(1)\right)\log\log p,
 \quad \varphi=(1+\sqrt5)/2.
\]
The latter follows from \(F_{S+1}\le\varphi^{S}\). The same length-two rescue beyond \(T\) still holds. This is a separation between a **known small exact witness** and all exact witnesses having short continued-fraction shape, not a lower bound across all methods. For comparison, [Borowiecki, Theorem 9.7(a)](https://arxiv.org/pdf/2611.08717#page=80) uses Linnik on an all-residue CRT class to force *all* ordinary witness moduli above a logarithmic cutoff; here a genuine modulus remains below the cutoff and the obstruction is to the shape of those witnesses. No priority claim.

## Certified sample

For \(L=5\) use \(B=2,a_0=7,c_0=8,D_0=1,r=223,w=27\); the required inequality holds directly since \(223>2\cdot27\cdot4+1\). Put \(T=232,v=239\). The companion script Pocklington-certifies
\[
p=7489057850139308557111896331146763203330335217490933149312612674677910543051049764749689723069660192001.
\]
It checks every ordinary candidate modulus through 232, verifies the **unique** pair \((a,c)=(7,8)\) there at \(q=223\) (length 10), and reconstructs the distinct exact denominators at both that modulus and the length-two rescue \(v=239\).

**Boundary.** These are only separation and method-limit results. They do not rule out a short Type I split or other negative HJ words of length 4 or higher that do not carry an ordinary Type II split. They impose no limits on an adaptive search with unbounded integer data.
