# PC-90914. Standard Gaussian bath under equal cutoffs

This supplement extends (1) of DIAGONAL.md to the conventional Gaussian
\[
                   J(\omega)=\eta\omega e^{-(\omega/\sigma)^2},
                   \qquad \eta>0 .
\]
Use that note's \(b>0,\ p<0,\ \epsilon=Q'(p)\), and hold the bath and bias fixed as \(h\to0\). The result holds for all sufficiently small positive cutoffs \(\sigma\), depending on \(b,p\). Multiplying the entire density and bias by a common factor leaves this small-cutoff condition unchanged.

The original joint-limit counterexample still applies. The change to equal cutoffs is essential. We prove the separate asymptotic equivalents of the modified components. The only new step is a contour deformation near a long-time axis of the second integral. At the other axis it has the opposite sign.

## 1. Frequency scaling and the real-contour estimate

Retain all notation of DIAGONAL.md. Its Sections 1–3 hold with the indicated \(J\), including the first equivalent in (1). For the Fourier bound (3) there, the kernel \(K\) has a double pole at zero and no other poles in a fixed narrow strip. The same cancellations remove the double pole. The shifted Gaussian dominates the real-time factors. The remaining issue is the two-bounce integral.

We may divide all actions by the fixed positive factor \(\eta\) when deriving bounds. Put
\[
     U=\sigma t,\qquad Y=\sigma y,\qquad R=\sigma r,\qquad
     m(x)=\min(1,|x|).
\]
On either triangle take \(0\le R\le Y\) after exchanging variables if necessary. In the second triangle \(U\) may have the opposite sign, which does not affect the estimates. Write \(D_0,Z,\ell,c\) as in (4) of DIAGONAL.md. Then
\[
 \operatorname{Re}P-S
    =\frac12\int_0^\infty K\ell\,|1-e^{it\omega}Z|^2\,d\omega
          -\sigma\int_0^\infty W_\sigma(v)D_0(Yv,Rv)\,dv,              \tag{1}
\]
where \(W_\sigma(v)=K(\sigma v)(\ell(\sigma v)-c(\sigma v))\). There are positive constants \(C,w_0\) independent of \(0<\sigma\le1\) such that
\[
             |W_\sigma(v)-w_0e^{-v^2}|\le C\sigma^2 v^2e^{-v^2/2}
                        \quad(v\ge0).                               \tag{2}
\]
Indeed \(K(x)=4e^{-(x/\sigma)^2}/(\pi x\sinh(Lx))\) in these units. The remaining quotient \(4(\ell(x)-c(x))/(\pi x\sinh(Lx))\) is smooth even with positive constant term. The difference from this term is bounded by \(C x^2e^{C x}\) on \(x\ge0\).

Take a fixed sufficiently small \(\eta_0>0\). For \(Y\le\eta_0\), the second term of (1) is bounded below by \(c_0\sigma YR\) at all sufficiently small \(\sigma\). The Gaussian integral evaluated in DIAGONAL.md is \(-\sqrt\pi YR/4+O(\eta_0^2 YR)\) for \(0\le R\le Y\le\eta_0\), by Taylor expansion with the two axes factored out. The error from (2) is \(O(\sigma^2 YR)\) before multiplication by \(\sigma\). Here we used \(|D_0(Yv,Rv)|\le C YR v^2\). This gives the desired real-contour estimates on \(Y\le\eta_0\): the \(YR\) term bounds \(R^2\), and the square in (1) then controls \(m(U)^2\) by the triangle inequality on \(1/2\le v\le1\).

For \(Y\ge\eta_0\), the first term of (1) is bounded below by
\[
                        \frac{c_1}{\sigma}[m(R)^2+m(U)^2].            \tag{3}
\]
In fact the same trigonometric bound on \(1/2\le v\le1\) as in Section 4 of DIAGONAL.md gives \(c_2m(Y)^2m(R)^2/\sigma\). On that interval \(K(\sigma v)\ell(\sigma v)\ge c_3/\sigma^2\). Also \(\|1-e^{iUv}\|_{L^2([1/2,1])}\ge c_4 m(U)\) by Taylor expansion, positivity and the limit at infinity. The error \(\|Z-1\|\) on that interval is at most \(C m(R)\). Combining gives (3).

The Gaussian part of the subtracted integral in (1) is at most \(C\sigma m(R)^2\). By (2) and \(|D_0(Yv,Rv)|\le C m(R)(1+v)\), its error is at most \(C\sigma^3m(R)\). Consequently
\[
               \operatorname{Re}P-S
                  \ge\frac{c_5}{\sigma}[m(R)^2+m(U)^2]-C\sigma^3m(R)
                     \qquad(Y\ge\eta_0).                            \tag{4}
\]
The last linear term could dominate at small \(R\). We handle it before taking \(h\to0\).

## 2. Local deformation in the shorter direct time

In the first triangle the axis derivative is
\[
 -\operatorname{Im}\partial_r P(y,0,0)
     =\int_0^\infty K\omega[\sinh((L-p)\omega)-\sinh(L\omega)]
                                  (1-\cos(y\omega))\,d\omega .
\]
In the exchanged triangle the sign is reversed and \(L-p\) is replaced by \(p-L\) in the sinh. In both cases the modulus is at least \(c_6\sigma\) uniformly on \(Y\ge\eta_0\). Restrict to \(1/2\le\omega/\sigma\le1\), where the multiplier of \(1-\cos\) has fixed sign and modulus bounded below. The integral of \(1-\cos(Yv)\) on this band has a positive infimum for \(Y\ge\eta_0\). The same bound holds for \(P_\infty\) at \(r=t=0\) by passing to the limit. Each second derivative with respect to \(r,t\) is \(O(\sigma)\) uniformly in real \(y,r,t\) and for \(|\operatorname{Im} r|\le1\), since the differentiated kernel has two frequency factors and a bounded real shift. Therefore for sufficiently small \(\sigma\) the axis sign and at least half the lower bound persist throughout
\[
             0\le r\le 2\sigma,\qquad |t|\le\sigma,\qquad
                       |\operatorname{Im} r|\le 2\sigma^3
\]
where the first inequality applies to the real part.

Use (2) of DIAGONAL.md. For \(Y\ge\eta_0,\ |U|\le\sigma^2\) deform the \(r\) path from \(0\) to \(y\) to
\[
              r\longmapsto r\ \mathord{\pm}\ i\sigma^2 r\,\chi(r/\sigma).
\]
Here \(\chi\) is smooth, takes values in \([0,1]\), equals one on \([0,1]\) and vanishes on \([2,\infty)\). Use plus in the first triangle and minus in the exchanged one. No deformation is made for other \(y,t\). Both endpoints are unchanged for small \(\sigma\) since \(y\ge\eta_0/\sigma\). For each fixed \(y,t\), the difference of exponentials is entire in \(r\), so Cauchy's theorem applies exactly before the infinite \(y\) integration. Retain the path Jacobian \(1\pm i\sigma^2[\chi(r/\sigma)+(r/\sigma)\chi'(r/\sigma)]\). The independent last integral of (2) there stays on the real line.

Along this deformation the real parts of both phases increase by at least \(c_7\sigma^3 r\chi(r/\sigma)=c_7\sigma^2 R\chi(r/\sigma)\). This follows by differentiating vertically and using the axis sign. In the region \(R\le\sigma^2,\ |U|\le\sigma^2\), the gain dominates the last term of (4). Outside this region, for \(Y\ge\eta_0\),
\[
               m(R)^2+m(U)^2\ge\sigma^2 m(R).
\]
Hence (4) already gives at least \(c_5[m(R)^2+m(U)^2]/(2\sigma)\) there. This proves the uniform estimate
\[
                 \operatorname{Re}P-S\ge
                      c_8[m(R)^2+m(U)^2]/\sigma
                   \quad(Y\ge\eta_0)
\]
on the chosen paths. The same estimate holds for \(P_\infty\) by the axis limit, or by its real-axis bound and the nonnegative vertical increment.

## 3. Completing the asymptotics

Now hold \(\sigma\) fixed. The Fourier difference bounds and the linear real-part growth at large \(|t|+r\) in (3) of DIAGONAL.md persist after the bounded deformation. For the Fourier bound, shifted \(r\) only changes factors by exponentials of bounded real shifts in frequency. For the growth estimate the changed region has \(r,|t|\le2\sigma\). Integration over the real path parameters, including the bounded Jacobian, is absolutely convergent for the difference of exponentials. This validates the pointwise contour change in Section 2.

The global gaps and near-axis quadratic estimates required in Section 5 of DIAGONAL.md now hold on the deformed paths. For \(Y\le\eta_0\) use Section 1 here, with \(yr\ge r^2\) and \(yr\ge\eta r\) when \(y\ge\eta>0\). For \(Y\ge\eta_0\) use Section 2. The nonzero axis derivative is unchanged up to multiplication by the path Jacobian. For the integration by parts take the localization radius less than \(\sigma/2\). Then at fixed \(y,t\) each deformed piece in that neighborhood is linear in \(r\), with constant Jacobian. The argument integrates by parts only in \(r\), so no derivatives across the \(y,t\) choice of contours are needed. Bounds on first and second derivatives of the phase differences are preserved. The corner \(0\le r\le y\le\eta\) is unchanged for small fixed \(\eta\). Accordingly Sections 5–6 of DIAGONAL.md give both equivalents in its equation (1), including the stated logarithmic coefficient. The distinction between this modified prescription and the original joint limit remains as in PROOF.md.
