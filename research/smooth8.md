# A further two-dimensional family: the exact 2-adic valuation three

16 December 2026. Computer-assisted proof candidate, with an independent arithmetic checker. No priority claim.

## What is covered

For **every pair of nonnegative integers** \(v,w\), the integer
\[
                           n=1+8\cdot3^v5^w
\]
admits three **distinct** positive integers \(x,y,z\) such that
\[
                            4/n=1/x+1/y+1/z.
\]
This is the slice where \(n-1\) contains exactly three factors of 2 and otherwise only factors 3 and 5. Both \(v,w\) are arbitrary, including zero. The exponent of 2 is **fixed**, not arbitrary. No primality assumption is needed. This neither replaces the \(1+2^\alpha3^\beta\) theorem nor proves the full three-exponent or general Erdős–Straus statement.

The key finite search is in **exponent classes**, not a list of numbers up to an integer bound. A final class can choose its own period extension. The independent verifier does not trust any search heuristic.

## 1. Easy edges and threshold

Scaling every denominator by \(k\) transports a split from \(n\) to \(kn\), preserving distinctness. A positive denominator \(d>1\) can be split by \(1/d=1/(d+1)+1/[d(d+1)]\).

If \(v=0\), then \(n=1+8\cdot5^w\equiv0\) or \(2\bmod3\). For a multiple of 3 scale the triple \((1,4,12)\) at 3. Otherwise use \((n,a,na)\), where \(a=(n+1)/3\) and \(n\ge9\). This includes the corner \(v=w=0,\ n=9\).

For \(v\ge1,\ w\ge0\), **including the entire edge \(w=0\)**, use the certificate below. The 21 pairs with \(n\le30000\) have direct triples checked by integer cross multiplication. They all have \(v,w<8\), because \(1+8\cdot3^8=52489>30000\) and \(5>3\). Hence the non-small cases have \(n>30000\) and \(n\equiv1\bmod4\).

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

## 3. Two polynomial exits

**Cube.** If \(3\mid v,\ 3\mid w\), put \(t=2\cdot3^{v/3}5^{w/3}\). Then \(1+t\mid1+t^3=n\) and \(m=1+t\equiv3\bmod4\). With \(h=(m+1)/4\), the identity \(4/m=1/h+1/(mh)\) becomes a distinct triple by splitting the second term. Scale by \(n/m\).

**Quartic at shift 95.** Suppose \(v\equiv1\bmod4,\ w\equiv0\bmod4,\ w\ge4\), and set \(Y=3^{(v-1)/4}5^{w/4}\). Here \(Y\) is odd, so the integral normalization matters. We have
\[
 n=1+24Y^4,\quad (n+95)/4=6AB,\quad A=Y^2-2Y+2,\quad B=Y^2+2Y+2.
\]
If \(Y\equiv20\bmod95\), let \(d=18B\); if \(Y\equiv75\equiv-20\bmod95\), let \(d=18A\). In both cases \(d\mid(6AB)^2\), and \(4d+1\equiv72(400+40+2)+1=31825=335\cdot95\bmod95\). Use the mixed construction. The checker uses this exit only when \(72\mid P\) and independently checks the root's invariance under each allowed \(P\)-step. It tests \(Y(3^{P/4}-1)\equiv0\bmod95\) and \(Y(5^{P/4}-1)\equiv0\bmod95\) for the variable axes. The factor \(Y\) in those tests matters at 5.

## 4. Why every lift is covered

At period \(P\) an axis with coordinate \(a<8\) is **fixed**. An axis with \(a\ge8\) represents \(a+Pj\) for every integer \(j\ge0\), including zero. Start at \(P=180\), enumerate every \(v=1,\ldots,187\) and \(w=0,\ldots,187\). These rows partition the whole domain \(v\ge1,w\ge0\).

For a rule \(n\equiv r\bmod m\), the checker first requires the start to match. Because \(n-1=8\cdot3^v5^w\), preserving the congruence is exactly a multiplication condition. For variable \(v\) it checks \((r-1)(3^P-1)\equiv0\bmod m\); independently for variable \(w\) it checks \((r-1)(5^P-1)\equiv0\bmod m\). Repetition proves preservation for arbitrary independent lifts, without dividing by any potentially non-unit. Cube and quartic tests have the separate lift checks already described.

When \(P'=hP\), any unresolved variable coordinate \(a+Pj\) splits into the \(h\) starts \(a+Pi,\ 0\le i<h\), each now stepped by \(P'\), by writing \(j=i+h k\). Each fixed coordinate remains fixed. The verifier explicitly checks the full Cartesian product of the two choices. The same argument permits different unresolved parents to choose different final multipliers, because it is a partition of **each parent separately**.

| Period | Rows examined | Deferred |
|--:|--:|--:|
| 180 | 35,156 | 211 |
| 360 | 830 | 181 |
| 720 | 712 | 282 |
| 5,040 | 13,482 | 69 |
| 15,120 | 609 | 111 |
| 166,320 | 13,101 | 46 |
| 2,162,160 | 7,774 | 33 |
| Adaptive final lifts | 458 | **0** |

Of the final 33 parents, 27 use multiplier 2, four use 3, one uses 5, and one uses 17. The verifier checks \(27\cdot2^2+4\cdot3^2+5^2+17^2=458\) final children. In total there are 72,122 rows, of which 933 are deferrals and 71,189 end with a certificate (21 fixed small, 3,903 cubes, 30 quartics, 67,235 ordinary including scales). This exhausts the domain.

## 5. Reproduction and search insight

Python 3.9 or later, no third-party packages:

~~~sh
python3 verify_smooth8.py smooth8.json
~~~

Reference run: about 1.6 seconds. The file has 51 direct triples including the scales and 2,401 rules. Its SHA-256 including the final newline is

~~~text
a831f7d7805d93652d5a192112900e01a72272ee5feea1bf4d685fd8bddb867a
~~~

The optional search takes longer. It writes a fresh JSON to standard output, status to standard error:

~~~sh
python3 generate_smooth8.py > reconstructed.json
python3 verify_smooth8.py reconstructed.json
~~~

The rules are a base64-encoded, zlib-compressed JSON array of ordinary integers in the field 'rules_zlib_b64'. To inspect them without any custom code:

~~~sh
python3 -c "import json,base64,zlib; print(zlib.decompress(base64.b64decode(json.load(open('smooth8.json'))['rules_zlib_b64'])).decode())"
~~~

The generator's **lookahead** tries a prime multiplier \(h\) and a new prime \(q\) where \(3^{hP}\equiv5^{hP}\equiv1\bmod q\). On a lifted pair \(v+iP,w+jP\), the varying multiplier modulo \(q\) is \(3^{iP}5^{jP}\), taking at most \(h\) values because it is a root of \(X^h-1\) in a field. A congruence rule with just this one new prime can therefore cover many of the \(h^2\) children simultaneously. This speeds **discovery**. The verifier simply checks all children individually.

The generator initially found 62 parents needing final hints; after pooling all rules, some apply earlier than when found. The checker recomputes coverage from the pooled rules, so only 33 of the hints are needed. It rejects any unaccounted class. No prime distribution, floating-point estimate or unbounded search assumption enters the proof.
