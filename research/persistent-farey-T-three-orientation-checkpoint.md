# Remaining global rows: orientation checks and limits

16 December 2026. Unresolved. This note records two exact checks and a failed shortcut for the exceptional all-quadratic T rows at \(n\ge1\). No Egyptian-fraction or rational-template claim.

## Uniform endpoint arithmetic at 3

Use the previous local classification, \(l=k+\rho=3n+1\), and orient with \(\beta\) the large positive Gauss-order factor at 3. In \(g=\alpha+\beta\), the constant \(g(0)+1\) has order at least \(3k-1\) from the integral endpoint 0; the linear coefficient has order \(l\), and the quadratic coefficient has order \(k\). Therefore for \(G=N g(1),\ W=G+N/16\),
\[
 G\equiv-N\bmod 3^{\min(k,l)},\qquad v_3(W)=1\qquad(n\ge1).
\]
There is no claim of exact order of \(G+N\) in the tied case \(k=l\). At endpoint 1, \(r_2\) has order \(n\), \(s_2\) has order \(2n\), so \(\beta(1)\) has order \(3k-1\). In \(\gamma(1)\), the term \(15/\mu\) of the leading coefficient uniquely gives order \(2-3k\): the relative orders in the linear coefficient are \(n\) and \(l+k-1\), while the constant coefficient is integral at 3. Accordingly in the scaled endpoint integers
\[
 J=3^{3k-2},\quad F=8f,\quad F'=8j/J,\quad\gamma=8NS/J
\]
one has \(v_3(S)=v_3(j)=0,\ v_3(f+2)=1\). These sharpen the \(n=0\) inequalities but do not bound \(n\).

## The q-adic orientation does not immediately imply real orientation

When \(C>a^2\), the real cusp estimates make one endpoint factor much smaller; which factor is small is governed by the sign of \(ab\) relative to the ordering where \(\beta\) has large order at 3. For the \(e=0\) row that ordering gives \(b/a\equiv-1\bmod3\) from \(E/R_1\equiv1\) and the more highly divisible \(R_2\). In the \(e=1\) row it gives \(b/(3a)\equiv1\bmod3\). These do not determine the real sign.

A tempting shortcut would make \([ab,-1]_q=+1\) at all odd \(q\ne3\) merely from endpoint integrality, then use reciprocity. It fails already at \(q=7\): take \(a=7,\ b=1,\ C=2\), and choose the 7-adic fourth root \(L\equiv1\) of \(15(a^2-C)Z/C\equiv1\bmod7\). The reconstruction has \(E\equiv0,\ R_\pm\equiv\pm1,\ S_\pm\equiv1\bmod7\), so \(T_\pm\) are units and \(\alpha,\beta,\gamma\) are integral coefficientwise at 7. However \(v_7(ab)=1\), hence \([ab,-1]_7=-1\). This is a genuinely local example, not a global counterexample to any more refined product-sign relation.

## Exact denominator of the heavy cusp factor

In the real orientation \(z<1,\ R_2<0,\ F_2>0\), put \(x=S_2/R_2^2\), \(\epsilon=1-2x\). Positive discriminant margin for the monic quadratic means \(1/4<x<1/2\), so \(0<\epsilon<1/2\). Rewriting the individual Laurent/root identity gives
\[
 15R_2^4-4p^4=15 \epsilon[(4+\epsilon)R_2^4+4h|R_2|^3].
\]
Thus a rapidly vanishing denominator for the heavy factor means that the unscaled rational \(r_2=R_2/p\) approaches \((4/15)^{1/4}\) in absolute value, from above. A lower bound based on the rational denominator of \(r_2\) is clear but too weak by itself; a sharper global denominator estimate or a way to link the real ordering with the 3-adic one remains needed.
