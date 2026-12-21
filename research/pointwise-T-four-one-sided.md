# Entire one-sided fourth-root T region excluded, including all exceptional indices

16 December 2026. **A restriction on a formula class only.** In the exceptional 3-adic all-quadratic T case for \(B=2^u3^v,\ u,v>0\), there is no solution with both
\[
                         M_Y=1,\qquad \beta(1)\ge1. \tag{A}
\]
Here \(\beta\) is the factor selected by the 3-adic pole reduction, not a free choice of the larger or smaller real value. The integer \(M_Y\) of **pointwise-T-four-mixed.md** collects those primes \(q\ne2,3\) with \(2v_q(L)>v_q(b)\) where \(\beta\), rather than \(\alpha\), has positive Gauss valuation, with exponent \(2v_q(L)-v_q(b)\). In particular \(M_Y=1\) when L is a power of 3. This does **not** settle what happens when \(\beta(1)<1\) or \(M_Y>1\).

Use **pointwise-T-four-at-three-zero.md** to dispose of \(n=0\), and consider \(n\ge1\). We need the integer-coordinate and local-valuation lemmas of **pointwise-T-four-mixed.md**, the polynomial controls in **pointwise-T-four-escape.md**, and an upper limit on n. We use estimate (5) of **adaptive-T-four-escape.md**, the elementary replacement for the two-logarithm step.

## 1. A very short real list

Abbreviate \(\alpha=\alpha(1),\ \beta=\beta(1),\ A=A_*\), with A **the reduced prime-to-6 denominator**, not the template parameter. Let \(M=M_X,\ N=2^t,\ Q=3^k,\ J=Q^3/9\). Use
\[
 \alpha=\frac{X}{NA},\quad \beta=\frac{3JY}{NA},\quad
 F(1)=8f,\quad F'(1)=8j/J,\quad\gamma(1)=8NA^2U/J
\]
with positive integer \(X,Y,f,j,U\), and
\[
 X+3JY=GA,\quad 3XYU=2(G+N/16),\quad
 AXU=j+2J,\quad 24jY=NA+16X.                         \tag{1}
\]
These follow from the mixed note and \(F'=\gamma\alpha-16,\ F'\beta=1+16\alpha\). We have \(\gcd(A,X)=\gcd(A,Y)=1\), since the reduced denominators coincide away from 2 and 3.

Put \(m=\min(k,3n+1)\). By the 3-adic table \(m\ge4,\ \alpha\equiv-1,\ \beta\equiv0\bmod3^m\). Thus \(8f+1\equiv0\bmod81\), so \(f\ge10\). Consequently
\[
 \frac{\alpha}{\beta}=\frac{16+1/\beta}{8f}\le17/80,\quad
 20j\le11J,\quad 20 AX\le51J.
\]
Now \(\tau=\alpha\gamma(0)\in4\mathbb Z_{>0}\) by the mixed note. In the real region \(z<1\), that note gives
\[
 \tau<2\alpha\gamma(1)=2(16+(16\alpha+1)/\beta)\le40.8 ,
\]
hence \(\tau\le40\). For \(z>1\), use the same proof as (4) there, retaining the dependence on \(\alpha/\beta\):
\[
 \tau<13+13\alpha/\beta+169/\beta\le1261/80+169/\beta\le184.7625 .
\]
Thus **only 46 values**, \(4,8,\ldots,184\), can occur. For all values above 40 only the \(e\ge2\) branch of the 3-adic table can occur, since the signs of \(a^2-C\) are known there.

## 2. Arithmetic candidate generation

For each \(\tau\), §1 of the escape note gives
\[
 M\mid\big((\tau+30)((\tau+30)^2+900)\big)^2,\quad (M,6)=1,\quad
 X=(M^3/P_5)x,\quad 4P_5 b_* x\mid \tau,\quad P_5=\gcd(5,M).
\]
Here \(x\) is a positive 3-unit, \(v_2(x)=v_2(\tau)-2\), since \(v_2(\gamma(0))=t+2\). Also \(b_*\) is prime to \(6M\). These are exactly the loops generating M, X and \(b_*\).

By §2 of the escape note, the part of A not accounted for by a divisor of \(b_*\) is supported on primes \(q>5\) with these possibilities:

* exponent at most \(\max(v_q(\tau),v_q(H_1(\tau)))\);
* when \(q\equiv1\bmod4\), even exponent at most \(2\max(v_q(H_2(\tau)),v_q(H_3(\tau)))\).

Here \(H_i\) are the three resultant polynomials of that note. The \(q\equiv1\bmod4\) restriction is from **adaptive-T-four-away.md**. At 5 there is no extra contribution. The checker uses the polynomials \(H_1,H_2/225,H_3/50625\), immaterial at primes \(q>5\).

For each tuple, \(X+2^t A\equiv0\bmod3^m\). Solve this by lifting the single residue of t modulo \(2\cdot3^{m-1}\). Indeed 2 has order 2 modulo 3, and \(v_3(4^{3^j}-1)=1+j\) by cubing, so each lift tests three children and succeeds at exactly one. We use \(t\ge4\). For the table's \(e=0,1\) rows, \(m=3n+1\) and \(k=6n+2,6n+1\) respectively. In the remaining row \(m=k=2n+2\).

To justify stopping the lifts, the elementary estimate gives \(n<157+51\log184<424\) since \(V_*=\tau\le184\). The coarse real bound and \(L^4/b^2=Q^2 M^2/(H^2 b_*^2)\) of the mixed note imply
\[
 \frac{X}{NA}<\frac{4Q^2M^2}{5 a^2 H^2b_*^2},\qquad
 20NX H^2 b_*^2 < Q^2 M^2 A .                       \tag{2}
\]
Here \(|a|\ge4N\) and \(\alpha<\beta\). Since \(X\ge M^3/5,\ k\le6n+2,\ A<2^{234}\tau^{54}\), this gives \(t<10\,000\) (even \(8692\) suffices). The checker tabulates all \(2\cdot3^9\) exponents in one period starting at 4 modulo \(3^{10}\), instead of lifting them one digit at a time, and asserts all results are distinct. For \(4\le m<10\) it reduces the resulting exponent modulo the shorter period and uses (2). For \(m\ge10\) there is at most one possible t, since the period already exceeds 10,000. It checks every m up to the exact valuation \(v_3(X+2^t A)\) for that t. When \(t>4\), G is odd and \(3XYU=2(G+N/16)\) requires \(v_2(X)\le1\).

One useful shortcut concerns 5. If \(5\nmid\tau\), then \(5\mid H\) and \(125\mid G\). Indeed, if \(5\nmid L\), the away proof gives \(v_5(\gamma(0))\ge2v_5(b)+1\) and \(v_5(A)\le v_5(b)\). If \(5\mid M\) we have \(5\mid\tau\) by the displayed divisibility in this section. Otherwise \(5\mid L\) with \(v_5(b)\ge2v_5(L)\), and the only possible row is case 2 of the ordinary local denominator proof, so \(5\mid H\) and \(v_5(G)\ge4v_5(L)-1\).

## 3. Endpoints and the final surface

Compute \(T=(NA+16X)/24\). By (1), it is the positive integer \(jY\). Enumerate its divisors j or, if shorter, \(2J<AXU\le51J/20\), setting \(j=AXU-2J\). The program checks the equations, divisibilities, parity, and applicable real inequalities. Six rows survive. In every one \(M=1\) and G is squarefree. This forces \(H=1\), since any prime of H has exponent at least \(4l-\epsilon\ge3\) in G. Also \(D=3^{v_3(D)}\): every other prime divisor of D divides L and must enter either M or H.

Write \(D=3^h\), with h from the table. We have
\[
 \Delta=|1-C/a^2|\le D/(64N).
\]
If this upper bound is less than 0.09, the cusp inequality applied to \(\alpha=X/(NA)\) requires
\[
 Q^2 NA D^2 >25 b_*^2 X\,16 N^2(64 N)^2.
\]
Three rows fail here. The remaining three all have \(n=1,\ e=0,\ k=8,\ D=59049\) and \(C>a^2\). The only \((b_*,A,N)\) are \((1,7,2048),(5,5,16),(5,7,2048)\), with \(X=1\).

By (2) the checker only needs
\[
  0<|a|\le\sqrt{\frac{4Q^2 NA}{5 X b_*^2}},\quad
  4N\mid a,\quad 3\nmid a.
\]
Enumerate \(T_0=a^2/\gcd(a^2,C)\) by all divisors of \(a^2\) divisible by \(64N\), using \(C=a^2+(a^2/T_0)D\). With \(x=b^2\), the surface equation and \(L^4/b^2=Q^2/b_*^2\) require
\[
 15(C-a^2)b_*^2\big(x^2+(2a^2-12C)x+(a^2-4C)^2\big)
    +C Q^2x=0.
\]
A positive integer x requires a negative middle coefficient and a nonnegative square discriminant. None of the possible pairs passes both requirements.

## 4. Replay

Use Python 3.9 or newer without optimization flags. Run from a folder containing both files with the specified paths, for example:

~~~sh
python3 2026-12-16-pointwise-verify_T_four_one_sided.py \
  2026-12-16-pointwise-T_four_one_sided_factors.txt
~~~

The checker uses only the Python standard library; a run takes on the order of tens of seconds here. It checks every factorization used. For large integers, the data file gives **untrusted hints** computed by factoring and searching for primitive elements. Each requested factorization is checked by multiplication and primality of all factors. Each primality certificate above \(10^8\) is verified recursively: it gives an element of order exactly \(p-1\) modulo p, by full factorization of \(p-1\) and the power tests at its prime divisors. The unit group has that many elements only if p is prime. Small inputs use direct trial division. Thus no probable-prime result, floating-point test, or external factorization library needs to be trusted.

The replay totals are:

| stage | number |
|---|---:|
| mesh tuples (not necessarily distinct) | 2,039,160 |
| arithmetic rows before endpoint division | 697 |
| surviving endpoints | 6 |
| excluded by cusp | 3 |
| final integer pairs checked | 4,524 |
| negative middle coefficient and nonnegative discriminant | 4,259 |
| survivors | 0 |

This is an exhaustive check of necessary conditions in region (A), not an assertion that any intermediate candidate produces a valid identity.
