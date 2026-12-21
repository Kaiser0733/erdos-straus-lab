# The profinite hit set is open dense but small in measure

16 Dec 2026. Addendum to **pointwise-profinite-powers**, using its notation. No priority claim. This supplies a constructive side of the same phenomenon.

For a fixed odd prime q let \(\mathcal U_q\) denote the q-adic units nonsquare modulo q, and let \(\mathcal H_q\) consist of the \(u\in\mathcal U_q\) giving a polynomial hit at \(\xi(u)\). Think of base-q digit sequences, beginning with their least significant digit. A cylinder fixes an initial digit string. Measure means uniform digits, giving each length-k cylinder weight \(q^{-k}\).

**Claim.** For every odd q the hit set is relatively open and dense in \(\mathcal U_q\). Nevertheless,
\[
       \mu(\mathcal H_q)
       \ \le\ \frac{f_{\rm I}(q)+f_{\rm II}(q)}q
                     +O(q^{-4/5+o(1)})
       \ =\ O(q^{-2/5+o(1)}).
\]
In particular the complementary set within the nonsquares is closed with empty relative interior, yet has measure \((q-1)/(2q)-O(q^{-2/5+o(1)})\). These are **digit-space measures**, not densities of primes or counts of numerical failures.

Openness follows because a fixed hit only imposes finitely many congruences. The measure bound is the same cylinder sum proved in §4 of the companion note, without multiplying by q to count first digits.

**Constructive density.** Prescribe any nonsquare prefix \(a\bmod q^k,\ k\ge1\). Choose a sufficiently large prime
\[
                            s\equiv3\bmod4,\qquad s\equiv-a\bmod q^k
\]
by Dirichlet. Put \(h=(s+1)/4\ge k,\ e=2h-1\); \(q\nmid h\) because \(a\not\equiv1\bmod q\). Quadratic reciprocity gives \((q/s)=(-s/q)=-1\). Thus \(q^e\equiv-1\bmod s\).

Every lift with \(u\equiv-s\bmod q^h\) is hit. Indeed impose
\[
                 N\equiv1\bmod4h,\qquad N\equiv-s\bmod q^h .
\]
Then \(K=(N+s)/4\) is divisible by \(h q^h\). Taking \(t=h q^{2h-1}\) gives \(t\mid K^2\) and \(4t\equiv-1\bmod s\). Consequently
\[
                    K,\qquad N(K+Nt)/s,\qquad (NK+K^2/t)/s
\]
are the desired polynomial denominators on a progression through \(\xi(u)\), allowing a further harmless refinement by \(N\equiv1\bmod s\). This last condition is compatible with both others: s is prime and coprime to \(4h q\). The residue \(u\) has the originally prescribed first k digits. In row II of the companion criterion the corresponding parameters are \(A=B=1,\ C=(q^e+1)/s,\ D=h\).

**Adaptive prime sequence using only q as a nonsquare in the specified modulus.** For an unhit lift u, apply the construction to its first j digits, obtaining \(s_j,h_j\). For fixed L coprime to q choose strictly increasing primes \(p_j>2s_j\) satisfying
\[
 p_j\equiv -s_j\bmod q^{h_j},\qquad
 p_j\equiv1\bmod 4h_js_j L
               \prod_{\substack{\ell\le j,\ \ell\ {\rm prime}\\\ell\ne q}}\ell^j .
\]
The two moduli are coprime and the class is reduced, so arbitrarily large choices exist. Here the shift \(s_j\) can even be a **quadratic residue** modulo \(p_j\), since \(p_j\equiv1\bmod s_j\) and \(p_j\equiv1\bmod4\) for large j. All prime factors of the specified modulus other than q see the residue 1. The denominators in the previous display are distinct: \(p_j>s_j\) makes both final denominators exceed K, and their ratio \(p_j t/K>1\). This sequence converges in congruences to the same \(\xi(u)\), so §5 of the companion note shows that each fixed rational triple succeeds on it only finitely often. No explicit small q with an unhit lift is certified here.