# A moving-root construction at shift 79, and a 402-digit prime

16 December 2026. Candidate results. No priority claim, no assumption of infinitely many prime outputs, no claim to solve the general Erdős–Straus problem. The positive theorems and primality certificate are elementary. The optional extension about algebraic menus, explicitly separated below, depends on a different, unrefereed note.

**Highlights.**

1. For every \(u\ge1\), \(N=1+80\cdot27468^u\equiv1\pmod{840}\) has three distinct positive unit denominators. At **every multiple of 5** we prescribe the first denominator \(K=(N+79)/4\).
2. At \(u=90\) the result is a **402-digit prime**. A complete factorization of \(N-1\) and one modular witness prove primality. The other denominators are reconstructed exactly by the companion checker, not printed in full.
3. For **all** positive \(B\not\equiv0,1,-1\pmod{79}\), **all** \(u>0\) divisible by 30 have a split at the same prescribed shift, now for \(N=1+80B^u\). The finite verification uses 38 residue classes, not a numerical range of N.
4. A construction with a variable shift below explains why this method goes beyond 79. A final limitation concerns only menus that must include the displayed K.

## 1. The two divisor rules

For \(N\equiv1\pmod4,\ 3\le s<N,\ s\equiv3\pmod4\), set \(K=(N+s)/4\). Choose \(t\mid K^2\) with \(t>0,\ (t,s)=1\). The following are triples of denominators:

\[
\begin{array}{ll}
 {\rm I}:\quad 4t\equiv-1\pmod s
 & \left(K,\frac{N(K+Nt)}s,\frac{NK+K^2/t}s\right),\\[3pt]
 {\rm II}:\quad t\equiv-K\pmod s
 & \left(K,\frac{N(K+t)}s,\frac{N(K+K^2/t)}s\right).
\end{array}
\]
Indeed \(N\equiv4K\pmod s\), so both final denominators y,z are integers. In either case \((sy-NK)(sz-NK)=(NK)^2\), hence \(1/y+1/z=s/(NK)=4/N-1/K\). Both exceed K since \(N>s\). In I \(y/z=Nt/K>1\); in II \(y/z=t/K\ne1\), since \(t=K\) would give \(2t\equiv0\pmod s\).

## 2. A three-cycle, without a prime hypothesis on the shift

Let \(a,Y\) be positive integers, \(s=4a-1\), and suppose \(s\mid Y^2+Y+1\). For any positive odd multiple m of 5 let
\[
 N=1+4aY^m,\quad K=a(Y^m+1),\quad
 t=a(Y+1)(Y^4-Y^3+Y^2-Y+1)^2 .
\]
Then \(t\mid K^2\) since \((Y+1)\Phi_{10}(Y)=Y^5+1\mid Y^m+1\). Modulo s, \(Y^3=1,\ Y+1=-Y^2,\ \Phi_{10}(Y)=Y^2\); hence \(t\equiv-a\) and \(4t\equiv-1\). Rule I gives the split.

In particular, for prime \(s=4a-1\) and B of multiplicative order h modulo s divisible by 3, every positive u divisible by \(5h/3\) is covered. Choose \(m=5\cdot3^{v_3(u)-v_3(h)+1}\), where \(v_p(v)\) is the exponent of p in v. Now \(m\mid u\), and \(Y=B^{u/m}\) has order 3 by \(h/\gcd(h,u/m)=3\). Thus \(Y^2+Y+1\equiv0\pmod s\).

## 3. The all-exponent family

Write \(B=27468=2^2\cdot3^2\cdot7\cdot109\). Since \(840\mid80B\) the whole family lies in the stated class. One has \(B\equiv55\pmod{79}\) of order 3. Thus if \(5\mid u\), use §2 with \(a=20,\ m=5\cdot3^{v_3(u)}\), \(Y=B^{u/m}\).

Odd u also have \(2113\mid B+1\mid B^u+1\); here \(s=79,\ K=20(B^u+1),\ t=2113\) give rule I. For \(u\equiv2\pmod4\), \(425\mid B^2+1\mid B^u+1\), so \(t=425000\mid(20\cdot425)^2\mid K^2\) also gives I at 79.

All remaining u are handled by this table; K always means \((N+s)/4\) at the row's shift.

|u mod 20|s|F dividing K|t|Rule|
|---:|---:|---:|---:|:---:|
|4|431|1446|\(482K/3\)|I|
|8|75|131|131|I|
|12|51|341|341|II|
|16|335|1209|47151|I|

For each row the checker verifies \(F\mid K,\ (t,s)=1\), the indicated residue condition, and \(t\mid K^2\). For all four rows the checks for the least representative r suffice: \(80B^r(B^{20}-1)\) is divisible by \(4F\) in every row and by \(4Fs\) in rows 4 and 12. Multiplication by \(B^{20j}\) therefore propagates the relevant N congruence to every exponent \(r+20j\). For r=4, \(3,482\mid F\); for the three constant t rows, \(t\mid F^2\).

## 4. An exact prime witness

Let \(p=1+80\cdot27468^{90}\). Then
\[
 p-1=2^{184}3^{180}5\cdot7^{90}109^{90}.
\]
All five displayed primes are checked by elementary division. Integer modular powering gives
\[
 59^{p-1}\equiv1\pmod p,\qquad
 \gcd(59^{(p-1)/q}-1,p)=1\quad(q=2,3,5,7,109).
\]
For any prime divisor r of p, the order of 59 modulo r divides \(p-1\) and divides none of \((p-1)/q\). Because the displayed factorization is complete, this order must be \(p-1\). It divides \(r-1\), forcing \(r=p\). **This** is the only primality claim about large integers in the note.

The moving index in §2 is \(m=45,\ Y=27468^2\equiv23\pmod{79}\). In contrast, the fixed index 15 gives \(27468^6\equiv1\); it misses the three-cycle. The verified triple from §2 and I has denominator lengths \(401,883,801\) digits. Factoring \(p-1\) proves primality; it is not required to construct the split.

## 5. The 38-row extension

Suppose \(B\not\equiv0,\pm1\pmod{79},\ u>0,\ 30\mid u\). Set
\[
 m=5\cdot3^{v_3(u)}13^{v_{13}(u)},\qquad e=u/m,\qquad Y=B^e .
\]
Then e is even and coprime to 39. The multiplicative order of B divides 78 but is not 1 or 2; therefore \(Y^{39}\equiv1\) yet \(Y\not\equiv1\pmod{79}\). There are 38 such residues. Also m is an odd multiple of 15, so
\[
 (Y+1)\Phi_6(Y)\Phi_{10}(Y)\Phi_{30}(Y)=Y^{15}+1\mid Y^m+1 .
\]
Here \(\Phi_6=T^2-T+1,\ \Phi_{10}=T^4-T^3+T^2-T+1\), and
\(\Phi_{30}=T^8+T^7-T^5-T^4-T^3+T+1\); the product is checked by multiplication.

For each of the 38 residues the companion checker tries the 1215 possible products
\[
 t=2^i5^j(Y+1)^c\Phi_6(Y)^d\Phi_{10}(Y)^f\Phi_{30}(Y)^g,\qquad
 0\le i\le4,\quad 0\le j,c,d,f,g\le2.
\]
All divide \((20(Y^{15}+1))^2\), hence \(K^2\). At least one in each row satisfies \(4t\equiv-1\pmod{79}\). This is a finite statement about polynomials modulo 79, verified independently of the actual exponent size. Rule I finishes the proof.

## 6. General cyclotomic-transfer principle

A larger family can be shown without a residue search. Suppose \(s=4a-1\) is prime and r is an odd prime dividing \(s-1\) with \(\operatorname{ord}_r(2)=2L\) even. Suppose either L is even or \(\gcd(L,s-1)=1\). There is an explicit **odd** M depending only on \(s,r\), with \(r\nmid M\), such that **for every B of order h modulo s with \(r\mid h\), all positive multiples u of \(Mh/r\)** have rule I splits for \(N=1+4aB^u\) at the prescribed shift s. The resulting M need not be small or optimal.

To construct M, work modulo s with Y of order r. Write \(x=1+Y\) and \(R_i=(1+Y^i)/x\) for i a unit modulo r. All are units since r is odd. Using \(2^L\equiv-1\pmod r\) and the geometric product,
\[
 \prod_{j=0}^{L-1}(1+Y^{2^j})=
 \frac{Y^{2^L}-1}{Y-1}=-Y^{-1}.
\]
Also \(R_{-1}=Y^{-1}\), whence
\[
 \gamma:=R_{-1}^{\,r-1}\prod_{j=0}^{L-1}R_{2^j}=-x^{-L}.
\]
If L is even, let \(D=(s-1)/2\), b=0. If L is odd, let D be the least positive inverse of L modulo \(s-1\), b=1. In both cases D is odd, \(LD\equiv b\pmod{s-1}\), and \(x^b\gamma^D=-1\).

Expand \(\gamma^D\) into a finite list of ratios \(R_i\), allowing repetitions and dropping the trivial \(R_1\). Choose for each occurrence an odd positive integer \(k>1\) congruent to i modulo r and congruent to 1 modulo every previously chosen k. These choices exist by the Chinese remainder theorem and are all coprime to r. Let M be their product. For any odd multiple m of M, every
\[
 D_k(Y)=(Y^k+1)/(Y+1)
\]
is an integer polynomial evaluating to \(R_i\bmod s\). The product of the \(D_k\) divides \((Y^m+1)/(Y+1)\) in \(\mathbb Z[Y]\): its factors are exactly the \(\Phi_{2d}(Y)\) with \(1<d\mid k\) in each block, with no repeated indices because the chosen k are pairwise coprime. Thus \(t=a(Y+1)^b\prod D_k(Y)\mid K\) and \(t\equiv-a\bmod s\). Apply I.

To finish, take \(m=M r^{v_r(u)-v_r(h)+1}\), a divisor of u since \(Mh/r\mid u\) and \(r\nmid M\). Then \(Y=B^{u/m}\) has order r, as required. For r=3 the much shorter §2 uses \(M=5\) by allowing the same factor twice in a divisor of \(K^2\).

## 7. Optional: a restricted formula obstruction at the same shift

Let \(N_j=1+80\cdot27468^{j!}\) for \(j\ge5\), always covered by §2. We now **require one denominator to be** \(K_j=(N_j+79)/4\). No fixed finite menu of rational functions of bounded roots of \(27468^{j!}\) can supply the other two denominators infinitely often. The restriction to this K matters. Neither unrestricted splits nor algorithms with a changing root index are excluded.

Indeed take h a common multiple of the fixed root indices and \(T_j=27468^{j!/h}\). On some infinite subsequence the remaining denominators y,z would be given by fixed rational functions of T. Their integer values force rational coefficients by interpolation of a reduced quotient; the proper parts after division tend to zero, so the bounded fractional denominators of their polynomial parts force both functions to be polynomials over \(\mathbb Q\). Put
\[
 P=1+80T^h,\quad K=20(T^h+1),\quad
 D=79y-PK,\quad E=79z-PK.
\]
Then \(DE=(PK)^2\) identically, since this holds infinitely often. Both D,E are positive on the input subsequence. The reciprocal polynomial \(T^h+80\) of P is Eisenstein at 5; P is therefore irreducible and coprime to \(T^h+1\). By factoring over \(\mathbb Q[T]\),
\[
 D=\lambda P^i H,\qquad E=(400/\lambda)P^{2-i}J,\qquad HJ=(T^h+1)^2,
\]
where \(i\in\{0,1,2\},\ \lambda>0\) is rational and H,J are monic products of cyclotomics, with \(H(0)=J(0)=1,\ H(1),J(1)\in\{1,2,4\}\).

At every prime dividing 27468, \(T_j\) is eventually 0 modulo that prime; at every other fixed prime it is eventually 1 since \(j!/h\) is eventually a multiple of its totient. Thus H,J,P at those inputs are eventually units at each fixed prime: \(P(1)=81\) and \(2,3\mid27468\). Since D,E are integers there, both \(\lambda\) and \(400/\lambda\) are integers. Modulo 79, where \(T_j\) tends to 1, the value of D is a nonzero square: \(P(1)\equiv2,\ H(1)\in\{1,2,4\}\), and the only primes in \(\lambda\) are 2 and 5, both squares (\(3^4\equiv2,\ 20^2\equiv5\)). But \(D\equiv-PK\equiv-1\pmod{79}\), impossible since \(79\equiv3\pmod4\).

The same conclusion for an arbitrary finite menu of **algebraic equations** in N for the remaining denominators follows conditional on the geometric reduction in the separate Siegel note, applied to \(X=27468^{j!}\) after the affine substitution \(N=1+80X\). Neither this extension nor any formula obstruction is used in the prime proof or in §§1–6.