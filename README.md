# Erdős–Straus: a proof for n = 1 + 2^a·3^b

The Erdős–Straus conjecture (1948) asks whether 4/n is a sum of three unit
fractions for every n≥2. It remains open in general. This repository proves
it for the family n=1+2^a·3^b (all nonnegative a,b), with three distinct
denominators whenever n>2, and hence for every n whose n−1 has at most two
distinct prime factors.

The proof is computer-assisted but fully checkable: elementary divisor
constructions reduce each of 44,763 exponent classes to a congruence that
is proved invariant under all lifts of the exponents. Run
`python3 checks/pierpont/verify_pierpont.py` (stdlib only, under a second)
to verify the certificate; `research/pierpont.md` explains why the finite
check covers the infinite family. A second, independent cover of the same
theorem is in `research/adaptive-smooth23.md`.

Certificate SHA-256 (`checks/pierpont/pierpont.json`):
`f6f7a25b01a2734dda5c1e12dd00c0eef7d14daf1fecd110a1e54e412c73bacc`. Note: the
certificate JSON contains integers above 2^53 — parse with a big-integer
JSON parser, never through floats.

No priority is claimed. The full conjecture is not proved here; the family
does meet two of Mordell's six hard residue classes mod 840 (289 and 529),
so the result goes beyond the classical identities. Secondary results
(further families, a density-one theorem, prime examples) are listed in
PROGRESS.md with their exact status; candidate material is labeled as such.

## Audit

This repository was independently audited before release: the main proof
was re-derived step by step and the certificate was verified with a
from-scratch independent verifier (72,282 explicit splits constructed and
checked). See [AUDIT.md](AUDIT.md) for per-claim verdicts — which results
are audited theorems and which are machine-checked claims awaiting
independent review — and `independent_audit.py` for the verifier.

## Layout

- `research/` — proofs and research notes
- `checks/` — verification scripts (stdlib Python; `checks/optional/` is
  clearly marked optional)
- `PROGRESS.md` — status of every result, audited vs machine-checked vs
  candidate
- `AUDIT.md` — independent audit report

## License

ApacheNC-1.0 — see [LICENSE](LICENSE).
