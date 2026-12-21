# Tenfold extension: no second exception below 126 billion

16 December 2026. Finite computation for the **short negative-CF criterion**, not a general Erdős–Straus result. It extends the composite-inclusive coverage check and is not a record or a claim of new prime-only coverage.

The exact extra interval is 12,600,000,001≤n≤126,000,000,000 with n≡1 mod8. Two runs of the exact witness wheel with h≤6000, one monolithic and one divided into nine equal length segments, found the same 121,357 squares and 1,094 nonsquare survivors. Neither retained a nonsquare exception. Both gave identical certificate triples (n,q,negative-CF digits) for all 1,094 positive survivors. The independently written verifier checked each certificate by prime-factor Jacobi calculation, reverse continued-fraction evaluation, and cross multiplication of three distinct positive denominators. It does not import the search program. The original 12.6-billion check therefore extends by one order of magnitude: through the inclusive endpoint 126,000,000,000, the only nonsquare n≡1 mod4 for which this short criterion fails is still **105**. Its actual three-fraction split exists, as already shown. The n≡5 mod8 branch follows from the elementary q=2 formula, not from the wheel.

| Extra intervals ending at n | Residual squares | Residual nonsquares, all with checked certificates |
|---:|---:|---:|
| 25,200,000,000 | 23,248 | 113 |
| 37,800,000,000 | 17,838 | 118 |
| 50,400,000,000 | 15,039 | 117 |
| 63,000,000,000 | 13,249 | 122 |
| 75,600,000,000 | 11,978 | 118 |
| 88,200,000,000 | 11,015 | 127 |
| 100,800,000,000 | 10,253 | 125 |
| 113,400,000,000 | 9,630 | 109 |
| 126,000,000,000 | 9,107 | 145 |

58 of the retained positive cases use length two, and 1,036 use length three. The intervals in the table are disjoint, each ends at the displayed point, and the first begins at 12,600,000,001.

Reproduce with `python3 ...-126b-verifier.py ...-126b-witnesses.json` using the two accompanying files. The optional trailing flag `--arithmetic-only` checks the positive witnesses without rerunning the wheel. The generator evidence is in `...-126b-segmented-search.py` and the earlier tenfold-experiment script; it is not needed to verify a supplied certificate. A 2520-wheel check is also built into the default independent verifier, while the two generating runs used 1680 with different segmentation. The segmented generator completed in about 156 seconds; the monolithic one about 488 seconds under concurrent work. Runtime is not evidence about larger inputs.

The prior prime-only literature advance noted in the referee file still applies: [Elsholtz–Tao, Remark 2.5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A1AB4837F744ED30E0F1243E65C2B646/S1446788712000468a.pdf/div-class-title-counting-the-number-of-solutions-to-the-erd-s-straus-equation-on-unit-fractions.pdf#page=13) reports verification of its Type I a=1 (our mixed D=1) on primes through 10¹⁴. This experiment's purpose is the **composite-inclusive shortcut exception**, not improving that prior prime coverage.


**Completed independent default verification.** The standalone verifier was also run end-to-end with wheel modulus 2520, rather than 1680. It reproduced the exact square count and the exact nonsquare survivor *list* in each of the nine segments and confirmed every listed positive witness. Thus the extra interval has two generating partitions and a fully separate final verification wheel; its arithmetic check does not use the generator's Jacobi or continued-fraction code.