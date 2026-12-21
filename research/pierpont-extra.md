# Free-factor extension of the Pierpont cover

16 December 2026. Separate arithmetic certificate; see the main Pierpont proof for the four divisor gates and their distinctness. This variant uses neither odd-exponent descent nor direct fixed-row substitutions. The powers of 2 and 3 are completely arbitrary. The third factor is restricted. This does **not** allow arbitrary Z or prove the assertion for all integers.

## Statement

For the positive integer \(Q\) specified below, let \(\alpha,\beta\ge0\) be any integers and let \(Z\ge1\) be any integer with
\[
                           Z^{12}\equiv1\bmod Q,\qquad Z\equiv\pm1\bmod7 .
\]
Then \(n=1+2^\alpha3^\beta Z^{12}\) has a three-unit-fraction split of \(4/n\), with pairwise distinct denominators whenever \(n>2\). The sole \(n=2\) case is \(\alpha=\beta=0,\ Z=1\), where \((1,2,2)\) works and distinctness is impossible.

Examples of permissible extra factors include:

- Every \(Z\equiv1\bmod Q\), giving a free integer progression of choices, including \(Z=1\).
- Another sufficient subfamily, \(n=1+2^\alpha3^\beta t^{17\,297\,280}\) for **every** positive \(t\) coprime to \(Q\); take \(Z=t^{17\,297\,280/12}\). This excludes 88 primes as divisors of \(t\), not all but finitely many \(t\).

**Explicit modulus.** In the 'rules' array of the separate file 'pierpont_extra.json', take \(Q\) to be the lcm of \(4,3,7,11\), every divisor in a 'scale' entry, \(4a,4b\) in each gate entry \((\mathrm{tag},s,a,b)\), and additionally \(s\) for each M entry. No dynamic search is involved in this definition. The verifier reports
~~~
4040002552435826689848107814777784688366711876890614285331304913574148576056528429702914022119138967305358750676224478310298815823755859903054186875994843385508630019915423821726866145801063371862159935055193848454053472036862107535057923200
~~~
and factors this number by trial division in increasing order through 100000. The lcm \(E\) of \(12,18\) and all \(\phi(r^e)=r^e-r^{e-1}\) for \(r^e\parallel Q\), \(r\) prime, is \(17\,297\,280\). Euler's theorem gives \(t^E\equiv1\bmod Q\) at every unit \(t\), and \(t^{E/12}\equiv\pm1\bmod7\) since \(36=\mathrm{lcm}(12,18)\mid E\) makes \((t^{E/12})^2=t^{E/6}\equiv1\bmod7\). This proves the second inclusion.

## Proof

1. \(Z\) is odd and coprime to 3. The main proof's elementary cases \(\alpha=0\) (even), \(\alpha=1\) (\(3\bmod4\)) and \(\beta=0,\alpha\ge2\) (either \(0\) or \(2\bmod3\)) still apply. If \(Z>1\), then \(Z\ge3\) and \(Z^{12}>30000\), so every case \(2<n\le30000\) here has \(Z=1\) and is verified by the direct table. The rest uses \(n>30000,\ \alpha\ge2,\ \beta\ge1\).

2. The exponent rows, fixed edges \(<8\), and independent lifts including zero are exactly as in the main proof. For every scaling or divisor gate, its entire tested modulus divides \(Q\), as the verifier checks. Therefore \(1+2^\alpha3^\beta Z^{12}\) has exactly the unperturbed tested residue; the proof of each gate, including distinctness, is unchanged.

3. At the fourth-root gate \(\alpha\equiv0,\ \beta\equiv1\bmod4\), put
\[
                          X=2^{\alpha/4}3^{(\beta-1)/4}Z^3.
\]
Then \(n=1+3X^4\) and \(X\) is even. Since \(11\mid Q\), \(Z^{12}\equiv1\bmod11\) forces \(Z^3\equiv\pm1\bmod11\) (the unit group has order 10). The fourth-root gate verified both signs, so it still applies.

4. The additional **cube gate** requires \(3\mid\alpha,\ 3\mid\beta,\ \alpha\ge3,\ \beta\ge6\), with
\[
 Y=2^{\alpha/3-1}3^{\beta/3} Z^4,\qquad Y\equiv1\bmod7.
\]
The residue modulo 7 is checked on the start exponents and permanently preserved: the verifier checks the varying multipliers \(2^{P/3}\) and \(3^{P/3}\) are 1 modulo 7, and \(Z^4\equiv1\bmod7\). The exponent bounds imply \(Y\equiv0\bmod9\). Now
\[
      n=1+8Y^3,\qquad K=(n+63)/4=(Y+2)D,\qquad
                     D=2(Y^2-2Y+4).
\]
Modulo 7 the value \(D+1\) is \(2(1-2+4)+1=7\), and modulo 9 it is \(2\cdot4+1=9\). Hence \(63\mid D+1\), and gate II applies with \(s=63,\ a=1,\ b=D\). In full, taking \(u=(1+D)/63\) gives
\[
                           (K,\ n(Y+2)u,\ n(Y+2)uD).
\]
These entries are distinct because \(K<n,\ D>1\).

These are all the allowed non-deferral rule types. In particular the checker rejects the main proof's fixed-pair or descent tags: they cannot simply be transferred to a free multiplicative factor.

## Certificate

Run with Python 3.9 or later, no third-party packages:

~~~sh
python3 verify_pierpont_extra.py pierpont_extra.json
~~~

| Period | Examined | Deferred |
|--:|--:|--:|
| 180 | 34,782 | 11 |
| 2,520 | 1,415 | 30 |
| 5,040 | 107 | 25 |
| 15,120 | 225 | 72 |
| 166,320 | 8,712 | 18 |
| 2,162,160 | 3,042 | 0 |

The separate certificate has 595 rule entries and 97 directly checked triples. It covers 48,283 rows including 156 deferrals. Of these, 640 use the cube gate, 1,729 use the fourth-root gate, and the rest are ordinary congruence or scaling rules and deferrals. The final deferred set is empty, proving the result. The verifier took about 0.2 seconds in the development environment. Its data file has SHA-256

~~~text
4c3f11f421e823bddb800d8ab4d0f020618c1deec73f95271e495b7aaee4578a
~~~

The optional 'generate_pierpont_extra.py' emits the data to standard output, with status on standard error. Keep the JSON's exact integers; do not round-trip through a floating-point decoder.
