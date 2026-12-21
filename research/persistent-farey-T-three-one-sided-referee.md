# Independent review of the one-sided all-index exclusion

16 December 2026. **No gap found**, conditional on the preceding exceptional classification, mixed endpoint/away bounds, resultant controls, and real lemmas. This is only the formula-class region \(M_Y=1,\ \beta(1)\ge1\). It does not rule out \(\beta(1)<1\) or \(M_Y>1\).

I independently reran the primary Python checker with the supplied factor hints passed as data. It validates their products and recursively checks primality certificates. An element whose order is \(p-1\) forces \(\varphi(p)=p-1\), so the indicated order tests are an exact certificate, not Miller–Rabin or a probable-prime assumption. The replay gives:
\[
2{,}039{,}160\text{ mesh tuples}\to697\text{ arithmetic rows}
\to6\text{ endpoints}\to3\text{ after cusp}
\to4{,}524\text{ final pairs}\to0\text{ residual}.
\]
At the last stage 4,259 pairs have negative middle coefficient and nonnegative discriminant; none has square discriminant. Independently regenerated the normalized \(H_2/225\) and \(H_3/50625\) in SymPy: both match the checker exactly.

## Gate audit

* Since \(\alpha\equiv-1,\beta\equiv0\bmod81\), \(F\alpha=1+16\beta\) gives \(8f\equiv-1\) and \(f\ge10\). Thus \(\alpha/\beta\le17/80\), \(20j\le11J\), and \(20AX\le51J\). The two strict real bounds give only \(\tau\in\{4,8,\dots,184\}\), and \(\tau\le40\) when \(z<1\). Confirmed the 157+51 log V bound from the elementary circular-average/irrational-limit argument; no two-logarithm dependency is needed in the checker.
* The mesh permits every prescribed prime exponent, including the separate contributions accounted for by \(b_*\), and may overcount them harmlessly. \(v_2(X)=v_2(\tau)-2\) follows from \(v_2(\gamma(0))=t+2\). Denominator A is the reduced prime-to-6 denominator, so gcd tests are valid.
* The t-period table uses the full group of units modulo \(3^{10}\); the short periods are exact, and for larger m its residue class has at most one \(4\le t<10000\). Every m up to the computed valuation is tested. The conservative t bound follows from the real upper bound, \(A<2^{234}\tau^{54}, X\ge M^3/5\), and \(n<424\). The additional \(G\), endpoint parity, 5-shortcut, and \(\beta\ge1\) filters are necessary conditions, not heuristics.
* The endpoint loops either enumerate \(j\mid(NA+16X)/24\), or enumerate the entire interval of positive U permitted by \(AXU=j+2J\). The two asserted endpoint identities follow algebraically from the checked j,Y,U,G equations; they do not assume unknown properties of the hints. At the final six rows M=1 and squarefree G make H=1 and D a pure power of 3. The residual three rows have \(C>a^2\); the loop over \(a\) and divisors \(T_0\mid a^2\) with \(64N\mid T_0\) contains every actual surface pair. Integer \(x=b^2>0\) would force the discriminant to be a nonnegative integer square, so rejecting all squares is exhaustive.

## Why a real lower bound on \(\beta(1)\) cannot be automatic

This useful separate calculation is **real only**. Both endpoint values \(\alpha(1),\beta(1)\) can tend to zero for real-positive quadratic identities. In the normalized surface fix \(z=3/2\) and let \(y\) approach \(y_0=1+\sqrt{11}/2\) from above. At the boundary,
\[
 h=3\sqrt{11}/8,\quad \xi_1=(5+\sqrt{11})/4,\quad \xi_2=(1-\sqrt{11})/4,
 \quad R_1,R_2>0,\quad F_1=(115+40\sqrt{11})/64>0>F_2=(19-8\sqrt{11})/64,
\]
and both \(|\xi_i-h|<2\). These strict positivity and sign conditions persist for nearby \(y>y_0\). The surface picks \(p^4=(15/16)(z^2-1)[(z^2+y^2-4)^2-4y^2]>0\), tending to zero. Reconstruction makes \(\alpha(1)\) and \(\beta(1)\) both \(p^4\) times bounded positive factors, since the normalized \(\mathcal H_i\) stay nonzero. This gives no rational or integer template, but shows why \(\beta(1)\ge1\) needs arithmetic for any extension.
