# The positive-lift simplification of short-HJ local classification

**16 December 2026. Elementary proof update.** Higher-power fibre-size computations remain useful quantitative information, but they are **not needed** to prove the finite-menu short-HJ classification. This addendum concerns length at most three and does not extend to full Type I/II representations.

## Positive rational lift lemma

Let \(N>1\), let \(u,v>0\) be integers with \(\gcd(v,N)=1\), and suppose
\[
 X,Y,A,m\ge1,\quad XY=N A+1,\quad X+1=A m,\quad
 X\equiv-u v^{-1}\pmod N .
\]
Then the **sharp** bound is
\[
N\le 2uv+u+v.
\]

Indeed \(vX+u=Ni,\ uY+v=Nt\) for positive integers \(i,t\): the latter follows by multiplying \(XY=NA+1\) by \(v\), giving \(iY-vA=t\). Using \(X+1=A m\) and \(Y=(N t-v)/u\) gives
\[
 m=\frac{u(Ni-u+v)}{iNt-iv-ut},\qquad
 tm-u=\frac{uv(i+t)}{iNt-iv-ut}.
\]
The denominator is positive because \(m>0\) and its numerator is positive. Thus \(H=tm-u\) is a positive integer and the exact identity is
\[
 N=\frac ui+\frac vt+\frac{uv}{H}\left(\frac1i+\frac1t\right)\le 2uv+u+v.
\]
Equality requires \(i=t=H=1\) and is attained for \(X=2u+1,\ Y=2v+1,\ A=2,\ m=u+1\), provided \(\gcd(u,v)=1\) so that \(v\) is a unit at \(N\).

### Sharper at an inert prime with an integer lift

If \(v=1\), \(N=r\) is an odd prime and \((u/r)=-1\), then
\[
r\le (5u+1)/2.
\]
The only excluded first case \(i=t=H=1\) gives \(r=3u+1\) and hence \(u\equiv -3/9\bmod r\) is a square: a primitive cube root of unity modulo \(r\) gives a square root of \(-3\). If \(i\ge2\) the exact identity is at most \(2u+1\); likewise if \(i=t=1\) and \(H\ge2\). The remaining case \(t\ge2\) is at most \((5u+1)/2\). This bound is sharp even among inert primes: for \(r=(5u+1)/2\) prime with \(r\equiv13\bmod20\), take \(i=1,t=2,H=1,\ X=(3u+1)/2,Y=5,A=3,m=(u+1)/2\). Then \(u\equiv-1/5\bmod r\) and \((u/r)=(-5/r)=-1\). For example \(r=13,u=5\). In particular positive lift 7 at prime 23 is already impossible at the first level by this bound, without listing base classes.

## How this bypasses the higher-power census

In `short-hj-rational-local.md` a fixed odd prime \(r\) and a class \(w_0\not\equiv0\bmod r\) are given. For an unsupported nonsquare class, take the literal positive integer \(w\in\{1,\ldots,r-1\}\) in that class, and require \(p\equiv w\bmod r^J\); take \(p\equiv1\) at all needed away factors. A finite rational menu reduces to finitely many constant-two-digit templates by the polynomial and ceiling-division argument there, so choose \(J\) above their \(r\)-exponents and include their away moduli in this CRT prescription.

Each negative length-three template at modulus \(N A\), \(N=r^j\), has the pattern of the lemma with \(u=w,v=1\). For a fixed adjacent pair \(X,Y\), \(XY-1=N A\) and \(p\equiv-X\bmod N A\); the away-1 condition yields \(A\mid X+1\). For a fixed endpoint pair, all the \(r\)-power lies in one endpoint \(N A\) since a prime-input word has coprime endpoints. The other endpoint \(X\) satisfies \(p\equiv-X\bmod N A\) and \(p\equiv-N A\bmod X\), so away-1 gives the same pattern \(A\mid X+1\), \(X\mid N A+1\). Length two with negative sign would need \(p\equiv-1\bmod r\), already a base-level class.

Negative sign requires \(j\) odd: factors away from \(r\) are residues at \(p\), including 2. The base \(j=1\) is excluded by the earlier exact base-dual classification. For every \(j\ge3\), \(N=r^j\ge r^3>3w+1\), so the positive-lift lemma excludes the template automatically. The CRT class is reduced (as \(r\nmid w\)); Dirichlet supplies arbitrarily large primes in it. This proves noncoverage by any finite menu without a union bound over higher powers. It naturally yields an explicit common pattern of lifts, not only an existence-by-measure argument.

The converse base templates from `short-hj-rational-local.md` are unchanged. The higher-level densities there and in `short-hj-local-duality.md` are separate refinements, not dependencies. The same idea with the positive literal \(w=7\) and \(r=23\) creates the elementary full-vs-short separation; see `esa-full-short-gap.md`.
