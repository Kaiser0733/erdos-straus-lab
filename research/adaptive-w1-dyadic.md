# Dyadic lifting in the w=1 family: beyond \(10^{446175429069529468108800}\)

16 December 2026. **Finite congruence proof candidate.** This is an improvement to the two-corner reduction in **adaptive-w1-two.md**, not a solution of the unrestricted two-exponent family. No priority claim. No unproved prime assumptions enter the proof. All estimates are for the displayed family, not for arbitrary integers or arbitrary primes.

## Statement

Let \(u,v\) be nonnegative integers. Every
\[
                    N=1+5\cdot2^u3^v
\]
has a decomposition \(4/N=1/x+1/y+1/z\) into three distinct positive unit fractions, except possibly in these two regions:

1. **Both** \(u,\ v-1\) are **positive** multiples of
\[
 P_{15}=218243025\cdot 2^{67}=32206985824377564128555827200 .
\]
2. **Both** \(u-4,\ v\) are **positive** multiples of
\[
 P_{80}=264188925\cdot 2^{51}=594900572092705957478400 .
\]

Neither region is asserted to contain a counterexample. In fact many inputs there are also known to have splits. As immediate consequences:

* All \(0\le u,v\le P_{80}\) are covered, including the boundaries: region 2 already requires \(u\ge P_{80}+4\).
* A failure would have \(N\ge1+80\cdot6^{P_{80}}\), since the alternative lower bound \(1+15\cdot6^{P_{15}}\) is even larger. As \(6^4>10^3\), this covers every member of this family up to and including \(10^{446175429069529468108800}\).
* On the exponent grid, the potentially uncovered fraction has upper density at most \(P_{15}^{-2}+P_{80}^{-2}<3\cdot10^{-48}\). This is not a probability model or a prime-density bound.

The argument never forms these huge N's. The companion **adaptive-w1-dyadic-code.md** is plain Python 3.9+ (no dependencies, keep assertions enabled); running it replays the additional lifts from the earlier two-corner theorem.

## Prerequisites and boundary strips

Use the established reduction in **adaptive-w1-refined.md** and its checker followed by the single extra identity in **adaptive-w1-two.md**. Thus it suffices to handle the cases
\[
           N=1+W X,\quad X=2^a3^b,\quad 55440\mid a,b
\]
where \(W=15,\ (a,b)=(u,v-1)\) or \(W=80,\ (a,b)=(u-4,v)\). These are nonnegative offsets: a negative offset cannot occur in either specified residue class.

We use two earlier lemmas, with proofs or checkers in **adaptive-proth15.md** and **adaptive-torsion79.md**. When \(a,b\) are not both zero, let \(g=\gcd(a,b),\ Z=2^{a/g}3^{b/g}\).

* At 15, if \(a>0\), then Z is even. Since \(15\mid g\), it suffices that \(Z\not\equiv\pm1\bmod7\), equivalently \(a/g-b/g\not\equiv0\bmod3\), using \(2\equiv3^2\bmod7\) and \(\mathrm{ord}_7(3)=6\).
* At 80, \(30\mid g\), and it suffices that \(Z\not\equiv\pm1\bmod79\), equivalently \(4a/g+b/g\not\equiv0\bmod39\), using \(2\equiv3^4\bmod79\) and \(\mathrm{ord}_{79}(3)=78\). The lemma allows odd bases too.

Hence the case \(W=15,\ b=0,\ a>0\) uses \(Z=2\). For \(W=15,\ a=0\) the integer N is even, so the elementary even formula applies: for \(h=N/2\), take \(h,h+1,h(h+1)\). For \(W=80\), if exactly one offset is zero then \(Z=2\) or 3, and if both are zero then \(N=81\) is a multiple of 3. Thus only positive a and b remain, both at least 55,440. The order-79 lemma's 38-class check is a separate prerequisite; the present code is not a replacement for it.

## Ordinary period steps

Suppose all but \(P\mid a,b\) have been covered. To replace P by \(J=mP\), the function `lift` takes all pairs
\[
            (a,b)\equiv(Pi,Pj)\pmod J,\quad 0\le i,j<m,
\]
except \((i,j)=(0,0)\). Its first shortcut, `gate`, is exactly the two Z tests above. It divides both representatives and J by the common power of \(q=3\) or 13, and uses a nonzero linear form modulo q only if the reduced period is still divisible by q. In that case the true remaining gcd is a q-unit, so nonvanishing survives division by it.

For all other pairs let U be the least common multiple of the prime powers \(r^e\le100000,\ r\ge7\) prime, at which both \(2^J,3^J\) equal 1. Set
\[
 M=5^{1+v_5(J)}U,\qquad H=2^{14}3^8,\qquad L=5 H M.
\]
Both \(2^J,3^J\) equal 1 modulo M, verified directly. In particular \(X\equiv2^{Pi}3^{Pj}\bmod M\). Also \(H\mid X\) since a,b are both positive multiples of 55,440. A common residue of N modulo L is
\[
 n=1+\left(W H (H^{-1}\bmod M)\,2^{Pi}3^{Pj}\bmod L\right).
\]
Indeed \(H(H^{-1}\bmod M)2^{Pi}3^{Pj}\) agrees with X modulo HM by coprimality; multiplying by W supplies the **additional factor of 5**. This last factor is not presumed available for X itself.

Now apply the scale, D, K1, K2, J2 rules of **adaptive-smooth235.md**, with the compressed divisor-residue proof of **adaptive-w1-refined.md**. For clarity: a common prime divisor of n and L permits scaling, and its seed is checked by exact cross-multiplication. Direct shifts s divide L. For other shifts let \(H'=(N+s)/4\) or \((sN+1)/4\), \(F=\gcd(H',L/4)\); n suffices to compute F. Try \(t=d(H'/F)^e\) with \(d\mid F^2,\ e=0,1,2\). When \(H'\bmod s\) is known it is a unit and the residue set of d is tested directly. For an unknown residue of \((N+s)/4\), only \(4d\equiv-1\bmod s\) with \(e=0\), or \(d\equiv-F\bmod s\) with \(e=1\), is used. In the latter case factor \(H'/F\) out of both numerator sums, as in the four-slice note; its invertibility is **not** assumed. Repeated denominators, if any, are handled by that note's elementary replacement for \(N\ge26\).

All children but \((0,0)\) pass these checks at each ordinary step.

## The dyadic step: harvest divisors without factoring X+1

Suppose \(P\mid a,b\), with \(P\) divisible by 6 at 15 or by 78 at 80. Write \(a=P A,\ b=P B\). To pass from P to \(2P\) it suffices to cover the three nonzero pairs \((A,B)\bmod2\).

For each such pair \((i,j)\) the checker constructs an integer \(q>1\) with \(q\equiv1\bmod8\), verifying
\[
 2^{2P}\equiv3^{2P}\equiv1,\qquad
 2^{Pi}3^{Pj}\equiv-1\pmod q .
\]
It suffices to verify these identities separately at the pairwise coprime factors in the returned tuple, then multiply. Therefore \(q\mid X+1\). There is **no primality assumption on q or the factors**. How they were found is irrelevant to the proof; the search takes factors \(1+2^{k+c}m\) with \(2^k\parallel P,\ m\mid P/2^k\) and \(1\le c\le5\), and builds products by residue. The final checks use the actual P.

**At 15:** \(X\equiv1\bmod7,\ X\equiv0\bmod8\), so \(N\equiv2\bmod7,\ N\equiv1\bmod8\). Require \(q\equiv5\) or \(6\bmod7\). Set
\[
 d=q\quad(q\equiv5),\qquad d=(X+1)/q\quad(q\equiv6).
\]
Then \(d\equiv1\bmod8,\ d\equiv5\bmod7\). Thus \(f=15d\mid N+14\) and \(f\equiv-N\bmod56\). Set \(r=(N+14)/f,\ s=(N+f)/56\); the triple
\[
                         (Nrs,\ 14s,\ 14rs)
\]
is integral and has reciprocal sum \(4/N\) by \((56s-N)r=N+14\). Also \(q>1,\ q<X+1\) since \(X+1\equiv2\bmod7\); hence \(r>1\) and the three entries are distinct.

**At 80:** \(X\equiv1\bmod79\), hence \(K=(N+79)/4=20(X+1)\equiv40\bmod79\). The code accepts precisely the following residues of q:
\[
 15,29,30,37,39,47,58,59,60,63,69,71,74,75,77,78 \pmod{79}.
\]
The list is derived afresh by trying
\[
 t=d q^i ((X+1)/q)^j,\qquad d\mid400,\quad i,j\in\{0,1,2\}.
\]
Thus \(t\mid K^2\), with no coprimality needed between q and its complement. Its residue is \(d q^i (2/q)^j\bmod79\). Accept if \(4t\equiv-1\) or \(t\equiv-40\bmod79\), giving respectively rule K1 or K2 at shift 79. Their denominators are integral, positive and distinct by §1 of the torsion-79 note.

## Exact induction order

Start **each row** at \(P=55440\). A positive entry multiplies P by the displayed factor using ordinary steps. A negative entry \(-k\) means use the dyadic step until \(2^k\parallel P\).

| W | entries, in order | resulting P |
|---|---|---|
|15|3, 13, 5, 17, 19, −67|\(218243025\cdot 2^{67}\)|
|80|2, 3, 13, 17, 2, −24, 5, 23, −51|\(264188925\cdot 2^{51}\)|

The negative entries cover 63 doublings in the first row and \(18+27=45\) in the second. All 324 resulting nonzero parity classes have exact modular witnesses. These and the ordinary steps complete the deduction from the two-corner reduction. Further successful doublings require new witnesses; there is no infinite induction claim.