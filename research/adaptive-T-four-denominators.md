# The all-quadratic T case: odd-prime denominator package

16 December 2026. Joint proof candidate with the pointwise lane; verify independently before reliance. This note is conditional on the **frontier** reduction and the companion **real estimates**; neither a novelty claim nor a general nonexistence result. Here the base is a power of two. More generally this argument needs F, F' and \(\gamma\) integral at 1 at every odd prime; the earlier sign lemma by itself does not give that.

## Coordinates and target

In the notation of **adaptive-T-four-frontier**, let
\(\alpha=b_{\rm T}/A,\ \beta=C_{\rm T}/A,\ \gamma=4A^2m,\ g=\alpha+\beta\).
Write \(P=1+15X^4\), and
\[
  F=\gamma\beta-P,\quad F'=\gamma\alpha-P,\quad
  F\alpha=1+P\beta,\quad F'\beta=1+P\alpha,\quad
  \alpha\beta\gamma=1+Pg.
\]
Both F and F' are positive, and together with \(\gamma\) are integral at \(X=1\) at odd primes by endpoint integrality. Suppress evaluation at 1 unless a polynomial variable appears.

Set \(N=2^t,\ G=N g,\ W=G+N/16\), with \(t\ge4\) as in the frontier. In this note **G,W denote endpoint numbers**, not primitive polynomials. They are positive integers: at 2 this follows from the surviving pattern, and at each odd prime \(16g+1=4b_{\rm T} C_{\rm T}m\) is integral. At 2 the surviving pattern gives
\[
 v_2(\alpha),v_2(\beta)\ge-t,\quad v_2(\gamma)\ge t+3,
\]
since U,V,W of the frontier all vanish modulo 2 at 1. Thus F,F' are positive integer multiples of 8, \(\gamma\) a positive integer multiple of \(8N\). As \(FF'=\gamma+256\),
\[
 \alpha=\frac{F'+16}{\gamma}
 \le \frac{1+256/\gamma}{8}+\frac{16}{\gamma}\le \tfrac12,
\]
and similarly for \(\beta\). In particular \(G\le N,\ W\le17N/16\). Also
\[
 \tag{1} \min(\alpha,\beta)\ \ge\ \frac{4G}{17N^2}.
\]
Indeed assume \(\alpha\le\beta\). Then \(F'=(16\alpha+1)/\beta\le16+2/g\).
As \(\alpha=(F'g-1)/(F'+16)>0\), the integer \(F'G-N\) is positive and divisible by 8. Hence \(\alpha\ge8/(N(32+2/g))\ge4G/(17N^2)\).

Normalize the surface coordinates (**a,b,C here are new integers, not template parameters**):
\[
 u=2a/L,\quad d=2b/L,\quad c=4C/L^2,\qquad
 a\ne0,\quad b,L>0,\quad \gcd(a,b,L)=1 .
\]
The sign of a follows u; the real bounds use its absolute value. Here \(b,L\) are odd, \(v_2(C)=t-2,\ v_2(a)\ge t+2\), and
\[
 \tag{2}
 C L^4=15(a^2-C)Z,\qquad Z=(a^2+b^2-4C)^2-4Cb^2 .
\]
In fact C is a positive integer. A negative valuation \(m\) at an odd q would give \(v_q(Z)=2m\), whence \(m+4v_q(L)=v_q(15)+3m<m\), impossible. Put
\[
 D=\frac{|a^2-C|}{\gcd(a^2,C)}.
\]
By (2), \(D\mid L^4\). We claim there is a positive integer \(D_2\) satisfying
\[
 \boxed{\ D_2\mid G,\quad D\le3 W^{2/3}D_2,\quad
               L^4\le15 W^{2/3} b^2/D_2\ .\ }
 \tag{3}
\]

## Local coordinates and a useful observation

Fix an odd \(q\mid L\), abbreviating its valuation by v. Let
\[
 l=v(L),\quad e=v(b),\quad \epsilon=v(15),\quad
 E=L\eta=\frac{a(a^2+b^2-6C)}{2C},\quad
 X_\pm=a\pm b,\quad R_\pm=X_\pm+E,\quad S_\pm=4C+E X_\pm.
\]
Further define
\[
 T_i=R_i(R_i^2-2S_i),\quad J_i=R_i^4-3R_i^2 S_i+S_i^2,
 \qquad M_i(X)=L^2X^2-LR_iX+S_i.
\]
The frontier formulas rescale to
\[
 J_i-ET_i=-L^4/15,\qquad
 \alpha(X)=-\frac{L^4 M_+(X)}{120 b C T_-},\qquad
 \beta(X)= \frac{L^4 M_-(X)}{120 b C T_+}.
 \tag{4}
\]

Let \(\nu\) be the minimum q-valuation of polynomial coefficients. If \(\nu(\alpha)>0\), then
\[
 \tag{5} v(W)\ge\nu(\alpha)=v(\text{leading coefficient of }\alpha).
\]
Indeed \(F\alpha=1+P\beta\) at 1 implies \(\beta(1)\) a unit. In \(F'\beta=1+P\alpha\) the right side reduces to 1, so the normalized reductions of \(F',\beta\) are constant (divide each by its Gauss power before reduction). Hence \(\nu(\beta)=0\). The polynomial \(1+P\beta\) has normalized degree 4: when \(q\nmid15\) this is immediate, and otherwise its reduction vanishes by evaluation at 1 and its \(X^4\)-coefficient \(15\beta_0\) has valuation exactly 1. Consequently \(\nu(F)=\epsilon-\nu(\alpha)\le0\). As \(F=\gamma\beta-P\), its normalized reduction has degree at most 2: for negative valuation this uses the constant normalized reduction of \(\beta\); for valuation zero, \(q\mid15\) and P has constant reduction. Therefore \(\alpha\) must retain degree two in its normalized reduction. Finally \(16W/N=\alpha\beta\gamma\) gives (5). The exchanged observation is identical.

## Prime-by-prime proof of (3)

**First \(q\nmid C\)** is necessary. Otherwise put \(m=v(C)>0\). If \(q\mid a\), b is a unit and Z is a unit, so (2) gives \(v(a^2-C)>m\), forcing \(2v(a)=m\). If \(q\nmid a\), then \(v(Z)>m\); hence \(q\mid a^2+b^2\), b is a unit and \(2v(a^2+b^2)=m\). In both cases \(v(E)=-m/2\), both \(X_i\) are units, and
\(v(R_i)=v(S_i)=-m/2,\ v(T_i)=-3m/2\).
By (4) both \(\alpha(1),\beta(1)\) have valuation \(4l-\epsilon>0\). This contradicts \(\alpha\beta\gamma=16g+1\) with \(\gamma(1)\) integral.

Thus all \(R_i,S_i\) are q-integral, and \(h=v(D)=v(a^2-C)\) when \(q\mid a^2-C\), otherwise \(h=0\). In each case define \(h_2=v_q(D_2)\) as specified, defaulting to 0.

**Case 1: \(e=0\).** At least one \(T_i\) is a unit. Otherwise (4) makes both \(J_i\) vanish modulo q; \(T_i=J_i=0\) in the residue field forces \(R_i=S_i=0\) (use \(R_i=0\) or \(R_i^2=2S_i\)). But \(R_+-R_-=2b\) is a unit. One polynomial in (4) therefore has \(\nu\ge4l-\epsilon>0\), and (5) gives \(v(W)\ge6l-\epsilon\). Also \(h\le4l-\epsilon\) by (2). Thus \(h\le 2v(W)/3\) and \(4l\le 2v(W)/3+\epsilon\).

**Case 2: \(e>0,\ h>0,\ q\ne3\).** The integer a is a unit. Modulo q one has \(C=a^2,\ E=-5a/2,\ R_i=-3a/2,\ S_i=3a^2/2,\ T_i=9a^3/8\), and \(Z=9a^4\). Hence \(h=4l-\epsilon\), and both endpoint valuations in (4) equal \(4l-\epsilon-e\). They cannot both be positive, so \(e\ge h\). Moreover
\[
 g(1)=\frac{L^4\big(M_-(1)T_--M_+(1)T_+\big)}
                 {120 b C T_+T_-}.
 \tag{6}
\]
The difference has valuation at least e because the two signs agree modulo \(q^e\). Hence \(v(G)\ge h\). Set \(h_2=h\); then \(4l\le2e-h_2+\epsilon\).

**Case 3: \(e>0\) and either \(h=0\), or \(q=3,\ h=1\).** Again a is a unit. We have \(v(Z)=4l-\epsilon-h\); when \(h=0\) this forces \(q\ne3\) and \(4C\equiv a^2\bmod q\), and this last congruence also holds in the exceptional 3-case. If \(e\ge2l\), no further estimate is needed. Otherwise set \(D_0=a^2-4C\). Since \(v(Z)\ge2e\), \(v(D_0)\ge e\). With \(E=-a+a(D_0+b^2)/(2C)\), we obtain
\[
 R_\pm\equiv\pm b+2D_0/a,\qquad S_\pm\equiv D_0\mp ab
       \pmod{q^{e+1}}.
\]
Some sign j has \(v(R_j)=v(S_j)=e\). Indeed if \(v(Z)>2e\), we have \(D_0\equiv\sigma ab\bmod q^{e+1}\), \(\sigma=\pm1\), by \((D_0+b^2)^2\equiv4Cb^2\bmod q^{2e+1}\). Take \(j=-\sigma\). Equality \(v(Z)=2e\) can only occur at \(q=3,\ h=1,\ e=2l-1\); there \(v(D_0)>e\), since otherwise the two nonzero square residues after division by \(3^{2e}\) would cancel. Either sign then suffices.

Thus \(v(T_j)=2e\), and the polynomial with \(T_j\) as denominator factor in (4) has valuation at least \(4l-\epsilon-3e+\min(2l,l+e,e)>0\). By (5), \(v(W)\ge6l-\epsilon-3e\). In either subcase \(4l\le 2v(W)/3+2e+\epsilon\); the possible \(h=1\) is the one lost factor 3 in the upper bound on D.

**Case 4:** \(q=3,\ e>0,\ h\ge2\). Put \(D_0=a^2-C\); then
\(E=-5a/2+a(D_0+b^2)/(2C)\).

* If \(e\ge2,\ h\ge2\), then \(v(Z)=2\) and \(h=4l-3\). Here \(R_i,S_i\) have valuation 1, \(T_i\) valuation 2. Hence the two endpoint valuations in (4) equal \(4l-2-e\) so \(e\ge4l-2\). The numerator difference in (6) has valuation at least \(e+2\): the \(M_i(1)\) have valuation 1 and agree modulo \(3^e\), while \(T_+-T_-\) has valuation at least \(e+1\) from the definition. Thus \(v(G)\ge4l-3=h\). Set \(h_2=h\). We have \(4l\le2e-h_2+1\).
* If \(e=1\), all \(R_i,S_i\) are divisible by 3, and \(S_i\equiv-aR_i\bmod9\), by the formula for E. At least one \(R_j\) has valuation 1 since \(R_+-R_-=2b\). Then \(v(T_j)=2\), and the corresponding polynomial with \(T_j\) below the line in (4) has valuation at least \(4l-3>0\). By (5), \(v(W)\ge6l-4\). Since \(v(Z)\ge2\), \(h\le4l-3\le2v(W)/3\), and \(4l\le2v(W)/3+2e+1\).

Multiplying these local bounds yields (3).

## Joining the real estimate

For any available real bound
\(\min(\alpha,\beta)\le K L^4/(a^2 b^2)\), (1), (3), and \(a^2\ge16N^2\) imply
\[
 G D_2\le\frac{255K}{64}\,W^{2/3}.
\]
As \(D_2\le G\), this gives \(D\le3\sqrt{255K/64}\,W\). Put \(z=|a|/\sqrt C\). Since \(a^2/\gcd(a^2,C)\) is divisible by \(2^{t+6}=64N\), it follows that
\[
 0<|1-z^{-2}|=\frac{D}{a^2/\gcd(a^2,C)}
 \le \frac{51}{1024}\sqrt{255K/64}
 < 0.100\sqrt K.
 \tag{7}
\]
The real bounds in **pointwise-T-four-real** with \(K=4/5\) first force \(|1-z^{-2}|<0.09\). In that band take the stronger bound \(K=0.04|1-z^{-2}|^2\) to contradict (7). Thus, subject to the companion bounds, the final all-quadratic T row is impossible when the odd-prime endpoint assumptions hold.
