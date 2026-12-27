# PC-90914. Explicit realization with one system coordinate

This supplement checks the literal system-plus-bath representation in case (i), in addition to the spin-boson example allowed in the question. It also gives a direct construction for Section 4 of PROOF.md.

## 1. A continuous density for the equal-cutoff example

Take the smooth cutoff \(g_0\) of Section 4 strictly positive on \((-2,2)\). In place of the uniform boundedness principle there, choose integers \(T_j\) increasing with \(T_1>2^{12}\), \(T_{j+1}>T_j^4\) and \(\log T_j>j^3\). On positive frequencies set
\[
       a_j(x)=j^{-1}\chi_j(x)\sin(T_jx),\qquad a=\sum_{j\ge1}a_j .
\]
Take \(0\le\chi_j\le1\) smooth, supported on \([T_j^{-3/4},T_j^{-1/2}]\), equal to one on \([2T_j^{-3/4},T_j^{-1/2}/2]\), and \(\|\chi_j'\|_\infty\le C T_j^{3/4}\). These follow by scaling a smooth step at each end. Supports are disjoint and \(a\) is continuous with \(a(0)=0\). When choosing each \(T_j\), also require
\[
                |L_{T_j}(a_1+\cdots+a_{j-1})|\le1
\]
by the Riemann–Lebesgue lemma. The new contribution to the sine integral obeys
\[
 L_{T_j}(a_j)\ge j^{-1}\int_{2T_j^{1/4}}^{T_j^{1/2}/2}
               \frac{\sin^2 u}{u}\,du
           \ge \frac{\log T_j}{8j}-O(1/j).
\]
The future tail has absolute contribution at most \(T_j T_{j+1}^{-1/2}\). Thus the Dirichlet integrals are unbounded above.

Moreover \(x a_j(x)\) has supremum at most \(T_j^{-1/2}\) and Lipschitz constant at most \(C' T_j^{1/2}\). The minimum of the oscillation bound and Lipschitz bound gives a common Hölder bound of exponent \(1/2\). Since the supports are disjoint and the functions vanish at their endpoints, \(x a(x)\) satisfies the same bound up to a factor two. Consequently both the smooth first choice and the explicit second choice of Section 4 give a continuous positive \(J(x)=x g(x)\) on \(0<x<2\), zero outside the band, with a Hölder extension of exponent \(1/2\) by zero at the ends. The parameter \(b\) is fixed before defining the density.

## 2. Reaction-coordinate transformation

Choose \(F>0\) so that
\[
             d\mu(x)=\frac{2x J(x)}{\pi F^2}\,dx
\]
has mass one. On the real space \(L^2(\mu)\) let \(K\) denote multiplication by \(x^2\), and let \(e\) be the constant unit vector one. This \(K\) is the oscillator stiffness operator. Take equal unit masses and diabatic potentials
\[
     \tfrac12\langle Q,KQ\rangle+F\langle e,Q\rangle,\qquad
     \tfrac12\langle Q,KQ\rangle-F\langle e,Q\rangle-\epsilon.
\]
Their symmetric force density in normal modes gives exactly \(J\), since the spectral density in the convention of Eq. (E.2) is \(\pi F^2 d\mu(x)/(2x\,dx)\). Both partition factors cancel except for the bias. Their relative reorganization energy is \(2F^2\langle e,K^{-1}e\rangle=\Lambda\), with the inverse understood as a quadratic form. These equalities can equally be taken in the finite-mode approximation before the continuum limit.

Use \(X=\langle e,Q\rangle\) as the finite system coordinate. In \(e\oplus e^\perp\) write
\[
             K=\begin{pmatrix}a&h^*\\h&B\end{pmatrix}.
\]
This is a harmonic system with potentials \(a X^2/2\pm FX\) and bias on the second surface, coupled bilinearly by \(X\langle h,Q_\perp\rangle\) to a common harmonic bath. The bare curvatures are positive. The relaxed curvature after completing the bath square will be positive as well. The mass-weighted change of coordinates is orthogonal, hence preserves the kinetic term. The seam is \(X=-\epsilon/(2F)\). At the seam with relaxed bath, the forces from the two gradients are parallel with the product gradient larger in magnitude, by \(\epsilon>\Lambda\).

To check the residual bath define
\[
 S(z)=\langle e,(K-z)^{-1}e\rangle
      =\int_0^4\frac{J(\sqrt t)}{\pi F^2(t-z)}\,dt,\qquad
 U(z)=\langle h,(B-z)^{-1}h\rangle=a-z-S(z)^{-1}.
\]
The second equality follows from the Schur complement. The density in \(S\) is Hölder continuous of exponent \(1/4\) after extension by zero on the real line. Thus its Cauchy transform has continuous upper boundary values, with imaginary part \(J(\sqrt t)/F^2\) on \([0,4]\). For a direct verification, subtract the value of the density at the evaluation point on a fixed symmetric neighborhood. The remaining integrand is bounded by a constant times \(|u|^{-3/4}\) at separation \(u\). The constant part gives the imaginary boundary term by integration, and the outer integral is continuous. The same bounds give uniform convergence on compact sets.

The function \(S\) has no zero on that boundary. Its imaginary part is positive in the open band, and the endpoint values \(S(0)>0,\ S(4)<0\) are finite by the Hölder bound. Outside the band the integrand has one sign. Hence \(U\) also has continuous upper boundary values. By integrating the Poisson kernel against a compactly supported test function, the spectral measure of \(B\) at \(h\) has density \(\operatorname{Im}U(t+i0)/\pi\), with no singular part. It follows that the residual system-bath spectral density is
\[
      J_{\rm bath}(x)=\operatorname{Im}U(x^2+i0)
                     =\frac{J(x)}{F^2|S(x^2+i0)|^2}.
\]
The factor here follows from transforming \(t=x^2\) back to oscillator frequencies and multiplying the force measure by \(\pi/(2x)\). This density is continuous, supported on \([0,2]\), and Ohmic with positive coefficient \(g(0)/(F^2 S(0)^2)\). Also \(a-U(0)=1/S(0)>0\), as required for the relaxed curvature. This construction stays within the finite-system, bilinearly coupled continuum of case (i).
