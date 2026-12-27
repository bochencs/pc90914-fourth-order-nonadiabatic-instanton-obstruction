# PC-90914. A convergent replacement for independent windows

This note gives an explicit repair for the rectangular cutoffs in the smooth examples. It also specifies exactly which cutoff paths agree with the equal-cutoff prescription. Use the notation of PROOF.md and BOTH.md. For the rate expansion in DIAGONAL.md, GAUSSIAN.md and NONCONDON.md take \(f\) to be the actual normalized two-hop correlation, including its coupling factors.

Consider either raw integral before subtracting the two slopes, using \(Y=T_0,\ R=T_1\). Work on the positive quadrant and integrate out \(t\). For the first choose
\[
       F(y,r)=2\int_{\mathbb R} C(y,r,t)\,dt.
\]
The factor is \(4/2\) by the two direct-time symmetries. For a nonconstant common coupling the symmetries follow by reversing the cyclic trace in a real coordinate basis and rotating the labels. Equivalently one may sum the four signed quadrants with weight \(1/2\). For the second bracket in BOTH.md choose
\[
       F(y,r)=-2\operatorname{Re}\int_{\mathbb R}G(y,r,t)\,dt.
\]
In both cases define
\[
 f_1(r)=\lim_{y\to\infty} F(y,r),\quad f_2(y)=\lim_{r\to\infty}F(y,r),
 \qquad H_i(u)=\int_0^u f_i(x)\,dx,\quad h_i=H_i(\infty).
\]
The explicit disconnected factors are
\[
\begin{array}{lll}
 \text{first}& f_1(r)=2\int_\mathbb R f(z/2+ir)f(z/2-ir)\,dt,
    & f_2(y)=2e^{\epsilon b/h}\int_\mathbb R f_-(v+iy)f_-(v-iy)\,dt,\\
 \text{second}& f_1(r)=-2k_2\operatorname{Re} f(ir),
    & f_2(y)=-2e^{\epsilon b/h}k_{\rm b}\operatorname{Re} f_-(iy).
\end{array}
\]
Here \(z=\tau+it,\ v=(b-z)/2,\ f_-(u)=e^{-\epsilon b/h}f(b-u)\). Thus \((h_1,h_2)=(k_2^2,k_2 k_{\rm b})\) for the first choice and its negative for the second.

For the smooth compact cutoff in PROOF.md, and for the Gaussian and analytic examples in the other notes,
\[
                 F(y,r)-f_1(r)-f_2(y)\ \in L^1([0,\infty)^2).         \tag{1}
\]
Indeed on \(y\ge r\ge0\) the term \(f_2(y)\) decays exponentially in \(y\). For \(F-f_1\), before integration in \(t\) both exact and disconnected integrands decay exponentially in \(r+|t|\). When \(y\le4(1+r+|t|)\) this already gives integrability. For larger \(y\), equations (3) of DIAGONAL.md and (2) of NONCONDON.md with the accompanying amplitude bounds give exponential decay in \(y\) of the difference for the analytic cutoffs. For the smooth compact cutoff the Fourier kernels extend smoothly across zero by parity and the cancellations in the phases. Taylor's formula with integral remainder bounds each \(j\)-th frequency derivative of the kernel in \(L^1\) by \(C_{j,h}(1+r+|t|)^{j+3}\). Integrating by parts twice in frequency against the full-line Fourier exponential gives \(O_h((1+r+|t|)^5/y^2)\) for the phase difference. Interpolating the exponentials bounds their difference by this quantity times \(C_h e^{-c_h(r+|t|)}\). This is integrable. The other triangle is identical after reversing the two factors. This proves (1) at every fixed \(h>0\).

Consequently the **finite-window subtraction**
\[
     \int_0^Y\int_0^R F(y,r)\,dr\,dy -Y H_1(R)-R H_2(Y)
\]
has a joint limit \(C_*\) equal to the integral of (1). For the original subtraction the precise expansion is
\[
   \int_0^Y\int_0^R F(y,r)\,dr\,dy -Y h_1-R h_2
   =C_*+Y[H_1(R)-h_1]+R[H_2(Y)-h_2]+o(1) .
\]
The remainder tends to zero uniformly as \(\min(Y,R)\to\infty\). Both terms in square brackets decay exponentially in their arguments. On \(Y\ge R\) the second product tends to zero automatically, so the first product tending to zero is necessary and sufficient for agreement with \(C_*\). On \(R\ge Y\) the roles reverse. In particular, all paths with \(\log(\max(Y,R))=o(\min(Y,R))\) yield \(C_*\), including equal cutoffs.

The constructive formulas in the other notes therefore also hold under this replacement with independently growing windows. This modification requires subtracting the actual disconnected correlations at finite windows. The original problem specifies only their infinite-window slopes. For the merely continuous rough example of MODEL.md the proof of (1) does not apply, and the divergence at equal cutoffs persists under the replacement because the two correction products there vanish.
