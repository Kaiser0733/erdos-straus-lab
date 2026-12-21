# Audit: Erdős–Straus research archive (pre-publication)

Auditor: Misty (independent audit agent), 22 December 2026.
Archive: `erdos-straus-research-2026-12-16.zip`, SHA-256
`23c117ea5eb1ff3b6dac9608f59fe940284fa51c8901f32344168535912ff0ef` (verified).
Extracted to `~/workspace/erdos-straus-lab/` (297 files).

## Bottom line

The headline theorem is **correct and publishable**: every n = 1 + 2^a·3^b has an
Erdős–Straus split, with pairwise distinct denominators for n > 2. I re-derived
the proof step by step, read the archive's verifier line by line, ran its full
checker suite, and re-verified the certificate with a verifier I wrote from
scratch. All checks pass. The archive's own framing is already honest (no
priority claim, full conjecture explicitly open); the public README should keep
that discipline and foreground only the audited results below.

## 1. What is claimed

README.md (quoted):

> Every number of the form **n = 1 + 2ᵃ3ᵇ**, for nonnegative integers a and b,
> has an Erdős–Straus split. … A consequence: the split works whenever n − 1
> has at most two different prime factors.

Theorem statement (research/pierpont.md, quoted):

> For all nonnegative integers α,β, put n=1+2^α3^β. There are positive
> integers x,y,z with 4/n = 1/x + 1/y + 1/z. They may always be chosen
> pairwise distinct if n>2. At (α,β)=(0,0), n=2, the triple (1,2,2) works,
> and distinctness is impossible because 1+1/2+1/3<2.

PROGRESS.md additionally lists, under "Verified conclusions": a second cover
of the same theorem; certificates for n=1+8·3ᵇ5ᶜ, n=1+64·3ᵇ5ᶜ, four exponent
classes on 5, and a restricted extra factor; an exact split for a 1,481-digit
prime; all-exponent splits for n=24·Bᵐ+1 with B=5 and B=455; a density-one
exponent result; the family n=3·2ᵗ+1; an adaptive family with 15|u; a
hard-prime witness; and selected character classes. A separate section lists
candidate/unrefereed material. Verdicts per claim are in §4.

## 2. Proof logic (re-derived by the auditor)

### Main theorem (research/pierpont.md) — SOUND

- **Edges (§1).** Scaling (split at m scales to km) and 1/d = 1/(d+1) +
  1/(d(d+1)) are correct. α=0 (n even): 4|n uses (2v,3v,6v), v=n/4;
  n=2m, m odd ≥3 uses v=(m+1)/2, 4/n=1/v+1/(mv), then splits the last term;
  distinctness holds. α=1 (n≡3 mod 4): v=(n+1)/4, 4/n=1/v+1/(nv), split the
  last term. β=0, α≥2: n≡0 mod 3 scales (1,4,12); n≡2 mod 3 uses (n,v,nv),
  v=(n+1)/3, distinct for n≥5. n=2 distinctness impossibility: 1+1/2+1/3=11/6<2. ✔
- **Descent (§1).** Odd d>1 dividing both exponents: m=1+2^{α/d}3^{β/d}
  divides n=1+(2^{α/d}3^{β/d})^d (since d odd); m>2; α/d+β/d < α+β. Strong
  induction on α+β is valid; descended pairs with α/d=1 land in the §1 edge
  case, β/d≥1 always. ✔
- **Gates I/II/M/F (§2).** Re-derived in full. With K=(n+s)/4, T=(ns+1)/4,
  s≡3 mod 4, 3≤s≤30000<n, labels a,b with gcd(s,ab)=1:
  - I (a,b|T, a+b≡0 mod s): g=gcd(a,b), A=a/g, B=b/g coprime, AB|T,
    u=(A+B)/s∈ℤ⁺ (g is a unit mod s), m=T/(AB); triple (muA, muB, nmAB)
    sums to (ns+1)/(nmAB)=4/n. Distinct: A≠B (else s|2); muA=nmAB would
    force A=(ns−1)B, impossible since A≤T=(ns+1)/4<ns−1. ✔
  - II (a,b|K, a+b≡0 mod s): triple (mAB, nmuA, nmuB), m=K/(AB), sums to
    (n+s)/(nmAB)=4/n; last two ≥n>K=mAB and differ since A≠B. ✔
  - M/F: d=Ka/b (M) or d=ab (F) is a positive divisor of K² with
    4d≡−1 mod s (M: 4d≡na/b≡−1 using na+b≡0 and b a unit mod s). With
    y=(nK+n²d)/s, z=(nK+K²/d)/s: integrality holds (K²/d≡−4K² mod s, d a
    unit; no unit assumption on n needed); (sy−nK)(sz−nK)=(nK)² gives
    syz=nK(y+z), i.e. 1/y+1/z=s/(nK)=4/n−1/K. y,z>K since n>s; y=z would
    force nd=K<n, impossible. ✔
- **Fourth-root gate (§3).** α≡0 mod 4, β≡1 mod 4: X=2^{α/4}3^{(β−1)/4}
  (even), n=1+3X⁴, (n+11)/4=3AB with A=X²/2−X+1, B=X²/2+X+1. Gate II at
  s=11 with pairs (3,B),(3,A),(1,AB),(B,3A) for X≡1,3,4,5 mod 11 — residues
  (A,B)=(6,8),(8,3),(5,2),(3,2) verified by hand; negatives swap A,B.
  Excluded X≡0,±2 mod 11 are genuinely not coverable by these labels and are
  not claimed by this rule. n≥49>11, so the gate's s<n requirement holds even
  below the 30000 threshold. ✔
- **Finite-to-infinite step (§4) — the crux, and it is airtight.** Rows are
  exponent classes: coordinate x<8 is fixed exactly; otherwise the exponent
  ranges over x+Pj, j≥0, independently per coordinate. Initial
  representatives 2≤a<188, 1≤b<188 partition α≥2, β≥1 disjointly and
  exhaustively. Refinement P→Q (P|Q) replaces x by x, x+P, …, x+(Q/P−1)P —
  the division algorithm on the lift index proves children are disjoint and
  exhaustive. For a gate row with modulus m=lcm(4a′,4b′) (M also includes s),
  the checker requires w(2^P−1)≡0 mod m (if a≥8) and w(3^P−1)≡0 mod m (if
  b≥8), where w=2^a3^b mod m. This implies 2^{a+Pj}3^{b+Pk}≡w mod m for all
  j,k≥0 by repeated multiplication — **no cancellation of nonunits is used**,
  so n≡1+w mod m under every lift, and every gate hypothesis (a divisibility
  statement mod 4a′/4b′/s) is a statement about n mod m. Scale rows:
  invariance mod q plus 1+w≡0 gives q|n at every lift. Descent rows: odd
  d|P,a,b gives d|α,β at every lift. Root rows: 2^{P/4},3^{P/4}∈{±1} mod 11
  with both signs checked; 4|P preserves α≡0, β≡1 mod 4. ✔
- **s<n scoping.** Gates are invoked only when n>30000≥s. Pairs with
  2<n≤30000 (81 of them, axes included) are covered by explicit triples
  verified by cross-multiplication; both-fixed rows (42 = 6×7) use explicit
  triples even when n>30000 (7 such triples, max n=279937). Final deferred
  set is empty, so every pair reaches a direct construction or a descent to
  a strictly smaller exponent sum. Strong induction closes the proof. ✔

### Corollary (n−1 with at most two prime factors) — SOUND

n even: §1 constructions. n odd, n≡0 mod 3: scale (1,4,12). n odd,
n≡2 mod 3: (n,(n+1)/3,n(n+1)/3). Remaining case n≡1 mod 3 with n odd forces
2,3|n−1; with at most two prime factors, n−1=2^a3^b — the main theorem.
Distinctness holds for n>2 in every branch; n=2 uses (1,2,2). ✔

### Secondary results re-derived in full

- **Second cover (adaptive-smooth23.md).** Independent proof of the main
  theorem via different rules (K/J divisor tests) and smaller periods
  (1680→5040→65520, deferrals 30→12→0). The lift step (A≡A_n mod M/4,
  F|A, A/F≡A_n/F mod s via gcd(F,s)=1) is sound; the "extra P" representative
  handles the mod-24 boundary correctly. Two independent proofs of the same
  theorem materially raise confidence. ✔
- **n=1+8·3ᵛ5ʷ (smooth8.md).** Extra gates re-derived: FI reduces to I
  (4T+4ab≡1−1=0 mod s), B reduces to II, C gives 4d≡−1 via 4K²≡−ab, D gate
  identity ND=4mDab−a−b verified with distinctness (a=b would make n even).
  Cube exit (3|v,3|w: m=1+t|1+t³, m≡3 mod 4) and the mod-95 quartic exit
  verified, including lift invariance Y·3^{P/4}≡Y (mod 95). Certificate:
  72,122 rows, checker passes. ✔ (gates re-derived by auditor; rows verified
  by the archive's checker, not re-implemented)
- **B=5 and B=455, all exponents (adaptive-all-exponents.md).** Recipes
  I/II/S re-derived (integrality and distinctness, incl. w≠K in II since
  s∤2K). Multiples of 5: the 162-choice menu at s=23 with the finite
  certificate (exceptions exactly {7,11,15}); both bases avoid the exceptions
  (455≡18 mod 23; squares mod 23 are {1,2,3,4,6,8,9,12,13,16,18}; Y≠1
  since nonidentity squares have order 11). Residue tables mod 11 verified;
  the 455 m≡6 mod 10 case at s=779 verified including the CRT step
  (t≡12 mod 13 forced by 13|B); the B=5 m≡18 mod 30 case (s=71, w=976|K²)
  verified including the parity step t even; the m≡13 mod 30 construction
  (NV, cV/q, cV) verified. Pocklington primality for the 42- and 440-digit
  primes is sound (F=455ᵐ>√N, witnesses at 5,7,13). ✔
- **n=3·2ᵗ+1 (persistent-proth.md).** Fourth-root table d≡8 mod 11 for
  z mod 11∈{1,3,4,5,6,7,8,10} verified entry by entry; ±2 exclusions
  verified (no divisor of K² is ≡8 mod 11 there). Missing cases j≡1 mod 5
  exit via mod 7 (j≡1,2 mod 3) and 61|N (j≡6 mod 15, using 3·2²⁴+1≡0
  mod 61); t≢0 mod 4 exits via mod 5 and the q-line identity, including
  distinctness (b even at q=7; b=2,5 vs a=1,2). ✔
- **Density-one exponents (adaptive-exponents.md).** The finite 21×21 menu
  table, the miss characterization (≤4 prime occurrences outside residues
  0,±1 mod 11), and the density-zero conclusion via CRT independence +
  Chebyshev (upper density ≤ μ/(μ−4)² → 0) are sound; the union over all
  admissible B is covered by the same bound. The sharper asymptotic
  C_B·X·log log X/(log X)^{4/5} was **not** independently verified — treat
  as candidate. ✔ (density-one only)
- **1,481-digit prime (pointwise-ternary-example.md).** Block residues
  F₀,F₁,F₂≡5,6,7 mod 19 re-derived by hand; F₀F₁F₂=(W+1)/(Z⁹+1)|K;
  d=KF₁/F₂ gives 4d≡−1 mod 19; Pocklington certificate (F=2¹⁸³⁸5⁶¹³,
  F²>p, witnesses (2,19),(5,2)) is sound. One prime, honestly labeled. ✔

### Checked by archive scripts, not re-derived by the auditor

smooth235 (four exponent classes on 5), smooth64 (1+64·3ᵛ5ʷ), pierpont-extra
(restricted Z¹² factor), the adaptive 15|u family, the hard-prime witness
p=582961 with its Pell extension, and the character classes. All their
checkers pass (see §3). These use the same certificate architecture as the
audited results, but I did not independently re-derive their proofs; the
public repo should present them as machine-checked results awaiting
independent review, not as audited theorems.

## 3. Verification evidence

### Archive checkers (inspected before running)

All scripts in checks/ were inspected first: pure math/file reads, no network
imports, no destructive writes (`ast.literal_eval` uses are safe literal
parsing; one `exec()` exists in an optional referee script that runs a prefix
of a file passed as argv — not used by run_all.py and not needed here).
`python3 checks/run_all.py` — **all 29 checkers pass, exit 0, 2m35s.**
Highlights: pierpont certificate PASS (44,763 rows, 0 deferred);
pierpont-extra PASS (48,283 rows); smooth8 PASS (72,122 rows); smooth64 PASS
(46,701 rows); adaptive-all-exponents verifies B=5,455 for m=1..500 and both
prime certificates (42 and 440 digits); pointwise-ternary 1,481-digit prime
passes; the internal referee (persistent-farey-pierpont-referee.py) performs
14,875 exact representative cross-products and verifies the full 0..80
exponent grid (6,560 pairs).

The archive's main verifier (checks/pierpont/verify_pierpont.py, 187 lines)
was read line by line: it checks triples by exact cross-multiplication with
distinctness; checks the invariance congruences w(2^P−1)≡0, w(3^P−1)≡0 mod m
directly; instantiates every gate construction at a concrete n>30000 with
full identity+distinctness verification; checks both signs in the root gate;
enforces coverage disjointness (set cardinality) and an empty final deferred
set. It is a genuine check, not a rubber stamp.

### Independent verifier (auditor-written, from scratch)

`independent_audit.py` in this directory re-implements everything from the
proof text — no archive code reused. It decodes the certificate, rebuilds
all rows, re-checks lift invariance algebraically, verifies every rule's
hypotheses directly at concrete lifts (0,0),(1,0),(0,1),(1,1),(2,3),(4,5),
(9,10) via modular exponentiation (independent of the invariance identity),
constructs explicit splits with the auditor's own gate/edge/root/descent
constructions, and verifies them by exact cross-multiplication (Fraction
arithmetic on all splits with n<10⁷; 12-prime modular fingerprints above
150k bits, exact below). End-to-end: full grid 0..120×0..120, 2,000 random
pairs ≤5000, descent-heavy and root-class cases across all X mod 11 residues
(including excluded 0,±2, which must resolve by other rules), huge exponents
up to (10⁶, 999983) and 40 random pairs in the final-stage range up to
2.2M, the n−1 corollary on random inputs, and negative controls (corrupted
gate label, corrupted triple, leftover deferral — all must be caught).

**Result: ALL INDEPENDENT CHECKS PASS** (exit 0, 4m52s). Concretely:

- Certificate SHA-256 matches the documented `f6f7a25b…c73bacc`; 96 triples
  verified by Fraction arithmetic and cross-multiplication; all 81 pairs
  with 2<n≤30000 covered.
- 44,763 rows rebuilt independently; per-tag counts match the archive's
  exactly (F 429, I 6570, II 10054, M 5255, descent 5147, fixed 42,
  next 122, root 1467, scale 15677); maximum shift used 28,031, as documented.
- Every row: algebraic lift-invariance re-checked, and rule hypotheses
  verified directly at 7 concrete lifts by modular exponentiation.
- 72,282 explicit splits constructed with the auditor's own constructions
  across 36,759 rows (constructions at lifts (0,0),(1,1) where n has at
  most ~120,000 bits; larger rows are covered by the hypothesis checks
  plus end-to-end tests),
  every one verified: exact cross-multiplication, Fraction checks for
  n<10⁷, 12-prime fingerprints above 150k bits. Distinctness and positivity
  checked on every split.
- End-to-end construction from arbitrary exponents: 26,641 pairs verified —
  full grid 0..120×0..120 (14,640, edges included), 2,000 random pairs with
  exponents ≤5000, descent-heavy cases, root-class cases hitting every
  X mod 11 residue 1–10 (excluded residues 2,9 resolve via other rules, as
  the proof requires), huge exponents including (10⁶, 999983), and 40
  random pairs with exponents up to 2.2M (n with ~5.7M bits).
- Corollary (n−1 with ≤2 prime factors): verified on 3,000 cases.
- Negative controls: all three injected corruptions detected (gate label
  replaced by 999999937 → invariance and divisibility failures; triple
  [3,2,4,12] → identity failure; forced final deferral → coverage failure).
  The verifier is not vacuous.
- One auditor-side bug was found and fixed during the audit (descent
  construction initially omitted the scaling by n/m); the certificate was
  never at fault — the archive's verifier and referee both passed throughout,
  and the corrected independent verifier passes in full.

## 4. Verdicts per claim

| Claim | Verdict |
|---|---|
| n=1+2^a3^b split, distinct for n>2 | **PASS** — proof re-derived; certificate verified by two independent implementations |
| Corollary: n−1 with ≤2 prime factors | **PASS** |
| Second cover (smooth23) | **PASS** |
| n=1+8·3ᵛ5ʷ (72,122 rows) | **PASS** (gates re-derived; rows machine-checked) |
| B=5,455: every 24·Bᵐ+1 splits | **PASS** |
| n=3·2ᵗ+1 all t≥0 | **PASS** |
| Density-one exponents (shift 23) | **PASS** for density-one; sharp asymptotic **candidate** |
| 1,481-digit prime split | **PASS** (single example) |
| smooth235 / smooth64 / pierpont-extra | Checker PASS; not independently re-derived |
| Adaptive 15\|u family | Checker PASS; not independently re-derived |
| Hard-prime witness p=582961 | Example checker-verified; Pell extension not re-derived |
| Character classes | Checker PASS; not independently re-derived |
| Counting bounds, progression theorem, menu obstructions, w1 finite boxes | Correctly labeled candidate/finite in the archive; keep labels |

## 5. What may be claimed publicly

> **Theorem.** For all nonnegative integers a,b, the number n=1+2^a·3^b
> admits positive integers x,y,z with 4/n=1/x+1/y+1/z; for n>2 they can be
> chosen pairwise distinct (n=2 uses (1,2,2)). The proof is computer-assisted:
> elementary constructions plus a finite certificate of 44,763 exponent-class
> checks, each verified to hold for all lifts of the exponents. Consequently
> every n≥2 whose n−1 has at most two distinct prime factors admits such a
> split, distinct for n>2.

Also claimable, with their proofs: the second cover; n=1+8·3ᵛ5ʷ;
24·5ᵐ+1 and 24·455ᵐ+1 for all m≥1 (the latter always ≡1 mod 840);
3·2ᵗ+1 for all t≥0; the density-one shift-23 result; the 1,481-digit prime
example. The family genuinely enters Mordell-hard territory: it hits
289 mod 840 (a=3,b=12) and 529 mod 840 (a=12,b=1), two of the six classes
{1,121,169,289,361,529} that classical identities leave open — worth stating,
since it shows the result is not a corollary of Mordell's identities.

## 6. What must NOT be claimed

- The full Erdős–Straus conjecture (open; the archive says so — keep it).
- Priority or novelty. A web search found no prior result covering all
  n=1+2^a3^b, but priority is not established; the archive claims none and
  the public repo must not either. Erdős–Straus attracts many bogus "proofs";
  the checkable certificate is the credibility — lead with it.
- Infinitely many Pierpont primes, or infinitely many primes in any sequence
  here. The theorem covers all members, prime or not; primality is never
  needed and never proved in bulk.
- Arbitrary 1+2^a3^b5^c. Only the listed 5-exponent classes/factors are
  covered; n=1+5·2^u3^v remains open beyond finite exponent boxes.
- The sharp density asymptotic, counting bounds, progression theorem, menu
  obstructions, and Pell/character claims as proved theorems — label them
  candidate/machine-checked as in §4.
- Any record claim for the 1,481-digit prime.
- Finite searches as proof of infinite statements (the w1 boxes are finite
  bounds, honestly labeled in the archive — keep the labels).

## 7. Gaps and presentation issues found

1. PROGRESS.md's "Verified conclusions" header lumps independently-audited
   theorems together with checker-only claims (smooth235, smooth64,
   pierpont-extra, adaptive 15|u, character classes, sharp density
   asymptotic). Split the public version into "audited" vs "machine-checked,
   awaiting independent review".
2. The README calls the archive "private" and a "handoff" — fine internally,
   must be rewritten for public release (framing below).
3. No mathematical gaps found in the main proof. One presentational note:
   §5 of pierpont.md reports the verifier runtime as ~0.1s in the
   development environment; measured here at ~0.3s — immaterial.
4. The certificate JSON contains integers above 2⁵³; the proof already warns
   against float-parsing round-trips. Keep that warning in the public repo.

## 8. Recommended public README framing

> # Erdős–Straus: a proof for n = 1 + 2^a·3^b
>
> The Erdős–Straus conjecture (1948) asks whether 4/n is a sum of three unit
> fractions for every n≥2. It remains open in general. This repository proves
> it for the family n=1+2^a·3^b (all nonnegative a,b), with three distinct
> denominators whenever n>2, and hence for every n whose n−1 has at most two
> distinct prime factors.
>
> The proof is computer-assisted but fully checkable: elementary divisor
> constructions reduce each of 44,763 exponent classes to a congruence that
> is proved invariant under all lifts of the exponents. Run
> `python3 checks/pierpont/verify_pierpont.py` (stdlib only, under a second)
> to verify the certificate; `research/pierpont.md` explains why the finite
> check covers the infinite family. A second, independent cover of the same
> theorem is in `research/adaptive-smooth23.md`.
>
> No priority is claimed. The full conjecture is not proved here; the family
> does meet two of Mordell's six hard residue classes mod 840 (289 and 529),
> so the result goes beyond the classical identities. Secondary results
> (further families, a density-one theorem, prime examples) are listed in
> PROGRESS.md with their exact status; candidate material is labeled as such.

Suggested repo hygiene for release: keep PROGRESS.md's status discipline;
rename the "Verified conclusions" split as in §7.1; include this audit;
pin the certificate SHA-256 (f6f7a25b…c73bacc) in the README; keep
checks/optional/ clearly marked optional.
