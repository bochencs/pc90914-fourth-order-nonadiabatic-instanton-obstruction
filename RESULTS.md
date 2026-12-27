# PC-90914. Scope and reading order

## Original statement

The original two-cutoff prescription fails on an expressly included smooth Gaussian spin-boson example. Both cutoff parameters must go to infinity. Their relative growth is unrestricted. At each sufficiently small \(h=\hbar>0\), the two separate proposed components and their sum can all be made unbounded along the same sequence. The population dynamics in the Gaussian example nevertheless have a physical relaxation rate analytic in the squared coupling near zero. Thus the requested universal pair of relative-error estimates is impossible.

The key calculation is [PROOF.md](PROOF.md), Sections 1–3. Fixing the transverse window \(R\) and sending the other length \(Y\) to infinity leaves a slope \(H(R)-k_2^2\). The real analytic \(H\) vanishes at zero but tends to the strictly positive \(k_2^2\). It cannot equal its limit on a whole final interval. Choosing arbitrarily large \(R\) with nonzero slope and then sufficiently large \(Y\) proves the failure of the joint limit.

* [MODEL.md](MODEL.md), Section 2, realizes the normal-mode example as a finite reaction coordinate with bilinear coupling to a continuous Ohmic bath.
* [RATE.md](RATE.md) uses the Gaussian cutoff explicitly and proves the stronger physical rate assertion. [PROOF.md](PROOF.md), Section 5, gives the leading kinetic limit for compact support as well.
* [BOTH.md](BOTH.md), Section 1, proves the simultaneous failure for the two components and their sum, including combination before taking limits.
* [SADDLE.md](audit/SADDLE.md) verifies the stationary matching equations with signed and collapsed segments in the continuum. The reduced phase derivatives are in [PROOF.md](PROOF.md), Section 2.
* [PROOF.md](PROOF.md), Section 4, and [MODEL.md](MODEL.md), Section 1, give a second example with merely continuous Ohmic density. The first component fails even with equal cutoffs. The leading kinetic limit holds. Analyticity of the full physical rate is asserted only for the separate Gaussian example. [BOTH.md](BOTH.md), Section 2, explains the cancellation in the combined second component on the diagonal.

The initial independent review [REVIEW.md](audit/REVIEW.md) covers PROOF, MODEL, BOTH and RATE. [B.md](audit/B.md) gives a separate derivation for the second component.

## Modified prescription and additional results

These results concern a change to the long-time definition. They are not needed to rule out the original universal claim.

1. [WINDOWS.md](WINDOWS.md) gives a finite-window subtraction for which the joint limit exists on the stated smooth examples. It quantifies the two path-dependent errors of the original subtraction. All subexponential window imbalances, including equal windows, give the same answer for these smooth spectra.
2. [DIAGONAL.md](DIAGONAL.md) gives two separate leading equivalents with relative errors tending to zero, for one class of analytic Ohmic densities at sufficiently low fixed cutoff. The first is a three-dimensional Gaussian saddle. The second has a nonzero logarithmic factor from a mixed corner.
3. [GAUSSIAN.md](GAUSSIAN.md) proves the same equivalents for the ordinary Gaussian \(J(\omega)=\eta\omega e^{-(\omega/\sigma)^2}\) with sufficiently small fixed cutoff \(\sigma>0\). The proof adds a local complex deformation along the shorter time when the other is long.
4. [NONCONDON.md](NONCONDON.md) extends the obstruction and the modified-cutoff formulas to bounded nonconstant trigonometric coupling in the transfer coordinate, nonzero at the seam and initial minimum. The leading four-hop factor is \(\Delta(X^\ddagger)^4\). The finite-order correlation calculation also covers exponential insertions, without asserting stability of the fully coupled exponential Hamiltonian.

The positive results leave genuinely coupled anharmonic dynamics and arbitrary spectra under modified definitions open. They have not been included in the initial independent review above.

## Source and checks

Checked against the official PC-90914 problem statement and proposal #7889 (including its second revision specifying the two separate relative errors, subtractions, and Gaussian cutoff benchmark). The second revision explicitly asks for separate relative errors, specifies the two subtractions, and names the Gaussian cutoff as a benchmark. The primary formula reference is G. Trenins and J. O. Richardson, *Nonadiabatic instanton rate theory beyond the golden-rule limit*, arXiv:2202.08874v2, Eqs. (36), (41), (E.2)–(E.4).

From this directory run the following local checks.

~~~sh
python3 -IB scripts/check.py
python3 -IB scripts/check_noncondon.py
~~~

The first compares stationary loop actions in two coordinate descriptions. The second compares the hopping means and covariances from endpoint Gaussian elimination with the duration derivatives in NONCONDON, in 120 tests. It also checks 32 frequencywise identities for the real part of the second phase. The finite tests check conventions. All continuum and cutoff arguments are analytic.
