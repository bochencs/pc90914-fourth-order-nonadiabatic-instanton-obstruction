# PC-90914. Combining the B integrals before the limit

Use [PROOF.md](../PROOF.md) and its notation. The first component already rules out the requested pair of relative errors. This note checks the second component independently, including a possible change of prescription.

Write \(C_B(y,r,t)=c_{4B}(iy,ir,\tau+it)/Z_{\mathrm A,0}\). Let \(A(Y,R)\) be the subtracted bracket in Section 3 of that file. The proposed second component has two limits. Suppose instead we put the terms inside one limit, writing
\[
 B(Y,R)=A(Y,R)+Yk_2^2+Rk_2 k_{\rm b}
             -2\operatorname{Re}\int_0^Ydy\int_0^Rdr\int_{\mathbb R}dt\,C_B(y,r,t).
\]
The minus sign comes from the two differentials. **This joint limit too fails**, even for smooth density. In contrast, for the compactly supported examples the combined diagonal limit \(B(T,T)\) exists.

## Uniform estimates

Equation (E.4b) and the symmetry of \(Q\) give
\[
 S_B=Q(z+iy)+Q(ir)+Q(iy)+Q(z-ir)-Q(z+iy-ir)-Q(iy+ir)-\epsilon z.
\]
As in Section 2 of PROOF.md, removing bounded real shifts in the real part costs \(O(1)\). The remaining integrand has the factor
\[
 G_B=\tfrac12|1-e^{ir\omega}+e^{i(r+y)\omega}-e^{i(y+t)\omega}|^2 .
\]
For \(y,r\ge0\),
\[
 \frac2\pi\int_0^\infty G_B\,\omega^{-2}d\omega
   =|t+y|+|t-r|-|t+y-r|\ \ge\ \max(|t|,\min(y,r)).
\]
Indeed outside \([-y,r]\) the result is \(|t|\). Inside it is \(\min(2r-t,2y+t)\). The same low-frequency bound as before yields
\[
 |C_B|\le C e^{-c\max(|t|,\min(y,r))}.
\]
The following factorization uses \(X=b/2-z,\ L=b/2\):
\[
 C_B=f(ir)f(z-ir)\exp R_y,\qquad
 R_y=\int_0^\infty(k_c\cos(y\omega)+k_s\sin(y\omega))\,d\omega.
\]
For \(P=\cosh,\sinh\) set
\[
 {\cal D}P=P(X\omega)+P(L\omega)-P((X+ir)\omega)-P((L-ir)\omega).
\]
Then \(k_c=(K/h){\cal D}\cosh,\ k_s=(-iK/h){\cal D}\sinh\). Both are integrable at fixed \(t,r\) by cancellation. Thus \(R_y\to0\) at each fixed \(t,r\).

## Joint limit

For fixed \(R>0\) dominated convergence and averaging give
\[
 \lim_{Y\to\infty} B(Y,R)/Y=H(R)-2 k_2\operatorname{Re}\int_0^R f(ir)\,dr.
\]
The right side is real analytic. Its derivative at zero is
\[
 4\int_{\mathbb R}f(\tau_p+ix)^2 dx-2D^2 k_2 ,
\]
since \(H'(0)=2\int f((\tau+it)/2)^2 dt\) and we may shift the contour. The ratio of the first term to \(2D^2 k_2\) is asymptotic to
\[
 \sqrt2\exp\!\left[(\epsilon\tau_p-Q(\tau_p))/h\right]\longrightarrow0.
\]
This follows by the same Gaussian estimate as (5), with a doubled phase in the first term. Strict convexity of \(\epsilon u-Q(u)\) gives a strictly negative minimum at \(\tau_p\). Thus at each sufficiently small \(h\) the slope is nonzero for arbitrarily large \(R\). The sequence argument in Section 3 of PROOF.md applies. The extra bracket alone also lacks a joint limit, since its slope at \(R=0\) is \(k_2^2\).

## Equal cutoffs

For the compact support examples let \(m=\omega^2K\) as in (7). In the triangle \(0\le r\le y\le T\) the constant term in the extra integral gives
\[
 -2\operatorname{Re}\int_0^T (T-r)k_2f(ir)\,dr
      =-Tk_2^2+\text{constant}+o(1).
\]
The Taylor bounds, with fixed real parts and \(P_0=1+|t|+r\), are
\[
 k_c=\frac{m}{h}ir(z-ir)+O_h(m\omega^2 P_0^4),
 \qquad k_s=O_h(m\omega P_0^3).
\]
Indeed \(X^2+L^2-(X+ir)^2-(L-ir)^2=2ir(z-ir)\), and the linear sinh terms cancel. Plancherel for the two transforms now bounds \(\int_0^\infty |R_y|^2dy\) by a polynomial in \(P_0\). Both the constant integrand and \(C_B\) decay exponentially in \(r+|t|\) on this triangle. Thus the integral of the remainder of order two and higher converges absolutely as in Section 4 of PROOF.md.

Integrating the linear term in \(y\) gives the factors \((\sin(T\omega)-\sin(r\omega))/\omega\) and \((\cos(r\omega)-\cos(T\omega))/\omega\). The \(k_s\) term and the error in \(k_c\) have integrable coefficients after division by \(\omega\), against the exponential \(f(ir)f(z-ir)\). They hence give finite limits. In the remaining term the lower endpoint is bounded by \(r\), while the upper endpoint allows extending \(r\) to infinity at exponentially small cost times \(T\). Its coefficient multiplying \(\int m\sin(T\omega)\,d\omega/\omega\) is
\[
 -\frac2h\operatorname{Re}\int_0^\infty ir f(ir)\,dr
                    \int_{\mathbb R}(z-ir)f(z-ir)\,dt=-M^2/h.
\]
Here the inner integral equals the real constant \(M\), and the remaining half-line real part equals \(M/2\). On the opposite triangle swap \(y,r\), replace \(z\) by \(b-z\) and \(\epsilon\) by \(-\epsilon\), and multiply by \(e^{\epsilon b/h}\). The constant term then gives \(-Tk_2 k_{\rm b}+O(1)\) with convergent remainder, and the second coefficient equals \(-e^{\epsilon b/h}M_-^2/h\). Together these exactly cancel the two terms in (7). Accordingly the diagonal failure in Section 4 concerns the separate limits in the question and the first component. It does not establish a divergence of the combined diagonal B component.
