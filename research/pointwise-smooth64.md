# A second exact 2-adic slice: 64 times powers of 3 and 5

16 December 2026. Separate computer-assisted proof candidate. No claim of priority.

## 1. Statement and edges

For every pair of nonnegative integers \(v,w\), the number
\[
                  n=1+64\cdot3^v5^w
\]
admits **three distinct positive integer denominators** \(x,y,z\) satisfying
\[
                          4/n=1/x+1/y+1/z.
\]
The exponent of 2 is exactly six. Neither exponent of 3 or 5 is bounded. Primality is not assumed. This certificate is independent of the one for \(1+8\cdot3^v5^w\): the ordinary gates are the same, but no polynomial gate or adaptive tail is needed here.

If \(v=0\) then \(n\equiv0\) or \(2\bmod3\), according as \(w\) is odd or even. For a multiple of 3 scale the triple \((1,4,12)\) at 3; otherwise use \((n,a,na)\) with \(a=(n+1)/3\), distinct since \(n\ge65\). This includes the corner \(v=w=0\).

The finite certificate applies to \(v\ge1,\ w\ge0\), **including the full \(w=0\) edge**. The 12 exponent pairs in this domain with \(n\le30000\) use direct triples verified by exact cross multiplication. Each has \(v,w<8\) since \(1+64\cdot3^8>30000\) and \(5>3\). The remaining inputs satisfy \(n>30000,\ n\equiv1\bmod4\).

## 2. A menu of congruence rules

For \(s\equiv3\bmod4,\ 3\le s\le30000<n\), set \(K=(n+s)/4\), \(T=(ns+1)/4\). Every ordinary row below has positive labels \(a,b\) with \(\gcd(ab,s)=1\). The last column is required modulo \(s\).

| tag | both labels divide | expression required to vanish |
|:--|:--|:--|
| I | \(T\) | \(a+b\) |
| II | \(K\) | \(a+b\) |
| FI | \(T\) | \(4ab+1\) |
| B | \(K\) | \(n+4ab\) |
| F | \(K\) | \(4ab+1\) |
| M | \(K\) | \(na+b\) |
| C | \(K\) | \(n^2+4ab\) |

**Pair gates.** FI reduces to I using the labels \(T/a,b\), since \(4T\equiv1\bmod s\). B reduces to II using \(K/a,b\), since \(4K\equiv n\bmod s\). In B the condition makes \(n\), hence \(K\), a unit modulo \(s\); \(T\) is always a unit. The transformed labels therefore still obey the unit condition.

For I and II, cancel the common factor of the two labels, getting coprime \(A,B\), and put \(u=(A+B)/s\). Cancellation is legal because the common factor is a unit modulo \(s\). Then \(A B\mid T\) or \(A B\mid K\) respectively, and \(A\ne B\), since equality would force \(A=B=1\) and \(s\mid2\).

- I: put \(h=T/(A B)\); take \((huA,huB,nhAB)\). The sum is \((ns+1)/(nhAB)=4/n\). Equality of the first with the last would force \(u=n B\), so \(A=(ns-1)B>T\), impossible. The other case is symmetric.
- II: put \(h=K/(A B)\); take \((hAB,nhuA,nhuB)\). The sum is \((n+s)/(nhAB)=4/n\). The last two differ and are both at least \(n>K\).

**Mixed gates.** For F, M and C take, respectively,
\[
                  d=ab,\qquad d=Ka/b,\qquad d=K^2/(ab).
\]
Each is a positive integer dividing \(K^2\), and \(4d\equiv-1\bmod s\), by the table and \(4K\equiv n\bmod s\). More generally any such \(d\) gives
\[
    x=K,\qquad y=(nK+n^2d)/s,\qquad z=(nK+K^2/d)/s .
\]
Both quotients are integers: \(d\) is a unit modulo \(s\), so \(K^2/d\equiv-4K^2\). The identity \((sy-nK)(sz-nK)=(nK)^2\) gives the sum. Both \(y,z>K\) because \(n>s\); equality \(y=z\) would imply \(nd=K<n\).

**D gate.** Let \(k,f>0\) with \(4k\mid f+1\). Write \(a=(f+1)/(4k)\). If \(n\equiv-a\bmod f\), set \(b=(n+a)/f\). Then \(n=4kab-a-b\), and take
\[
                          (kab,\ nka,\ nkb).
\]
The sum is \(4/n\). The first differs from the last two because \(a+b\le2ab\), so \(n\ge2kab\). Equality \(a=b\) would make \(n\) even.

**Scale gate.** If a supplied \(q>2\) divides \(n\), multiply the supplied verified triple at \(q\) by \(n/q\). No primality test is used.

Every gate is checked as a whole congruence. For I or FI it fixes \(n\equiv -s^{-1}\) modulo \(4\,\mathrm{lcm}(a,b)\); for the remaining table entries it fixes \(n\equiv-s\) there. B, M and C additionally specify and check \(n\bmod s\). The two moduli are coprime. D and scale are already single congruences. Testing one sample triple per rule is an extra check, **not** the assertion that one sample proves a class.

## 3. Exhaustion by lifts, not by a bound on the input

Start at period \(P=180\). The coordinate \(v\) ranges over \(1,\ldots,187\), and \(w\) over \(0,\ldots,187\). A coordinate \(e<8\) represents just \(e\); any \(e\ge8\) represents \(e+Pj\) for all integers \(j\ge0\), including zero. These rows partition both axes.

Each ordinary gate has an explicitly verified modulus \(m\) and residue \(r\) for \(n\). At a row \((v,w)\), the verifier checks \(1+64\cdot3^v5^w\equiv r\bmod m\). If the \(v\) axis varies, it also requires
\[
                     (r-1)(3^P-1)\equiv0\bmod m.
\]
If the \(w\) axis varies, it separately requires
\[
                     (r-1)(5^P-1)\equiv0\bmod m.
\]
Since \(n-1=64\cdot3^v5^w\), each step therefore preserves the whole residue, even if 3 or 5 is a non-unit. Repetition in either order handles all lifts.

At a switch to \(P'=hP\), write \(j=i+hk,\ 0\le i<h,\ k\ge0\). Thus each unresolved varying coordinate splits into the \(h\) starts \(e+iP\), now stepped by \(P'\); each fixed coordinate stays fixed. The checker examines the Cartesian product of the two splits and re-tests all conditions. The rows below come from the independent verifier after pooling the rules, not from search order.

| Period | Rows examined | Deferred |
|--:|--:|--:|
| 180 | 35,156 | 130 |
| 360 | 512 | 117 |
| 720 | 456 | 157 |
| 5,040 | 7,483 | 16 |
| 15,120 | 144 | 16 |
| 166,320 | 1,936 | 6 |
| 2,162,160 | 1,014 | **0** |

Of 46,701 rows, 442 defer, 12 use direct triples, and 46,247 use ordinary rules (including scales). No class survives. This proves the claim subject to the finite, replayable arithmetic check.

## 4. Reproduction

Python 3.9 or later, standard library only:

~~~sh
python3 verify_smooth64.py smooth64.json
~~~

Reference run: about 0.4 seconds. The certificate contains 32 direct triples (12 small and 20 scale factors) and 1,117 rules. SHA-256 of the JSON file including the final newline:

~~~text
0d36eb1a0856d03b93f63091becdac40cf8787e7c619474beecc23ba2124af64
~~~

Optional independent regeneration (about 8 seconds in one reference run):

~~~sh
python3 generate_smooth64.py > reconstructed.json
python3 verify_smooth64.py reconstructed.json
~~~

To inspect the compressed integer rules without the search program:

~~~sh
python3 -c "import json,base64,zlib; print(zlib.decompress(base64.b64decode(json.load(open('smooth64.json'))['rules_zlib_b64'])).decode())"
~~~

The search procedure is not trusted by the verifier. In particular, pooled rules may close a row earlier than they were found by the search. The arithmetic verifier checks every rule even if it is not needed for the final cover.
