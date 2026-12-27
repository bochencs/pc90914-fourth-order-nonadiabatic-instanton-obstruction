# AI Derivation and Verification Summary (PC-90914)

## Models and Environment
- **AI models and settings**: GPT-6 series.
- **Computational verification**: Python 3 (`mpmath` at 65-digit precision) checking finite-mode stationary loop actions (`scripts/check.py`) and non-Condon Gaussian hopping identities (`scripts/check_noncondon.py`).

## Workflow and Audit Scope
1. **Negative Resolution (`PROOF.md`, `MODEL.md`, `BOTH.md`, `RATE.md`)**: Constructed an explicit smooth Gaussian spin-boson counterexample (with physical relaxation rate analytic in squared coupling) showing that both fourth-order components and their sum diverge under the unrestricted independent two-cutoff limit, plus a continuous Ohmic counterexample failing even for equal cutoffs.
2. **Independent Audit (`audit/REVIEW.md`, `audit/SADDLE.md`, `audit/B.md`, `scripts/check.py`)**: Independently audited `PROOF.md`, `MODEL.md`, `BOTH.md`, and `RATE.md` against the PC-90914 problem statement and Trenins–Richardson (arXiv:2202.08874v2), verified continuum saddle nondegeneracy and second-component cancellation, and ran 90 high-precision finite-mode comparisons (`4.95e-54` max scaled error).
3. **Supplementary Modified-Cutoff Modules (`WINDOWS.md`, `DIAGONAL.md`, `GAUSSIAN.md`, `NONCONDON.md`, `scripts/check_noncondon.py`)**: Analyzed modified finite-window subtractions, small-cutoff analytic/Gaussian leading equivalents, and bounded trigonometric non-Condon coupling. These supplementary positive modules were **not** part of the independent review in `audit/REVIEW.md`; their convention identities were checked via `scripts/check_noncondon.py` (`120` mean/covariance checks to `1.55e-52` and `32` two-bounce identities to `1.71e-60`).

## Trace
`trace/session_trace.jsonl` preserves a chronological, sanitized record of the key derivation, audit, and verification steps for PC-90914.
