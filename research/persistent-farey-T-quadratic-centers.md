# Three positive quadratics cannot have a zero linear term in the T row

16 December 2026. Exact partial exclusion within the adjacent all-quadratic fourth-root T row. This is a rational-coefficient identity obstruction, independent of the quartic-b local-sign proof or any finite search; it does not exhaust the all-quadratic row.

Let \(P(T)=1+15T^4\). Suppose \(U,W,V\) are rational quadratics with positive leading and constant coefficients and
\[
                        U W V=P(U+W)+1 .
\]
This is the all-quadratic T row with \(U=C/A,\ W=b/A,\ V=4A^2m\) when \(A\) is a fixed positive rational constant. In an integer-valued T entry the positivity hypotheses hold by the largest-real-zero argument. No condition on the base is needed for the rational-coefficient obstruction below.

Write
\[
 U=a(T^2+sT+b),\quad W=c(T^2+tT+d),\quad V=e(T^2+rT+f),
 \qquad \lambda=\frac{a}{a+c},\quad \mu=\frac{c}{a+c}.
\]
Here \(a,b,c,d,e,f>0\), \(\lambda+\mu=1\). Coefficients at degrees 6, 5, 4, 3, 2, 1, and 0, respectively, give
\[
\begin{aligned}
 eac&=15(a+c),\\
 r&=-\mu s-\lambda t,\\
 f&=\mu(s^2-b)+\lambda(t^2-d),\\
 0&=(\lambda d-\mu b)(s-t)+f(s+t)+str,\\
 \frac1{15}&=bd+bf+df+stf+srd+trb,\\
 \frac{\lambda s+\mu t}{15}&=sdf+tbf+rbd,\\
 \frac{\lambda b+\mu d+1/(a+c)}{15}&=bdf.
\end{aligned}
\]
These equalities imply the conclusions below.

1. **No quadratic can have zero linear coefficient.** If \(s=0\), then \(t\ne0\), else \(f=-\mu b-\lambda d<0\). The cubic equation gives \(f=\lambda d-\mu b\). Using \(r=-\lambda t\), the linear equation becomes \(\mu t/15=-t\mu b^2\), impossible. Similarly \(t\ne0\). If \(r=0\), the cubic and linear equations give \(sd+tb=-f(s+t)\) and \((\lambda s+\mu t)/15=f(sd+tb)\). Since \(r=0\) implies \(\lambda s+\mu t=s+t\), we obtain \((f^2+1/15)(s+t)=0\). Thus \(t=-s\ne0,\ \lambda=\mu=1/2,\ b=d\). Then \(f=s^2-b\) and the quadratic equation gives \(b^2+bf-f^2=1/15\). Equivalently \((2b+f)^2-5f^2=4/15\), impossible since the nonzero norm on the left always has even valuation at 3. To see it directly, divide its two squared entries by the appropriate power of 3 to make them integral at 3 with at least one unit; their difference with coefficient 5 is a unit because 5 is nonsquare modulo 3.
2. **The two sibling quadratics \(U,W\) cannot share a center.** Sharing the real vertex coordinate is \(s=t\); the preceding conclusion gives \(s\ne0\). Then \(r=-s\), and the cubic equation gives \(f=s^2/2\). The linear equation divided by \(s\) gives \(f(b+d)-bd=1/15\), whereas the quadratic equation simplifies to \(bd-f(b+d)+2f^2=1/15\). Adding produces \(f^2=1/15\), impossible over the rationals.

3. **The two sibling quadratics cannot have opposite centers either.** Suppose \(t=-s\ne0\), let \(k=\lambda-\mu\), then \(r=ks\ne0\). Put \(Q=b+d-s^2\) and \(L=s(d-b)\), the quadratic and linear coefficients of the monic product of \(U,W\). The cubic equation gives \(L=-rQ\); the quadratic and linear identities read \(bd+rL+fQ=1/15\) and \(rbd+fL=r/15\). Eliminating \(bd\) gives \((r^2-2f)Q=0\). Moreover \(b=s^2/2+\lambda Q,\ d=s^2/2+\mu Q,\ f=s^2/2-2\lambda\mu Q\). If \(Q=0\), the quadratic identity gives \(s^4/4=1/15\), impossible. Otherwise \(r^2=2f\) forces \(Q=s^2\), and the quadratic identity gives \((4-3k^2)s^4/4=1/15\). Thus \((2s^2)^2-3(ks^2)^2=4/15\), impossible by odd valuation at 5, since 3 is nonsquare modulo 5.

In particular the fourth-root all-quadratic row requires \(s,t,r\ne0\) and \(s\ne\pm t\); it is **not** settled here. The normal form and equalities above are reusable for investigating the remaining row.
