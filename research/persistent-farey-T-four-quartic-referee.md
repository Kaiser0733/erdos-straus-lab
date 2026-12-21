# Independent referee note: quartic-b fourth-root T row

16 December 2026. **Checked, limited method exclusion.** This audits the sibling's fixed-fourth-root quartic-b row and local-sign lemma. It is not a new second exclusion, not the all-quadratic row, and not a result against the Erdős–Straus conjecture.

## Exact scope

Let \(B>0\) be an even integer with all prime factors in \(\{2,3,5\}\), \(Y=B^{j!/4}\) for \(j\ge4\), and \(P(T)=1+15T^4\). One fixed rational-function entry \(A,b,C,m,F\) must obey \(Fb=PC+A,\ 4ACm=P+F\) and have all five values positive integers on an infinite subsequence of \(Y\). The audited impossibility is **only** the polynomial degree row
\[
(\deg A,\deg b,\deg C,\deg m,\deg F)=(0,4,2,2,2).
\]
Consequently no finite menu all of whose entries fall in this exact row can cover infinitely many terms. Rational-function entries first become rational polynomials: the proper remainder tends to 0, whereas the polynomial part has a bounded denominator at integer inputs. Largest real zero gives positivity everywhere because \(P>0\). The factorial subsequence converges modulo every prime power to endpoint 0 when \(q\mid B\), to 1 otherwise. These elementary reductions do hold with the \(\{2,3,5\}\) support; this does not extend every separate row in the degree-reduction note.

## Local sign, independently checked

For \(U=C/A,\ V=4A^2m,\ W=b/A\), the identities are \(UV=P+F,\ FW=1+PU\), hence \((VW-P)U=PW+1\), \((VW-P)F=V+P^2\). At 0 and 1, \(P\) is a nonzero square, so the explicit Hilbert symbols \([-U,-F],[-V,-F],[-U,-W]\) agree by the product rule and \([x,1-x]=[x,-x]=1\). The Steinberg identity follows directly at 2: after negative-valuation reduction and possibly exchanging entries, \(x=2^au\) with \(a\ge1\); for \(a=1\) the two surviving contributions are opposite and for \(a\ge2\) all are even. Reciprocity on pairs from \(-1,2\), and odd primes gives the finite product sign \(-1\) for two negative real arguments.

At an applicable odd endpoint, only integrality of \(AU,V/(4A^2),F,AW\) is used. If \(v(U)\ne0\), then \(v(UV)>0\) and \(-F\) is a unit square. Otherwise only nonunit \(F\) matters; then \(UV\) is a unit, so \(A\) is a unit and \(W\) integral, and \(-U\) is a unit square. At odd \(q\mid B\), transporting the sign to endpoint 1 is necessary, and follows from \(\bar P=1\) using the coefficientwise minimum valuations \(u,f\) of \(U,F\). When both are zero, all four polynomials reduce integrally and a vanishing entry forces the other to be \(-1\) at either endpoint. If exactly one is positive and neither negative, the corresponding product identity forces constant normalized reductions or the other factor to reduce to \(-1\). If only \(u<0\), the two normalized divisibilities \(\bar F\bar W=\bar U\) and \(\overline{VW-P}\bar U=\bar W\) force \(\bar F\) constant; then \(\bar U\) is constant or \(F\) reduces to \(-1\). The case only \(f<0\) is the dual argument. If both are negative, \(\bar V,\bar W\) are constants; \((VW-P)U=PW+1\) forces constant \(\bar U,\bar F\) unless \(W\equiv-1\) coefficientwise, in which case use \([-U,-W]\). Thus all odd signs at 1 are \(+1\), forcing the 2-adic sign there to be \(-1\).

## Quartic row audit

I checked the normal form, zero cases, signs and valuation partitions. In the notation of the primary proof, \(g=0\) contradicts positivity, \(j_0=0\) forces \(s=g=-s\), and \(R=-1\) would make \(j_0^2-2h^2=-2/15\), impossible by valuation at 3. For negative \(y=v_2(h)\), the \(z=v_2(j_0)=2y\) line originally misstated \(m_0=v_2(M)\). It is **\(m_0=2y+k/2\)** from \(v(R)=4y-k/2<0\); then \(m_0+y=3y+k/2>5y>7y=v(\omega\sigma)\), and \(k>4y>7y\), so the valuation exclusion is unchanged. The author reports applying this correction. The other small negative \(y\) cases depend only on three polynomial identities for \(J\); these and six normal-form identities were independently checked symbolically. In the \(y=-1,z>y\) case, \(v(p-2)=2x+1\) is odd, so it is 3 or at least 5, not 4.

In the final low-precision branch, \(s\) is odd and \(b_0,c_0\) are both even. The 2-adic endpoint gives \(2v(b_0)+v(c_0)\ge m_0+2\). If \(x=1\), this yields either \(b_0\equiv2\bmod4,\ c_0\equiv0\bmod64\), or \(c_0\equiv2\bmod4,\ b_0\equiv0\bmod16\). If \(x\ge2\), both are multiples of 4. These are necessary conditions, not sampled coefficient sizes; all pairs are covered modulo 128. The independently written checker regenerates \(g,h\) by a unit denominator, enforces the necessary remainder congruence, and uses the square class \(M\sim Z_0\). It compares two explicit symbols, never infers an odd unit modulo 8 from a residue with valuation above 4, and permits omission of the other argument only when one argument is proved square. The row totals match the primary checker exactly:

| Branch | Certified by square | Certified by sign |
|---|---:|---:|
| \(x=1\) | 1,600 | 960 |
| \(x\ge2\) | 5,120 | 3,072 |

All signs are \(+1\), contrary to the necessary \(-1\). No further gap found in this row. All-quadratic, nonconstant-\(A\), different root indices, unlimited/adaptive templates, and general Egyptian triples are outside the claim. No novelty judgment.

## Replay

Run this note's companion checker with plain Python 3 (assertions enabled). Optional `--symbolic` repeats the nine symbolic identities if SymPy is installed. Compare the primary `T-four-quartic.md`, `T-local-sign.md`, and `verify_T_four_quartic.py`.
