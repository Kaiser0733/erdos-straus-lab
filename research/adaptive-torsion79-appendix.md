# Fixed-shift obstruction beyond 79

16 December 2026. Optional appendix to the torsion-79 proof; unrefereed. This strengthens the **restricted** menu obstruction. It is not an obstruction to algorithms, dynamically chosen roots, or to arbitrary choices of the first denominator.

Let \(B=27468\) and \(N_j=1+80B^{j!}\). Fix **any** \(s>0\) with \(s\equiv3\pmod4,\ (s,B)=1\), and any nonnegative integer \(\ell\). Require a split to contain the denominator
\[
 X_j=(N_j+sN_j^\ell)/4 .
\]
Then no finite menu of rational functions with arbitrary complex coefficients in bounded roots of \(B^{j!}\) supplies the remaining denominators infinitely often. This includes **both** \(K_s=(N+s)/4\) and \(NJ_s=N(Ns+1)/4\), as well as any finite list of such shifts. The conclusion for arbitrary finite menus of algebraic equations in N follows conditional on the separate geometric reduction. In contrast, the adaptive construction really supplies \(K_{79}\) at every \(j\ge5\).

### Reduction to two polynomial factors

Take a common multiple h of the fixed root indices and \(T_j=B^{j!/h}\), eventually integral. As in §7 of the torsion-79 note, pass to a subsequence with common choices and use interpolation and polynomial division to obtain rational polynomials y,z taking the required positive integer values. Put \(P=1+80T^h\), so \(P(0)=1,\ P(1)=81\). Define
\[
 C=\begin{cases}
 (P+s)/4,&\ell=0,\\
 (1+sP^{\ell-1})/4,&\ell\ge1.
 \end{cases}
\]
This is an integer polynomial, since \(P\equiv1\pmod4\) coefficientwise. Set \(X=C\) for \(\ell=0\) and \(X=PC\) otherwise. Now
\[
 4/P-1/X=A/F,\qquad
 (A,F)=
 \begin{cases}
 (s,PC),&\ell=0,1,\\
 (sP^{\ell-2},C),&\ell\ge2 .
 \end{cases}
\]
Consequently \(D=Ay-F\) and \(E=Az-F\) satisfy \(DE=F^2\) identically and are positive integers on the chosen subsequence. Both D and E are positive at 1: F has no real zero on \([1,\infty)\), so neither factor can change sign there.

When \(F=PC\), P is irreducible by reversing to \(T^h+80\) and applying Eisenstein at 5; it is coprime to C. In either case Gauss's lemma gives
\[
 D=\lambda P^i H,\qquad
 \lambda>0\ \text{rational},\quad
 H\in\mathbb Z[T]\ \text{primitive, dividing }C^2 ,
\]
where i is zero for \(F=C\), and otherwise in \(\{0,1,2\}\). Choose H with positive leading coefficient. In particular H is positive at 1.

### The two-endpoint support calculation

Every prime q occurring in the numerator or denominator of \(\lambda H(1)\) divides \(C(0)C(1)\). Indeed, suppose q does not divide that product. Then \(H(0),H(1)\) are q-units. On the subsequence \(T_j\) eventually equals 0 modulo q if \(q\mid B\), or 1 otherwise. Thus \(C(T_j),H(T_j)\) are units, and so is \(P(T_j)\), because \(3\mid B\). Both \(D(T_j),E(T_j)\) are integers of product \(F(T_j)^2\), a unit. Hence \(\lambda\) is a q-unit, establishing the assertion.

For any odd prime q dividing \(C(0)C(1)\), s is minus a nonzero square modulo q: the possibilities are \(-1,-81\), or \(-1/81^{\ell-1}\) in the case where the reciprocal exists. In the \(-81\) case q cannot be 3 since \(3\nmid s\). Hence \(q\nmid s\) and, by quadratic reciprocity for Jacobi symbols,
\[
 (q/s)=(-1/q)(s/q)=1,
\]
since \(s\equiv3\pmod4\). The prime 2 gives no difficulty: for \(s\equiv7\pmod8\), \((2/s)=1\); for \(s\equiv3\pmod8\), both \(C(0),C(1)\) are odd. Thus every numerator or denominator prime of \(\lambda H(1)\) is a unit of Jacobi symbol +1 modulo s. Since \(P(1)=81\) is also a unit square, \(D(1)\) has Jacobi symbol +1 modulo s (a rational unit is reduced by inverting its denominator).

Finally \(T_j\equiv1\) eventually modulo every fixed power of s because \((s,B)=1\). The polynomial evaluations \(D(T_j)\) agree with \(D(1)\) modulo s for all large j; alternatively use the displayed primitive factorization, where \(\lambda\) has denominator coprime to s. But \(D(T_j)\equiv-F(T_j)\equiv-F(1)\pmod s\), and \(F(1)\) is a unit square modulo s, respectively \(81^2/4,\ 81/4,\ 1/4\) for \(\ell=0,1,\ge2\). This gives Jacobi symbol \((-1/s)=-1\), a contradiction.

The coprimality of s with the base is used in the last step. This argument alone does not handle shifts sharing a prime with B, and does not rule out a triple all of whose denominators lie outside the displayed forms.