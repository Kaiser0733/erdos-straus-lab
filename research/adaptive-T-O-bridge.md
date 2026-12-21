# Why unrestricted fixed denominator triples reduce to T or O

16 December 2026. A standalone normalization lemma and a conditional application to the fourth-root experiment. This is a restriction on fixed formulas, not on arbitrary methods of finding a split for a single integer.

## Hypotheses

Let \(P\in\mathbb Z[T]\) be nonconstant and irreducible over \(\mathbb Q\). Let \(Y_j\) be positive integers tending to infinity with \(n_j=P(Y_j)>1\). Assume every fixed nonzero integer is coprime to \(n_j\) for all sufficiently large j. Suppose some finite menu of triples of rational functions in \(Y_j\) produces, for infinitely many j, three positive integers \(D_1,D_2,D_3\) with
\[
                         \frac4{n_j}=\frac1{D_1}+\frac1{D_2}+\frac1{D_3}.
\]
No denominator is prescribed, and distinctness is not needed. A menu from which the three functions can be chosen separately is included. Complex coefficients are allowed.

**Conclusion.** On an infinite subsequence, after one fixed permutation, one of the following parameterizations holds with **fixed rational-coefficient polynomials** in \(Y_j\), all displayed parameters having positive integer values:
\[
\begin{array}{c|c|c}
 &\text{identities}&\text{three denominators}\\ \hline
 T& Fb=PC+A,\quad 4ACm=P+F&(PbCm,\ ACm,\ Abm)\\
 O& CE=A+D,\quad 4ADm=P+E&(mAD,\ PmCA,\ PmCD).
\end{array}
\]
Conversely, direct multiplication gives the desired reciprocal identity in either row. Nothing asserts that arbitrary triples on arbitrary inputs are uniformly parameterized this way.

## Proof

Pass to a fixed successful choice on an infinite subsequence. A complex rational function taking rational values at infinitely many integer points is rational over \(\mathbb Q\): write the numerator and denominator by expanding their combined coefficient list in a basis of its finite-dimensional rational span. At each such input every rational numerator component equals the given rational value times its corresponding denominator component. Choosing one nonzero denominator component gives equality of rational functions on infinitely many points, hence identically. Any rational-coefficient rational function taking integer values on this sequence is polynomial: its polynomial part has a bounded common fractional denominator and the proper part tends to zero. These observations apply again to derived parameters.

The cross-multiplied identity is polynomial. Irreducibility implies \(P\mid D_i\) polynomially for at least one i. If \(P\mid D_i\), then \(D_i/P\) takes positive **integer** values eventually on the successful subsequence: its fixed coefficient denominator is eventually coprime to \(n_j\), while \(n_j(D_i/P)(Y_j)\) is integral. If instead \(P\nmid D_i\), a Bézout identity with cleared denominators gives fixed integer-coefficient polynomials U,V and a nonzero integer k with \(UD_i+VP=k\), so the evaluated \(D_i\) is eventually coprime to \(n_j\). All three cannot contain P, since dividing each by it would express 4 as a sum of three reciprocals of positive integers.

We also need a gcd normalization at integer inputs. For two rational polynomials R,S taking positive integer values along the subsequence, let H be their monic polynomial gcd. Choose a positive integer L so \(I=LH,\ U=LR/H,\ V=LS/H\) are integer polynomials. Then I is eventually positive. Since U,V are coprime over \(\mathbb Q[T]\), their evaluated gcd divides a fixed nonzero integer by Bézout. Pass to an infinite subsequence on which this gcd is the same integer k. Now
\[
                \gcd(R(Y_j),S(Y_j))=\frac{k I(Y_j)}{L^2}.
\]
Indeed the gcd of \(L^2R,L^2S\) at those points is \(I\gcd(U,V)\). Thus the evaluated gcd, not just the polynomial gcd, comes from a fixed polynomial on this subsequence.

**One P.** Write the denominators as \(Pa,gx,gy\), with \(g\) the evaluated gcd of the last two and \(\gcd(x,y)=1\). All of \(a,g,x,y\) are fixed polynomials by the preceding steps. In the following divisibilities we work at successful integer inputs, suppressing evaluation. The identity gives
\[
                    4agxy=gxy+Pa(x+y).
\]
As \(xy\) is coprime to \(P(x+y)\) (here this denotes the product of the value P and the sum), \(xy\mid a\). Set \(m=a/(xy)\); then \(4mgxy=g+Pm(x+y)\), so \(m\mid g\). Write \(A=g/m,\ C=x,\ b=y\). We obtain \(4Am bC=A+P(b+C)\). Now \(F=4ACm-P\) is integral and \(Fb=A+PC>0\). All derived rational functions are integer-valued on the subsequence, hence polynomial. This is T.

**Two P's.** Write the denominators as \(a,Pgx,Pgy\), with \(g\) the evaluated gcd after removing P from the last two, and \(\gcd(x,y)=1\). Now
\[
                    4agxy=Pgxy+a(x+y).
\]
Thus \(xy\mid a\). Put \(m=a/(xy)\); then \(4mgxy=Pg+m(x+y)\). Here \(m\) is coprime to P, since a is. It follows that \(m\mid g\). Write \(C=g/m,\ A=x,\ D=y\); then \(4mCAD=PC+A+D\). Hence \(E=4mAD-P\) is integral with \(CE=A+D>0\). Again all derived parameters are polynomial. This is O.

## Application and precise status

For any fixed even B and positive d, take
\[
 n_j=1+15B^{j!},\quad Y_j=B^{j!/d},\quad P(T)=1+15T^d
\]
for sufficiently large j. The reciprocal polynomial \(T^d+15\) is Eisenstein at 3. Each fixed prime dividing B eventually sees \(n_j\equiv1\); every other prime is odd and eventually sees \(n_j\equiv16\). Thus the hypotheses hold.

In particular, **if the companion fourth-root exclusions are accepted**, then for \(B=2^v,\ v\ge1,\ d=4\), no finite menu of rational denominator functions in \(B^{j!/4}\) succeeds infinitely often, even with the three denominators free. The inputs include the independently solved case \(1+15\cdot 2^{j!}\): the point is the failure of fixed formulas in a specified root, not failure of arithmetic splits. The normalization lemma does not itself verify any of the fourth-root case exclusions.

Dependencies for that conditional conclusion:
- **adaptive-O-four** for O;
- **pointwise-T-four-reduction**, **adaptive-T-four-constant** and **pointwise-T-four-quartic** with its checker for the other T cases;
- **pointwise-T-local-sign**, **adaptive-T-four-frontier** with its checker, **adaptive-T-four-denominators** and **pointwise-T-four-real** for the last T case.

The denominator package currently assumes odd-prime endpoint integrality at 1, automatic here when B is a power of 2. In particular its use for \(3\mid B\) needs a separate argument.

## Conditional algebraic extension

Using also the geometric proposition in **adaptive-siegel** gives the same obstruction for any finite menu of nonzero algebraic equations in the input and a denominator whose positive denominator degrees of irreducible factors over \(\mathbb C\) **divide 4**. Indeed after \(n=1+15X\), \(X=B^{j!}\), each chosen denominator on an infinite successful subsequence becomes a polynomial in \(X^{1/e}\) with \(e=1,2\) or 4. All are therefore polynomials in \(Y=X^{1/4}\). The cited geometric step uses Siegel's theorem and is not needed for rational functions already given in Y.

If an independent third-root exclusion is also available at the same B, then the algebraic obstruction extends to degrees **at most 4**, including menus mixing degree 3 with degrees 2 and 4. To see this, take \(Z=X^{1/12}\); the three reciprocals sum identically to \(4/(1+15Z^{12})\) over \(\mathbb C(Z)\). The cubic-root terms belong to \(\mathbb C(Z^4)\), and the fourth-root terms to \(\mathbb C(Z^3)\). Their intersection is \(\mathbb C(Z^{12})\), since the two groups of rotations together generate the order-12 group. If both kinds occur, at least one kind occurs exactly once. That single term belongs to the intersection by subtracting the other terms from the target, so all three terms then belong to the other field. This reduces to just one of the pure cases. Without the cubic exclusion, “degrees dividing 4” must not be replaced by “degrees at most 4.”
