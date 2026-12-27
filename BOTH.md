# PC-90914. Combining the two cutoff expressions

This note uses the notation and the spectral densities of PROOF.md. Even combining the two integrals **before** sending the rectangular cutoffs to infinity does not give a joint limit for either separate component or their sum. The equal-cutoff behavior differs, as shown below.

Write \(A(T_0,T_1)\) for the subtracted first expression in that proof. Write \(B_0(T_0,T_1)\) for the second bracket, excluding \(A\). Thus at finite cutoffs the two proposed physical components are \(-A\) and \(A+B_0\), and their sum is \(B_0\). Set
\[
 G(y,r,t)=D^4 e^{-S_B(iy,ir,z)/h},\qquad
 B_0=k_2^2T_0+k_2 k_{\rm b}T_1
      -2\operatorname{Re}\int_0^{T_0}dy\int_0^{T_1}dr\int_{\mathbb R} G(y,r,t)\,dt .
\]
The minus sign comes from \(i^2=-1\).

## 1. All three joint limits fail

As \(y\to\infty\) at fixed \(r,t\), \(G\to f(ir)f(z-ir)\). More precisely, by (1) and the expression of \(S_B\),
\[
 \begin{split}
 G &=f(ir)f(z-ir)e^R,\qquad
 R=\int_0^\infty\big[k_c(\omega)\cos(y\omega)+k_s(\omega)\sin(y\omega)\big]\,d\omega ,\\
 k_c&=\frac{K(\omega)}h
      [\cosh(a\omega)+\cosh(c\omega)-\cosh((a+ir)\omega)-\cosh((c-ir)\omega)],\\
 k_s&=-\frac{iK(\omega)}h
      [\sinh(a\omega)+\sinh(c\omega)-\sinh((a+ir)\omega)-\sinh((c-ir)\omega)],
 \qquad a=b/2-z,\quad c=b/2 .
 \end{split}                                                        \tag{1}
\]
Both coefficients are integrable. For \(k_c\) the bracket is \(O(\omega^2)\) at zero, and for \(k_s\) it is \(O(\omega^3)\). Apply the Riemann–Lebesgue lemma.

A uniform decay estimate for \(y,r\ge0\) is
\[
          |G(y,r,t)|\le C \exp[-c_0\max(|t|,\min(y,r))].              \tag{2}
\]
Indeed removing the real shifts in \(\operatorname{Re}S_B\) costs only a bounded amount. With \(H(x)=1-\cos(x\omega)\) the multiplier of \(K(\omega)\cosh(b\omega/2)\) then becomes
\[
   H(t+y)+H(r)+H(y)+H(t-r)-H(t+y-r)-H(y+r).
\]
It equals \(\tfrac12|1-e^{ir\omega}+e^{i(r+y)\omega}-e^{i(y+t)\omega}|^2\). Therefore the same low-frequency comparison as in Section 2 of PROOF.md applies. Its integral against \(\omega^{-2}d\omega\) equals \(\pi/2\) times
\[
                   |t+y|+|t-r|-|t+y-r| .
\]
For \(-y\le t\le r\) this equals \(y+r-|t+y-r|\), at least \(\max(|t|,\min(y,r))\). Outside that interval it equals \(|t|\). This proves (2).

Dominated convergence for fixed \(T_1=R_1\) and averaging in \(y\) yield
\[
 \lim_{T_0\to\infty}B_0(T_0,R_1)/T_0
        = k_2^2-H_B(R_1),\qquad H_B(R_1)=2k_2\operatorname{Re}\int_0^{R_1} f(ir)\,dr .
\]
The inner integral in \(t\) of \(f(z-ir)\) is \(k_2\). Together with Section 3 of PROOF.md the three slopes of \(-A,A+B_0,B_0\) are therefore
\[
              k_2^2-H(R_1),\qquad H(R_1)-H_B(R_1),\qquad k_2^2-H_B(R_1).
\]
All are real analytic in \(R_1\). The outer two are nonzero at zero. For the middle one,
\[
         H'(0)=4\int_\mathbb R f(\tau_p+it)^2\,dt,\qquad
         H_B'(0)=2k_2 D^2 .
\]
Put \(S=Q(\tau_p)-\epsilon\tau_p>0\), positive by strict concavity and comparison with time zero. The same Laplace estimate as in (5) of PROOF.md gives \(H'(0)/H_B'(0)\sim\sqrt2\, e^{-S/h}\). Thus for all sufficiently small \(h\) the two derivatives differ. Choose arbitrarily large \(R_1\) outside the discrete union of the three zero sets, then \(T_0\) sufficiently large. In this way all three quantities become unbounded in magnitude along one common sequence with both cutoffs tending to infinity. This argument works also with the Gaussian density of RATE.md.

## 2. Equal cutoffs

For either compactly supported example, the same analysis as in (7) of PROOF.md gives
\[
 B_0(T,T)=C'_h-\frac{M^2+e^{-\epsilon b/h}(b k_2-M)^2}{h}
                      \int_0^\infty m(\omega)\frac{\sin(T\omega)}{\omega}\,d\omega
                +o(1).                                              \tag{3}
\]
We include the details of the signs, since the two proposed components have different behavior under this change of prescription.

On \(0\le r\le y\le T\), the constant term \(f(ir)f(z-ir)\) supplies \(-Tk_2^2\) and a finite constant after multiplying by \(-2\operatorname{Re}\). This uses \(\operatorname{Re}\int_0^\infty f(ir)\,dr=k_2/2\) and exponential tails. The nonlinear remainder in (1) is absolutely integrable by (2) and Plancherel as in PROOF.md. Indeed both kernels have \(L^2\) norms bounded by a polynomial in \(|t|+r\) by Taylor expansion. The linear sine term is integrable after the \(y\) integration in the sense that \(k_s/\omega\) is bounded by a fixed polynomial in \(|t|+r\) on the finite frequency band. Its oscillatory upper boundary tends to zero, leaving a finite constant. The lower boundary at \(y=r\) in the cosine term also gives a finite constant.

For the upper boundary of the cosine term use
\[
          k_c(\omega)=\frac{m(\omega)}h\,ir(z-ir)
                     +O_h\big(\omega^2m(\omega)(1+|t|+r)^4\big).
\]
After division by \(\omega\) the error is integrable against the exponentially decaying factor. The leading coefficient uses
\[
   -2\operatorname{Re}\int_0^\infty dr\int_\mathbb R dt\,
               ir f(ir)(z-ir) f(z-ir)=-M^2 ,
\]
by the shift identity and conjugation. On \(0\le y\le r\le T\), replace \(z\) by \(b-z\), exchange \(y,r\), use \(f_-\), and multiply by \(e^{\epsilon b/h}\). This symmetry follows directly from \(S_B\) and \(Q(u)=Q(b-u)\). It gives the other constant slope and the term \(-e^{\epsilon b/h}M_-^2\) in (3).

Consequently \(A+B_0\) has a finite equal-cutoff limit even for the rough example of MODEL.md, since the oscillatory coefficients cancel. But \(-A\) and \(B_0\) are unbounded along the same equal-cutoff sequence there. For smooth cutoff the sine integral converges and all three equal-cutoff limits exist. These observations do not change the failure of the original joint limits.
