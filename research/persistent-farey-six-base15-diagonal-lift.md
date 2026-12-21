# Exact diagonal lifts for \(1+15\cdot6^t\)

16 December 2026. **Positive family theorem with a residual period, not all exponents.** Using the earlier checked w=1 projective corner reduction as input, \(N=1+15\cdot6^t\) has three distinct positive unit fractions summing to \(4/N\) for every nonnegative integer t except possibly positive multiples of
\[
                      145568097675\cdot2^714 .
\]
No counterexample is asserted in this residue. In particular the initial covered range expands enormously beyond the earlier projective period, without forming the enormous denominators.

## Starting range and diagonal specialization

Write \(N=1+5\cdot2^t3^{t+1}\). The two-corner result in **adaptive-w1-projective.md** leaves either \(u,v-1\) both positive multiples of \(6329047725\cdot2^{148}\), or \(u-4,v\) both positive multiples of \(5019589575\cdot2^{150}\). In the second corner \(u-4=t-4,\ v=t+1\) differ by 5, so that corner is impossible for this family. Thus the input residual period is \(P_0=(29\cdot218243025)2^{148}\). No claim from this diagonal proof applies to arbitrary independent a,b.

## A simpler dyadic lift on the diagonal

Suppose a remaining t is a multiple of P and consider \(t/P\) odd. Let \(X=6^t,\ N=1+15X\). For any integer \(q>1\) satisfying \(6^P\equiv-1\bmod q\), we have \(q\mid X+1\). It suffices to prove this at pairwise coprime factors of q. The verifier checks their exact powers; the factors need not be prime. Unlike the full two-offset argument, it needs no separate sign from a power of 2 or 3.

If additionally \(q\equiv1\bmod8\) and \(q\equiv5\) or \(6\bmod7\), set \(d=q\) in the first case and \(d=(X+1)/q\) in the second. Since \(t\) is even, \(X+1\equiv2\bmod7,\ X+1\equiv1\bmod8\), and in either case \(d\equiv5\bmod7,\ d\equiv1\bmod8,\ 0<d<X+1\). Put \(f=15d\), so \(f\mid N+14\) and \(f\equiv-N\bmod56\). Then
\[
 b=(N+14)/f,\quad c=(N+f)/56,\qquad (Nbc,\ 14c,\ 14bc)
\]
is the required triple, because \((56c-N)b=N+14\). It is positive with \(b>1\) and \(N>14\), so the denominators are distinct. This eliminates the whole odd quotient class and doubles the remaining period.

The companion uses 566 such lifts, from powers \(k=148\) through \(k=713\) inclusive. At each step \(P\) has \(v_2(P)=k\). The rows give factors of the form \(1+m2^{k+c}\) with explicit positive integers m,c; they are only witnesses, and the search method is not a proof dependency.

## Insert one odd lift at 23

After the \(k=256\) step, every remaining t is divisible by \(6329047725\cdot2^{257}\). At the weaker base \(P'=(29\cdot218243025)2^{256}\), the companion separately covers **all 22 nonzero** residues \(t\equiv P'j\bmod23P'\), proving the further odd factor 23. It uses the exact scale, K1, K2, and J2 gates of **adaptive-smooth235.md**. The rows for j=1 and j=8 require shifts 831 and 1895 respectively, beyond the earlier diagonal shift list. This odd lift is checked independently from the search.

For transparency: each nonscale row fixes a shift s, a divisor \(F\mid H\), \(d\mid F^2\), and an index \(e\in\{0,1,2\}\), where \(H=(N+s)/4\) for K or \(H=(Ns+1)/4\) for J. Choose \(w=d(H/F)^e\mid H^2\). K1 requires \(4w\equiv-1\), K2 and J2 require \(w\equiv-H\) modulo s. In a K2 row with \(e=1,d\equiv-F\), factor \(H/F\) out of both numerator sums instead of assuming it invertible. The gate computations are the displayed reciprocal identities in the cited note; K1's two final terms cannot coincide as that would require \(Nw=K<N\), and K2's equality would require \(w=K\), contrary to its congruence or to \(d\ne F\) in the special case. The two J2 terms are unequal since \(H\) is a unit and \(s\) odd, and are both below \(NH\) because \(H+H^2<sNH\). All K terms after the first are above K. Thus no repeated-denominator assumption is needed here.

The verifier proves all needed N congruences by checking stabilization on the 2/3-free part of the modulus, and vanishing of \(6^t\) on its 2 and 3 parts. For a scale row it verifies the seed triple by exact cross multiplication. After the odd lift, the later dyadic rows use the new odd part \(145568097675\).

## Replay and exact limit

Run the companion standard-library Python script with assertions enabled. It uses only the printed certificate rows, exact modular powers, congruences and gcd checks; it never assumes a searched q prime. The proof establishes the displayed period as a necessary condition for an exception. It does not continue the dyadic induction beyond its last verified row or claim that the new period is sharp.
