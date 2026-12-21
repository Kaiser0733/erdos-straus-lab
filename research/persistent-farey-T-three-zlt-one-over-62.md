# Stronger one-sided restriction in the \(C>a^2\) region

16 December 2026. **Partial formula-class theorem.** In the exceptional 3-adic fourth-root all-quadratic T case for \(B=2^u3^v,\ u,v>0\), the subregion
\[
             C>a^2,\qquad M_Y=1,\qquad \beta(1)\ge1/62
\]
is empty. Here C is the positive surface coordinate, not the original T denominator parameter; \(C>a^2\) means \(z=|a|/\sqrt C<1\). This strengthens the lower bound \(\beta(1)\ge1\) in the **e=0/e=1 rows only**. The \(z>1\) side is unchanged. No Erdős–Straus claim.

## Changed necessary bounds

Use the entirely checked setup of **pointwise-T-four-one-sided.md** and its exact standard-library verifier. The zero-index exclusion takes care of \(n=0\), so \(n\ge1\), \(m=\min(k,3n+1)\ge4\), and \(F(1)=8f\) with \(f\ge10\). The C-sign classification restricts this proof to e=0/e=1. Suppress evaluation at 1. Under the new threshold,
\[
 \alpha/\beta=(16+1/\beta)/(8f)\le78/80<1,\quad
 F'=(1+16\alpha)/\beta\le62+16(78/80)=77.6.
\]
Therefore \(10j\le97J,\ 10AXU\le117J\), using \(AXU=j+2J\). The real bound in \(z<1\) is \(\tau=\alpha(1)\gamma(0)<2\alpha(1)\gamma(1)=2(16+F')\le187.2\). Since \(\tau\in4\mathbb Z_{>0}\) when \(M_Y=1\), **the same 46 values up to 184** suffice. The elementary escape bound \(n<157+51\log\tau<424\) and the same t cap thus still apply. The real inequality on the smaller entry \(\alpha\) is unchanged, as is the exact cusp exclusion. We replace the endpoint test \(3JY\ge NA\) by \(186JY\ge NA\), the new \(\beta\ge1/62\). No other necessary condition or shape is pruned.

## Exact verification

Run the companion checker with the **original** pointwise-T_four_one_sided_factors.txt and the **supplemental** T-three-zlt-one-over-62-hints.txt as positional arguments. Both are untrusted data. The checker validates every used factorization and every primality/order certificate in exactly the way the original verifier does; no SymPy or probable-prime inference is used in the delivered replay. There are 717 supplemental hint lines, discovered by factorization/search and checked independently by this replay.

| Stage | Count |
|---|---:|
| Mesh tuples | 2,039,160 |
| Arithmetic rows before endpoint division | 6,348 |
| Surviving endpoints | 6 |
| Excluded by cusp | 3 |
| Final integer surface pairs | 4,524 |
| Negative middle coefficient and nonnegative discriminant | 4,259 |
| Survivors | 0 |

The six endpoints and all final surface pairs are exactly the original one-sided proof's survivors, even with the weaker beta threshold. All traversed factorizations were verified; no external computation or timing cutoff prunes an allowed candidate.

## Sharper split-prime witness on this side

If a \(z<1,\ M_Y=1\) solution still exists, then \(\beta(1)<1/62\) and also \(\alpha(1)=(1+16\beta(1))/(8f)<1/62\). Thus (3) of **pointwise-T-four-split-primes.md** implies
\[
 C_{\mathcal S}^4\ge R^2>\frac{1240Q M H^2}{3P_5},
\]
a factor-62 increase over the earlier witness on this side. This still does not rule out arbitrarily small positive \(\beta\) or a growing split-prime denominator product.
