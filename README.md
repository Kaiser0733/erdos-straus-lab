# Erdős–Straus Lab

**A computer-assisted proof of the Erdős–Straus conjecture for the family
n = 1 + 2^a·3^b — independently audited, fully checkable in under a second.**

[![License: ApacheNC-1.0](https://img.shields.io/badge/license-ApacheNC--1.0-blue.svg)](LICENSE)
[![Python: stdlib only](https://img.shields.io/badge/python-stdlib%20only-brightgreen.svg)](checks/)
[![Audit: independent](https://img.shields.io/badge/audit-independent-orange.svg)](AUDIT.md)

---

## The result

The [Erdős–Straus conjecture](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Straus_conjecture)
(1948) asks whether 4/n is a sum of three unit fractions for every n ≥ 2.
It remains open in general.

> **Theorem.** For all nonnegative integers a, b, the number n = 1 + 2^a·3^b
> admits a decomposition 4/n = 1/x + 1/y + 1/z, with x, y, z pairwise
> distinct whenever n > 2.

**Corollary.** Every n such that n − 1 has at most two distinct prime
factors admits such a decomposition.

The family meets two of Mordell's six hard residue classes modulo 840
(289 and 529), so the result goes beyond the classical identities. No
priority is claimed, and the full conjecture is **not** proved here.

## How the proof works

Elementary divisor constructions reduce each of **44,763 exponent classes**
to a congruence that is proved invariant under all lifts of the exponents —
a finite certificate covering the infinite family.

- [`research/pierpont.md`](research/pierpont.md) — the proof, and why the
  finite check covers every (a, b)
- [`research/adaptive-smooth23.md`](research/adaptive-smooth23.md) — a
  second, independent cover of the same theorem through smaller periods

## Verify it yourself

Stdlib-only Python, no dependencies, under a second:

```bash
python3 checks/pierpont/verify_pierpont.py
```

Certificate: [`checks/pierpont/pierpont.json`](checks/pierpont/pierpont.json),
SHA-256 `f6f7a25b01a2734dda5c1e12dd00c0eef7d14daf1fecd110a1e54e412c73bacc`.

> ⚠️ The certificate JSON contains integers above 2^53. Parse it with a
> big-integer JSON parser — never through floats.

## Independent audit

Before release, the main proof was re-derived step by step and the
certificate was verified with a from-scratch independent verifier:
**72,282 explicit splits constructed and checked**, exponents up to
(10⁶, 999983), all 29 archive checkers passing.

- [`AUDIT.md`](AUDIT.md) — per-claim verdicts: which results are audited
  theorems and which are machine-checked claims awaiting independent review
  — and [`independent_audit.py`](independent_audit.py) for the verifier

## Further results

Secondary families, a density-one theorem, and prime examples are catalogued
in [`PROGRESS.md`](PROGRESS.md) with their exact status — audited,
machine-checked, or candidate. Nothing is overclaimed: candidate material
is labelled as such.

## Repository layout

| Path | Contents |
|---|---|
| [`research/`](research/) | Proofs and research notes |
| [`checks/`](checks/) | Verification scripts (stdlib Python; `checks/optional/` is clearly marked optional) |
| [`PROGRESS.md`](PROGRESS.md) | Status of every result |
| [`AUDIT.md`](AUDIT.md) | Independent audit report |
| [`independent_audit.py`](independent_audit.py) | From-scratch certificate verifier |

## Citation

If you use this work, please cite it via [`CITATION.cff`](CITATION.cff).

## License

[ApacheNC-1.0](LICENSE) — Apache 2.0 with the No-Anthropic clause.
