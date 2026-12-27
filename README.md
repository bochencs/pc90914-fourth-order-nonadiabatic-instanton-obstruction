# Negative Resolution and Valid Modified-Cutoff Regimes for Fourth-Order Nonadiabatic Instanton Rate Theory in the Marcus Inverted Regime (PC-90914)

## Overview

This repository resolves [PC-90914](https://openrsi.foundation/openrsi-physics/commons/p/PC-090914/) in the **negative** for the full stated class under the independent two-cutoff limit prescription, and characterizes what holds under a modified finite-window subtraction on restricted analytic and non-Condon subclasses:

1. **Complete Negative Answer to the Original Question (`PROOF.md`, `MODEL.md`, `BOTH.md`, `RATE.md`, audited in `audit/{REVIEW,SADDLE,B}.md`)**:
   - Already within the expressly included smooth Gaussian spin-boson subclass with constant coupling (optionally augmented by a decoupled strictly convex anharmonic oscillator $x^2 + x^4$), the unrestricted joint limit $R, Y \to \infty$ of both proposed fourth-order components and their sum fails: at fixed $R$, sending $Y \to \infty$ leaves a slope $H(R) - k_2^2$ where real-analytic $H(R)$ vanishes at $0$ and tends to $k_2^2 > 0$, so arbitrarily large $R$ with nonzero slope followed by sufficiently large $Y$ makes both components and their sum unbounded along the same sequence (`PROOF.md` §§1–3, `BOTH.md` §1).
   - Nevertheless, the physical population relaxation rate of this Gaussian model is analytic in squared coupling near zero (`RATE.md`). Hence the requested universal pair of relative-error bounds cannot even be defined.
   - A second model with merely continuous Ohmic spectral density causes the first component to diverge even along equal cutoffs $R = Y \to \infty$, while its leading kinetic limit still exists (`PROOF.md` §4, `MODEL.md` §1).
2. **Supplementary Modified-Cutoff Results (`WINDOWS.md`, `DIAGONAL.md`, `GAUSSIAN.md`, `NONCONDON.md`)**:
   - Introduces a finite-window subtraction (`WINDOWS.md`) that restores a well-defined joint limit across subexponentially balanced cutoffs on smooth spectra, proves separate fourth-order leading equivalents (including a logarithmic corner factor in the second component) for analytic Ohmic densities and Gaussian cutoffs at small fixed cutoff (`DIAGONAL.md`, `GAUSSIAN.md`), and extends both the obstruction and modified-cutoff formulas to bounded trigonometric non-Condon coupling (`NONCONDON.md`).
   - **Audit scope note**: `audit/REVIEW.md` (with `audit/SADDLE.md`, `audit/B.md`, and `scripts/check.py`) independently audited the negative resolution (`PROOF.md`, `MODEL.md`, `BOTH.md`, `RATE.md`); the four supplementary modified-prescription modules (`WINDOWS.md`, `DIAGONAL.md`, `GAUSSIAN.md`, `NONCONDON.md`) were not included in that independent review.

## Repository Layout

- `paper.pdf` (and `paper/main.pdf`, `paper/main.tex`): Compiled standalone manuscript uniting the negative proof, independent audit, and supplementary modified-cutoff modules.
- `RESULTS.md`: Detailed reading order and scope map.
- `PROOF.md`, `MODEL.md`, `BOTH.md`, `RATE.md`: Independently audited negative resolution of PC-90914.
- `audit/REVIEW.md`, `audit/SADDLE.md`, `audit/B.md`: Independent review of `PROOF.md`, `MODEL.md`, `BOTH.md`, `RATE.md`, continuum stationary-loop verification, and second-component derivation.
- `WINDOWS.md`, `DIAGONAL.md`, `GAUSSIAN.md`, `NONCONDON.md`: Supplementary modified-cutoff analysis (not covered by `audit/REVIEW.md`).
- `scripts/check.py`, `scripts/check_noncondon.py`: 65-digit `mpmath` convention and identity verification scripts (90 action comparisons to $4.95 \times 10^{-54}$; 120 mean/covariance checks to $1.55 \times 10^{-52}$ and 32 two-bounce identities to $1.71 \times 10^{-60}$).
- `trace/session_trace.jsonl` and `AI_TRAJECTORY.md`: Sanitized derivation trace and methodology summary.
- `CITATION.cff` and `SHA256SUMS`: Citation metadata and file integrity checksums.

## Reproduction

```bash
python3 -IB scripts/check.py
python3 -IB scripts/check_noncondon.py
```

Requires `mpmath`.
