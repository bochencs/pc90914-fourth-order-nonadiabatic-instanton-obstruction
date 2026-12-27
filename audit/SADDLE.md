# PC-90914. Stationary loops in the continuum

This note verifies nondegeneracy for the examples in [MODEL.md](../MODEL.md). It allows signed segment times and collapsed segments. Use that file's \(K,\mu,F,e,X\), and write \(\nu\) for frequency. All claims refer to a loop with one hop pinned in time.

## Energy space and seam

Write \(H=L^2(d\mu)\) and let \(E\) be the completion of \(H\) in the norm \(\|\nu Q\|_H\). This is the natural static energy space. By the Ohmic assumption,
\[
 S_0=\int \nu^{-2}d\mu=S(0)<\infty,\qquad
 \int\nu^{-4}d\mu=\infty.
\]
In particular \(X=\int Q\,d\mu\) is continuous on \(E\), and the relaxed configuration at given \(X\) is \(Q=X/(\nu^2 S_0)\). This follows from equality in Cauchy–Schwarz. This configuration belongs to \(E\), and its truncations at positive infrared cutoffs converge to it in \(E\). At the minimum-energy crossing \(X=-\epsilon/(2F)\), the two gradients, acting on finite kinetic displacements, are
\[
                KQ\pm Fe=F(-\epsilon/\Lambda\pm1)e,\qquad
                \Lambda=2F^2S_0.
\]
Thus the specified inequalities hold.

## A nonsingular choice of endpoint variables

Consider \(m\) cyclic segments with signed real times \(a_j\) of sum \(b>0\). At frequency \(\nu\) a segment has potential \(\nu^2 q^2/2+\sigma Fq+c_\sigma\) with \(\sigma=+1,-1\) on A,B respectively, \(c_+=0,\ c_-=-\epsilon\). The measure \(\mu\) has unit mass. Write
\[
 D_a=\operatorname{sech}(\nu a),\qquad T_a=\tanh(\nu a)/\nu.
\]
The type-two generating function for the Euclidean flow, with incoming position \(q\) and outgoing velocity \(p'\), is
\[
 W_a(q,p')=D_a qp'-\tfrac12\nu^2T_a q^2+\tfrac12T_a p'^2
    -\sigma F\left(T_a q+\frac{1-D_a}{\nu^2}p'\right)
    +\frac{F^2(a-T_a)}{2\nu^2}-a c_\sigma.                    \tag{1}
\]
Indeed \(p=\partial_q W_a,\ q'=\partial_{p'}W_a\) give the flow of \(\dot q=p,\ \dot p=\nu^2q+\sigma F\). The constant follows by translating \(q\) by \(\sigma F/\nu^2\) and integrating the shifted potential constant. Equivalently \(q'p'-W_a\) evaluated on a segment is \(\int_0^a (\dot q^2/2+V)\,ds\), directly by integration by parts. At \(a=0\) this is the identity map with \(W_0=qp'\).

Take \(q_j=Q+v_j,\ v_1=0\), with \(u=\nu Q,\ v_2,\ldots,v_m,\ p_1,\ldots,p_m\) in \(H\). The loop action is
\[
 {\cal S}=\int\sum_j [q_{j+1}p_{j+1}-W_{a_j}(q_j,p_{j+1})]\,d\mu .         \tag{2}
\]
Keep the indicated difference together. Its two mixed terms combine to
\((v_{j+1}-v_j)p_{j+1}+(1-D_{a_j})q_jp_{j+1}\).
All quadratic coefficients in the chosen variables are bounded and extend continuously to zero frequency. The linear coefficient involving \(u\) is \(O(1/\nu)\) in \(H\). Also \(a-T_a=O(\nu^2)\). These bounds persist under time derivatives locally in real \(a_j\). Thus (2) is smooth even when a segment collapses.

At each \(\nu>0\), stationarity in positions and velocities gives exactly the cyclic matching equations of the flow. The homogeneous Hessian has trivial kernel because the multipliers of the combined linearized flow are \(e^{\pm b\nu}\), both distinct from one. At \(\nu=0\) the limiting quadratic part in the chosen variables is
\[
             \frac b2u^2+\sum_j\left[(v_{j+1}-v_j)p_{j+1}
                                      -\frac{a_j}2p_{j+1}^2\right].
\]
In its kernel \(u=0\), all velocities agree, and \(v_{j+1}-v_j=a_j p_{j+1}\). Summing the last equation gives \(bp_1=0\), hence all variables vanish. By continuity on the compact frequency band, the matrix inverse is uniformly bounded. This proves invertibility of the fixed-time Hessian on the product Hilbert space. It also proves existence and uniqueness of a stationary loop with finite action at each choice of times. The internal segment solutions follow by the flow. In particular \(\nu^2 Q\in H\) and the velocities stay in \(H\).

## Elimination and the reduced saddle

For positive segment times complete the square in the finite oscillator Gaussian kernels. Their Hessians are independent of the forces. With all forces zero the trace is the unshifted partition function for total time \(b\), independent of the partition into segments. Hence the force-dependent exponent is the stationary loop action. Normalizing by the A partition function subtracts the all-A stationary action. The resulting phase is exactly the phase in Eqs. (E.3)–(E.4) of the reference used in [PROOF.md](../PROOF.md). In finite modes the same identity extends by real analyticity to arbitrary real signed times of sum \(b\). Formula (2) and its invertible Hessian ensure that there are no exceptional times on this real hyperplane. Passing to the continuum is legitimate by the preceding uniform bounds, since the stationary action density is \(O(1+\nu^{-2})\), integrable against \(\mu\). One may first truncate the infrared and then take ordinary quadratures.

The Hessian in the free times after eliminating the matching variables is the Schur complement of the invertible fixed-time Hessian. Section 2 of PROOF.md gives its nonsingular entries. Thus the full matching and time equations have isolated nondegenerate solutions, including the two-bounce corner of the B phase. For a direct check of the joining condition, differentiation of (1) in \(a\) gives the Euclidean Hamiltonian on the segment. Stationarity under all redistributions of the fixed total time forces the Hamiltonians to agree. At every switch the velocities agree, so the potentials agree as well.

## Gaussian ultraviolet cutoff

For the separate example in [RATE.md](../RATE.md) the support is unbounded. The low-frequency proof is unchanged. At \(\nu\ge1\) use \(q_j,p_j\) directly and take each in
\[
 {\cal X}=\bigcap_{n\ge1} L^2([1,\infty),e^{2n\nu}\,d\mu).
\]
Work with the matching equations given by the gradient relative to the \(d\mu\) pairing. Their linearization and its inverse preserve \({\cal X}^{2m}\) continuously. This states nondegeneracy for the matching equations and excludes Jacobi fields. No uniform inverse in the unweighted kinetic norm at high frequency is needed.

Here are the bounds. Any matrix multiplier growing at most as \(C e^{C\nu}\) acts continuously on \({\cal X}\). Functions with this growth belong to \({\cal X}\) because the measure has a Gaussian tail. The coefficients in (1) and each of their time derivatives satisfy such bounds locally uniformly in signed times. To invert the Hessian at fixed times set the linearized gradients to \(r_{q_j},r_{p_j}\). With the affine forces dropped this is the recurrence
\[
 \binom{q_{j+1}}{p_{j+1}}
 =
 U(a_j)\binom{q_j}{p_j-r_{q_j}}+\binom{r_{p_{j+1}}}{0},\qquad
 U(a)=\begin{pmatrix}
 \cosh(\nu a)&\sinh(\nu a)/\nu\\
 \nu\sinh(\nu a)&\cosh(\nu a)
 \end{pmatrix}.
\]
The cyclic condition requires inversion of \(I-U(b)\). Its determinant is \(2-2\cosh(\nu b)\), and its inverse has norm \(O_b(1+\nu)\) on \(\nu\ge1\). All other factors are finite products and sums of \(U(a_j)\). They and every fixed order of their time derivatives grow by at most an exponential on compact sets of times. This proves the claimed inverse bounds. It also gives the unique stationary variables and all their time derivatives with the same growth, so the continuum limit in the elimination proof is justified by Gaussian domination at infinity. The finite-dimensional time Schur complement and the isolation argument still apply.
