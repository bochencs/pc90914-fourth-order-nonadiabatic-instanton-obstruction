# PC-90914. Nonconstant coupling along the reaction coordinate

Both the joint-limit obstruction and the constructive equal-cutoff result persist for nonconstant coupling to the actual transfer coordinate. Use the standard Gaussian density of GAUSSIAN.md and the one-coordinate realization in MODEL.md. The action, determinants, bias and times are unchanged. Write \(X\) for the reaction coordinate and
\[
             X^\ddagger=-\epsilon/(2F),\qquad X_{\rm A}=-F S(0),
\]
where \(S(0)\) in this line denotes the Stieltjes transform of MODEL.md. In the rest of this note \(S\) denotes an action. Take a real finite trigonometric polynomial \(\Delta(X)\), for instance \(d_0+d_1\cos(\nu X)\) with \(0<|d_1|<d_0,\ \nu>0\). Assume \(\Delta(X^\ddagger)\Delta(X_{\rm A})\ne0\).

* Sections 3 of PROOF.md and 1 of BOTH.md still apply. The two individual components and their sum have no joint limit. The actual population dynamics have the analytic small-coupling rate of RATE.md.
* Under the modified equal-cutoff prescription and the small-cutoff hypothesis of GAUSSIAN.md, both equivalents (1) of DIAGONAL.md hold with \(D^4\) replaced by \(\Delta(X^\ddagger)^4/h^4\).
* At the level of the second- and fourth-order thermal correlations, both cutoff statements extend to \(\Delta(X)=\Delta_0 e^{-\gamma X}\) for fixed real \(\gamma\), \(\Delta_0\ne0\). We make no assertion about the exact coupled dynamics in this unbounded case. An exponential off-diagonal potential can dominate a quadratic diagonal potential at infinity.

## 1. The exact amplitude at fixed contour times

Consider two or four alternating segments of total time \(b\), with durations \(s_i\). Pin a starting hop. Let \(S\) be the corresponding constant-coupling phase after division by the reactant partition factor. At each hop \(j\) define a tangent derivative \(D_j\) by adding time to its adjacent A segment and subtracting the same time from its adjacent B segment. For two segments both derivatives agree. At a hopping coordinate put \(\mathcal D_j=2FX_j+\epsilon\). This is the diabatic potential difference.

At positive real times, the normalized endpoint integral for the harmonic kernels is Gaussian. Include the displacement bias in the scalar phase, then normalize the remaining Gaussian to unit mass. Its means and covariances are
\[
       \mathbb E\mathcal D_j=D_j S,\qquad
       \operatorname{Cov}(\mathcal D_i,\mathcal D_j)=h\,V_{ij},
       \qquad
       V_{ij}=\begin{cases}
         -D_iD_jS,&i\ne j,\\
         -Q''(0),&i=j .
       \end{cases}                                                    \tag{1}
\]
For the mean, inserting \(H_{\rm A}-H_{\rm B}\) at the hop equals applying \(-hD_j\) to the trace before normalization by that trace. Two insertions at distinct hops give \(h^2D_iD_j\). This also holds when the chosen sides touch the same propagator, since the two copies of its Hamiltonian can be placed at the two ends. Subtracting the product of means gives the off-diagonal covariance. The diagonal variance is independent of the forces. In the unshifted harmonic thermal state it equals \(2F^2h\int\coth(b\omega/2)\,d\mu(\omega)/\omega=-hQ''(0)\), using the unit spectral measure of MODEL.md.

Write \(\Delta(X)=\sum_\nu d_\nu e^{i\nu X}\), allowing the single complex frequency \(i\gamma\) for the exponential insertion. For \(k=2,4\) the full normalized correlation equals \(h^{-k}e^{-S/h}\) times
\[
 {\cal A}_{k,h}=
 \sum_{\nu_1,\ldots,\nu_k}
   \left(\prod_{j=1}^k d_{\nu_j}\right)
   \exp\left[
        \frac{i}{2F}\sum_j\nu_j(D_j S-\epsilon)
        -\frac h{8F^2}\sum_{i,j}\nu_i\nu_j V_{ij}
       \right].                                                       \tag{2}
\]
This identity follows at positive times by the Gaussian characteristic function. It extends to complex times by the entire right hand side. For finite modes this is also obtained from Weyl operators at real physical times by continuity at the boundary of the positive-time domain. Products of exponential position insertions have finite Gaussian moments at all the fixed orders here. Taking the normalized continuum limit is legitimate since the derivatives in (1) are absolutely convergent frequency integrals at fixed times. The formal reorganization shift is that of MODEL.md.

The durations in \(S_A,S_B\) from the cited trace formulas are, respectively, in alternating A,B order
\[
 (v+u_0,w+u_1,v-u_0,w-u_1),\qquad
 (b-z-u_0,u_1,u_0,z-u_1).
\]
Both parametrize the entire fixed-sum time hyperplane by invertible affine maps. Hence at either saddle \(D_j S=0\) for every hop. Equation (2) gives
\[
                 {\cal A}_{k,h}=\Delta(X^\ddagger)^k+O(h)              \tag{3}
\]
there. In particular the zero lengths at the B corner present no singularity.

## 2. Bounds and disconnected factors

The function \(Q'\) is uniformly bounded on each vertical strip with bounded real parts, as are its higher derivatives. To check the first derivative, its cosine amplitude is integrable. The sine amplitude has only a constant times \(1/\omega\) at the origin. Subtract that coefficient times \(e^{-\omega^2}/\omega\), whose sine transform is bounded by integrating its Gaussian derivative. The remainder is integrable uniformly on the strip. Higher derivatives follow by absolute integration. Consequently (2) and each fixed order of its derivatives are bounded uniformly for \(0<h\le1\) on every such set of time strips.

For the A triangle \(y\to\infty\), the phase splits as
\[
               S_A=S_2(w+ir)+S_2(w-ir)+o(1),
               \qquad S_2(u)=Q(u)-\epsilon u .
\]
For the B triangle the arguments are \(ir,z-ir\). The errors and every fixed number of derivatives decay as \(O(e^{-c y})\) whenever \(y\ge4(1+|t|+r)\) on the paths of GAUSSIAN.md. This follows from the frequency shift in (3) of DIAGONAL.md. Every time derivative of the difference preserves the cancellation at frequency zero and adds at most polynomial frequency growth at infinity. In the split phases the two arguments are simply the two product segment lengths. Thus for a hop adjacent to product segment \(j\) its tangent derivative reduces to minus the derivative in that segment. Cross covariances between different product segments vanish in the limit. Formula (2) factors accordingly, with the same exponential error and derivative bounds. In the exchanged triangle use the two reactant lengths and the reverse two-segment trace. Its coupling function is the same function of the physical coordinate \(X\), and by cyclicity the normalized reverse trace is \(e^{-\epsilon b/h}f(b-u)\), where
\[
                     f(u)= h^{-2}{\cal A}_{2,h}(u)e^{-S_2(u)/h}.
\]

All slope arguments of PROOF.md and BOTH.md now apply to this \(f\). In particular (5) of PROOF.md holds with \(D^2\) replaced by \(\Delta(X^\ddagger)^2/h^2\). At zero time \(h^2 f(0)=\Delta(X_{\rm A})^2+O(h)\), since both hops coincide in thermal equilibrium on A. Thus \(H_B'(0)=2k_2 f(0)\ne0\), and the ratio \(H'(0)/H_B'(0)\) is still exponentially small. This proves failure of all three joint limits.

## 3. The equal-cutoff formulas

The contour shifts at finite cutoffs are valid by the uniform strip bounds. In the triangle differences of DIAGONAL.md multiply each exponential by its own amplitude from (2) or its disconnected limit. In (3) there, both amplitude differences and their first two derivatives satisfy the same exponential bounds at large \(y\). The estimate for the exponential difference then applies after adding the separate term \(({\cal A}-{\cal A}_\infty)e^{-P_\infty/h}\). All estimates with a strict action gap are unchanged. On the deformed contours in GAUSSIAN.md the shifts remain bounded and the amplitudes are holomorphic.

In Section 5 of DIAGONAL.md replace \(\chi\) in each integration by parts by its product with the corresponding amplitude. First derivatives remain uniformly bounded. Differences of corresponding amplitudes and derivatives are \(O(e^{-c y})\) there, also at the axis. The stated bounds on the boundary and interior integrals follow unchanged. The \(P_\infty\) term at the corner is treated in the same way.

For the active A saddle the usual Gaussian rescaling uses (3). At the B corner the amplitude is
\[
              \Delta(X^\ddagger)^4+O(h+|t|+y+r).
\]
The integrated error against the local bound \(e^{-c(t^2+yr)/h}\) on \(0\le r\le y\le\eta\) is \(O_\eta(h^{3/2})\). Indeed \(\int_0^\eta\int_0^y y e^{-cyr/h}dr\,dy=O_\eta(h)\), while the \(h+|t|\) terms cost \(O_\eta(h^2\log(1/h))\). The logarithmic leading coefficient is therefore multiplied by precisely \(\Delta(X^\ddagger)^4\), as claimed.

## 4. Analytic population rate for bounded trigonometric coupling

For clarity we verify the extra estimates needed in RATE.md. A finite sum of position Weyl operators with real frequencies is bounded. Expand the hop on each path into this finite sum. Each selected frequency \(\nu_j\) gives a position factor at its physical hop time, in addition to the displacement from translating the diabats to the common origin. Weyl multiplication contributes single-hop phases of modulus one, independent of the absolute time. An adjoint reverses the corresponding frequency sign. The resulting vector at each positive oscillator frequency \(\omega\), in the mass-weighted spectral measure \(\mu\) of MODEL.md, has the form
\[
    e^{i\omega t_j}\left[
        \sigma_j \frac{\sqrt2 F}{\sqrt h\,\omega^{3/2}}
             + i\nu_j \sqrt{\frac{h}{2\omega}}\right] .
\]
Here \(\sigma_j\) has the two opposing signs within every pair, up to the common sign convention. This follows from the translation distance \(2F/\omega^2\) and the oscillator position variance. The pure translation part reproduces the measure of PROOF.md.

For the real quadratic form in (8) of PROOF.md the translation sum includes \(-i\omega\widehat\xi(\omega)\). Thus, after removing constant factors, the total vector sum has the form
\[
        \omega^{-1/2}\left(c_1\widehat\xi(\omega)
                          +c_2\sum_j\nu_j e^{i\omega t_j}\right).
\]
The thermal weight after taking this square is proportional to \(J(\omega)\coth(b\omega/2)\,d\omega\). Its even continuation has an exponentially decaying Fourier transform, by the same strip shift as in RATE.md. The additional squared term in the damping is nonnegative. Each mixed term between one hop and \(\xi\) is bounded by a constant times the \(L^1\) norm of that transform because \(|\xi|\le1\). Summing costs at most \(C l\). This keeps (9) of PROOF.md, for every subset of intervals as needed for the forest interpolation.

Between two distinct intervals, the real quadratic-form interactions are now interval-interval, interval-point, or point-point integrals of the same exponentially decaying kernel. For the imaginary Weyl phases the pure translation terms are unchanged. The new translation-position terms involve the cosine transform of a constant multiple of \(J(\omega)/\omega\), since one coefficient is imaginary. The position-position terms involve the sine transform of a constant multiple of \(J(\omega)\). These transforms decay exponentially by the even Gaussian and its derivative. Thus (2) of RATE.md holds for each choice of hop frequencies. All finite-mode single-hop Weyl phases have continuum limits by the same integrability. Summing choices replaces the constant per hop by at most \(\sum|d_\nu|/h\). The chronology, forest summation, conservation and resolvent arguments then apply without change, with the two-time traces of Section 2 giving the positive rates. This proves the assertion on the physical relaxation rate.

If desired one may add the same independent bound coordinate with strictly convex potential \(x^2+x^4\) on both diabats, leaving \(\Delta\) a function of \(X\). This gives smooth anharmonic potentials with a common spectator coordinate. Its normalized trace cancels exactly. It does not address genuinely coupled anharmonic dynamics in the modified equal-cutoff problem.
