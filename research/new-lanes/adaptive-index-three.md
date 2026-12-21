# Exact radical cutoff at index three for the 5 sequence

December 16, 2026. Candidate, no priority claim. This extends the quadratic obstruction method in the separate Proth note. All identities and the descent are given below. No analytic estimates or primality hypotheses are needed.

**Theorem.** For all \(m\ge1\) and \(N=24\cdot5^m+1\), there is a finite menu of rational functions in the real cube root of \(N-1\) (equivalently in \(T=((N-1)/24)^{1/3}\), allowing algebraic constants) producing three distinct positive denominators for \(4/N\). But even allowing arbitrary complex constants, **no** finite menu of rational functions in \(\sqrt{N}\) and \(\sqrt{N-1}\) works on all those inputs, even with the first denominator completely free. In fact each fixed rational triple in those two square roots succeeds at most finitely often along \(m=2j!\).

This is a statement about the specified finite rational-function model, not the difficulty of calculating a split by arbitrary algorithms. It is not restricted to prime values and has no implication of infinitely many prime outputs. The lower bound also holds at B=455; a separate construction there gives a fourth-root upper bound.

## 1. Cubic upper bound

For **every** positive integer \(T\equiv5\bmod20\), let \(N=24T^3+1\), and set
\[
 c=(3T+5)/20,\quad e=4T^2-6T+9,\quad b=ce-2 .
\]
These are positive integers. Since
\((3T+5)(4T^2-6T+9)=12T^3+2T^2-3T+45\),
we have \(40b-N=e\). A triple is
\[
 \boxed{(10b,\ 10cN,\ 5bcN)} .
\]
Indeed after multiplication by \(10bcN\) the required identity reads \(40bc=cN+b+2\), and \(b+2=ce\). The entries are strictly increasing: \(b=(N+e)/40<N,\ c\ge1,\ b>2\). At every \(3\mid m\), use \(T=5^{m/3}\equiv5\bmod20\).

For the other exponents a short list of rational functions of N alone suffices. For \(s\in\{7,11\}\) set \(K=(N+s)/4\). Three moves (with the corresponding divisibilities checked below) are:
* S for \(s\mid N\): \((K,H+1,H(H+1))\) with \(H=NK/s\).
* II for \(w\mid K^2,\ w\equiv-K\not\equiv0\bmod s\):
  \((K,N(K+w)/s,N(K+K^2/w)/s)\).
* I for \(w\mid K^2,\ 4w\equiv-1\bmod s\):
  \((K,N(K+Nw)/s,(NK+K^2/w)/s)\).

These follow directly from \(4/N-1/K=s/(NK)\); in I and II the last two entries P,Q satisfy
\((sP-NK)(sQ-NK)=(NK)^2\), with divisibility from \(N\equiv4K\bmod s\). Both exceed K since N>s; \(P/Q=Nw/K>1\) in I and \(P/Q=w/K\ne1\) in II. In S, \(H>K\).

* For \(m\equiv2,4,5\bmod6\) the residues of N modulo 7 are respectively \(6,0,3\). Use II at 7 with \(w=2\), S at 7, and II at 7 with \(w=1\), respectively. Here \(2\mid (N+7)/4\).
* The remaining exponents are \(m\equiv1\bmod6\). For \(m\equiv1,7,19\bmod30\), the residues of N modulo 11 are \(0,7,8\). Use S at 11, II at 11 with \(w=1\), and I at 11 with \(w=K/3\), respectively; the last works since \(3\mid K\) and \((N+11)/3\equiv-1\bmod11\).
* For \(m\equiv13\bmod30\), let \(V=(7N+1)/4\). If \(m\equiv13\bmod60\), \(5^{13}\equiv-2\) and \(5^{60}\equiv1\bmod41\) give \(N\equiv-6\bmod41\), hence \(q=41\mid V\). If \(m\equiv43\bmod60\), \(5^{43}\equiv8\) and \(5^{60}\equiv1\bmod13\) give \(N\equiv-2\bmod13\), hence \(q=13\mid V\). Put \(c=(q+1)/7\). Use \((NV,cV/q,cV)\): the last two terms have reciprocal sum \(7/V=4/N-1/(NV)\) and \(c<N,\ q>1\).
* For \(m\equiv25\bmod30\), one has \(5^5=6\cdot521-1\), so \(1563=3\cdot521\) divides \(N+23=24(5^m+1)\). Put \(b=(N+23)/1563\); here \(b>23\). Use \((391b,391N,17bN)\). Indeed \(4\cdot391b=N+b+23\) and the entries are distinct since \(23<b<N\).

Thus even restricting to the single infinite sequence \(24\cdot125^r+1\) for r≥1, the cubic row always suffices, yet the following obstruction holds on its subsequence \(r=2j!/3\) for j≥3.

## 2. General obstruction for positive quadratics

Let \(P(t)\in\mathbb Q[t]\) be quadratic with positive leading coefficient and **no real zero**. Let \(t_j\) be integers tending to \(+\infty\), with \(N_j=P(t_j)\) positive integers. Suppose that for every fixed positive modulus M, all sufficiently late \(N_j\) are **unit squares modulo M**. This means \(N_j\equiv u^2\bmod M\) for some u coprime to M, and u may vary with j and M. It suffices that at every fixed prime power this property holds eventually, by taking the largest of finitely many thresholds and using the Chinese remainder theorem. No simultaneous convergence to one common real or rational parameter is assumed.

Then no single triple of rational functions of t with arbitrary complex coefficients gives an Egyptian split of \(4/N_j\) in positive integers at infinitely many j. If in addition \(N_j\) is eventually nonsquare, the same is true allowing rational functions of t **and** \(\sqrt{P(t)}\). This asserts a finite-menu barrier, not a barrier to choosing fresh rational functions or an arbitrary algorithm.

### Application

For any fixed positive B divisible by 5, take \(P(t)=24t^2+1,\ t_j=B^{j!}\), so \(N_j=24B^{2j!}+1\). At any prime dividing B, \(t_j\) tends to 0 in the sense of eventual congruence modulo each fixed prime power, giving \(N_j\equiv1\). At every other prime \(t_j\) tends to 1 by Euler's theorem, giving \(N_j\equiv25\), a **unit** square since 5|B. This includes 2 whether or not 2|B.

Also \(N_j\) is not a square for large j. Otherwise \(z^2-1=24B^{2j!}\). For each odd prime dividing B, its whole power in \(B^{2j!}\) divides one of \(z-1,z+1\), since the gcd is 2. The same holds for 2 if needed: one of the two even neighbors has 2-adic valuation exactly 1, and the extra factor 24 supplies three powers of 2. Hence one can write \(B=B_1B_2\) with coprime positive \(B_1,B_2\) such that \(B_1^{2j!}\mid z-1,\ B_2^{2j!}\mid z+1\). Of the finitely many such splittings one factor must exceed \(\sqrt B\) strictly since \(B>1\). Thus one divisor eventually exceeds \(z+1\), impossible.

Now \(\sqrt{N_j-1}=\sqrt{24}\,t_j\), and the general result proves the desired square-root barrier at B=5. It does so **also at B=455** and every other base divisible by 5. At B=455 the separate three-case fourth-root solution is consistent with this; we do not need to decide the cubic question at that base here.

### Reduction to polynomials
Suppose a triple of the allowed functions works infinitely often. We may first replace arbitrary complex coefficients by algebraic ones. Expand each numerator and denominator in a basis of their coefficients' span over the algebraic numbers. At algebraic inputs where the ratio is an integer, each numerator component is that integer times its matching denominator component. Choose one nonzero denominator component along an infinite subsequence and repeat for the other two rational functions. Put all resulting coefficients in one finite Galois extension F of \(\mathbb Q\).

When the extra root is allowed, for all sufficiently large j, \(\sqrt{N_j}\notin F\). Otherwise pass to an infinite subsequence with the same signs under every automorphism; ratios of the roots then lie in \(\mathbb Q\). This is impossible since a prime to odd valuation in one fixed nonsquare \(N_j\) is absent from all sufficiently late terms. In either setting reduce each expression over \(F(t)\) to the form \(A(t)+B(t)\sqrt{P(t)}\). This reduction is valid: P has simple roots and is not a rational-function square, and any specialization poles discard only finitely many inputs. Therefore B vanishes at all successful late inputs, hence identically. Every Galois conjugate of A has the same values at infinitely many rational \(t_j\), so \(A\in\mathbb Q(t)\). Its proper part after polynomial division tends to zero while the polynomial part has bounded fractional denominator; integrality at infinitely many \(t_j\) implies the proper part is identically zero.

We now have rational polynomials \(X_1,X_2,X_3\), positive integral on the chosen subsequence and satisfying the reciprocal identity identically. Each is positive on the entire real line. If any had a real zero, approach the largest real zero of all three from above, where all are positive. Each must be at least \(P(t)/4\), which is bounded below by a positive constant, impossible.

## 3. Elementary polynomial normalization

Mark a denominator precisely when P divides it in \(\mathbb Q[t]\). At least one is marked by clearing the reciprocal equation and using irreducibility. Any unmarked denominator is coprime to \(N_j\) on every sufficiently late input by a polynomial Bézout identity and eventual absence of fixed prime divisors. Marked denominators divided by P are integral at these inputs: their coefficient denominators are fixed and coprime to \(N_j\). Not all are marked, since otherwise 4 would be a sum of three reciprocals of positive integers.

On the inputs write the triple, after permutation, as either \((P C,G a,G b)\) or \((C,P G a,P G b)\), where \(G\) is the gcd of the stripped pair, \(\gcd(a,b)=1\), and \(a\le b\) after taking a subsequence. All parameters become polynomials on a further subsequence. Indeed the gcd G is a fixed rational multiple of the value of the monic polynomial gcd H on a subsequence: polynomial Bézout identities after clearing denominators give \(D H/G\) and \(D G/H\) integral for one fixed positive integer D, so the possible ratios are finite. All subsequent exact quotient formulas are polynomials by the proper-part argument above.

In the first case \((4C-1)G ab=P C(a+b)\), so \(P\mid4C-1\) at the inputs by coprimality. In the second \((4C-P)G ab=C(a+b)\). Write e for \((4C-1)/P\) or \(4C-P\), respectively. Then \(eG ab=C(a+b)\), hence \(ab\mid C\). Set \(C=abd\). Since \(\gcd(e,d)=1\) (in case II use \(\gcd(C,P)=1\)), put \(G=cd\). The two polynomial cases, with a,b,c,d,e all positive integers along our subsequence, are
\[
 \begin{array}{ll}
 {\rm I:}&4abd=Pe+1,\quad a+b=ce,\quad f=4acd-P,\quad fb=Pa+c,\quad fe=4a^2d+1;\\
 {\rm II:}&4abd=P+e,\quad a+b=ce.
 \end{array}
\]
All a,b,c,d are positive on the entire real line by the product expressions and positivity of the denominators. So is \(e=(a+b)/c\), and in I also \(f=(Pa+c)/b\). Every one has even degree.

If all parameters are polynomials in P, **both cases are impossible**. Clear their fixed coefficient denominators by M. For a late successful j one may choose arbitrarily large odd s with \(s^2\equiv N_j\bmod M\): use the unit-square hypothesis, imposing odd parity as well. At \(P=s^2\) the identities then give positive integer parameters. In I, \(e\equiv3\bmod4\) and the Jacobi symbol \((d/e)=1\): for every odd prime \(r\mid d\), one has \((e/r)=(-1/r)\), hence \((r/e)=1\) by reciprocity, and if \(2\mid d\) then \(e\equiv7\bmod8\). But \(e\mid4a^2d+1\) forces \((d/e)=-1\). In II put \(q=4acd-1\equiv3\bmod4\). Then \(qb=s^2 c+a\). Similarly \((ac/q)=1\) since \(q\equiv-1\bmod4ac\), whereas \((sc)^2\equiv-ac\bmod q\) forces \((ac/q)=-1\).

In II, \(e\le a+b\le2ab\) on the inputs implies \(\deg(abd)=2\). Thus either d is quadratic with a,b,c,e constant, or b is quadratic with a,d constant, \(\deg a\le\deg b\) being automatic. In the latter case one of c,e is constant, so b is affine in P by \(4abd=P+e,\ ce=a+b\). These possibilities give only polynomials in P.

In I there is a short direct obstruction whenever d is constant. In fact for **any** integral normalized Type I solution at an actual input N which is a unit square modulo \(8d\), one has
\[
 f=4acd-N>0,\qquad fe=4a^2d+1.
\]
Thus \(f\equiv3\bmod4\) and \((d/f)=-1\) in Jacobi symbols. But for every odd prime \(r\mid d\) one has \(f\equiv-N\bmod r\), giving \((f/r)=(-1/r)\), hence \((r/f)=1\) by quadratic reciprocity. If \(2\mid d\), then \(f\equiv-1\bmod8\), hence \((2/f)=1\). Multiplying with all prime multiplicities gives the contradiction \((d/f)=1\). Since d is fixed, our **same actual successful input** may be taken late enough to satisfy every required congruence simultaneously, even at primes shared by other parameters. No specialization at a zero or assertion about the sign of \(f(0)\) is needed.

In I, \(P=(4abd-1)c/(a+b)\) gives \(\deg(acd)=2\). If d is not constant then d is quadratic and a,c constant. Since \(fb=Pa+c\) and each factor is positive over the entire real line, either f or b is constant. Thus f,b and then \(d=(f+P)/(4ac)\) and \(e=(a+b)/c\) are polynomials in P, the case already excluded. This completes the proof.

The normalized Type I observation also gives a pointwise obstruction worth keeping separate from the finite-menu statement: at any prime \(p\equiv1\bmod8\), every Type I solution in this notation has \((d/p)=-1\). Indeed \((r/f)=(p/r)=(r/p)\) for odd \(r\mid d\), with \(p\nmid d\) by \(4abd=pe+1\); the 2-parts give +1. In particular d cannot be smaller than the least prime quadratic nonresidue at p.

## 4. Supporting computations

For instance \(m=3,\ T=5\) gives \(N=3001\) and \((770,30010,1155385)\). At \(m=324\), \(N=24\cdot5^{324}+1\) is a 228-digit prime in class 361 mod 840. The final two modular checks below imply that the order of 2 modulo any prime divisor of N contains the whole factor \(5^{324}>\sqrt N\), proving primality. These computations check the formulas, not the impossibility argument, which is symbolic.

```python
from math import gcd
def cubic(T):
    assert T>0 and T%20==5
    N=24*T**3+1
    c=(3*T+5)//20; e=4*T*T-6*T+9; b=c*e-2
    assert 40*b==N+e and b>2
    return (10*b,10*c*N,5*b*c*N)
def split(m):
    N=24*5**m+1
    if m%3==0:return cubic(5**(m//3))
    if m%6!=1:
        K=(N+7)//4; s=7
        w={2:2,4:0,5:1}[m%6]
    elif m%30 in {1,7,19}:
        K=(N+11)//4; s=11
        if m%30==19:
            w=K//3
            assert K%3==0 and (4*w+1)%11==0
            return (K,N*(K+N*w)//s,(N*K+K*K//w)//s)
        w={1:0,7:1}[m%30]
    elif m%30==13:
        q={13:41,43:13}[m%60]
        V=(7*N+1)//4; c=(q+1)//7
        assert V%q==0
        return (N*V,c*V//q,c*V)
    else:
        assert m%30==25 and (N+23)%1563==0
        b=(N+23)//1563
        return (391*b,391*N,17*b*N)
    if w==0:
        assert N%s==0
        H=N*K//s
        return (K,H+1,H*(H+1))
    assert K*K%w==0 and (K+w)%s==0
    return (K,N*(K+w)//s,N*(K+K*K//w)//s)
for m in range(1,2001):
    N=24*5**m+1
    x,y,z=split(m)
    assert min(x,y,z)>0 and len({x,y,z})==3
    assert 4*x*y*z==N*(x*y+x*z+y*z)
for i in range(1000):
    T=5+20*i; N=24*T**3+1
    x,y,z=cubic(T)
    assert 0<x<y<z and 4*x*y*z==N*(x*y+x*z+y*z)
N=24*5**324+1
assert len(str(N))==228 and N%840==361 and 5**648>N
assert pow(2,N-1,N)==1 and gcd(pow(2,(N-1)//5,N)-1,N)==1
print("All 3000 identities and the order certificate passed.")
```
