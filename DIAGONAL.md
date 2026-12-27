# PC-90914. A positive result under a changed cutoff prescription

Sections 3–4 of PROOF.md disprove the requested universal statement. Here is a separate, constructive result for a class of analytic spin-boson baths when **both cutoffs are explicitly set equal**. This choice changes the question. The two individual leading formulas have vanishing relative errors for those baths, with no analytic continuation of a divergent time integral.

## 1. Model and formulas

Use PROOF.md and BOTH.md, including their definitions of \(A,B_0\) at finite cutoffs. Use fixed \(b=\beta h>0,\ h=\hbar\), real constant coupling \(\Delta\ne0\), \(D=\Delta/h\). Choose a prescribed product time \(p<0\), and put
\[
 L=b/2,\quad \ell(\omega)=\cosh((L-p)\omega),\quad c(\omega)=\cosh(L\omega).
\]
For any fixed \(a>0\) and sufficiently small fixed \(\sigma>0\), take
\[
 K(\omega)=\frac{a e^{-(\omega/\sigma)^2}}{\ell(\omega)-c(\omega)},\qquad
 J(\omega)=\frac\pi4\omega^2\sinh(L\omega)K(\omega),\qquad
 \epsilon=Q'(p).
\]
This gives an Ohmic density with a Gaussian tail. Since \(Q''<0\), the bias is strictly inverted and \(\tau_p=p\). The spectral density and bias are held fixed throughout the limit. The system-coordinate construction of MODEL.md works with the Gaussian extension in RATE.md. The density of the Stieltjes transform there and its derivative again decay exponentially at high squared frequency. In Sections 2–4 of PROOF.md and BOTH.md the same estimates hold because Gaussian decay absorbs every fixed exponential in frequency.

Write \(p_A=\tau_A\) for the four-bounce time in Section 2 of PROOF.md and let
\[
  S=Q(p)-\epsilon p,\qquad S_*=S_A(0,0,p_A),\qquad
  H_A=-S_A''(0,0,p_A),\quad H_2=-Q''(p),\quad d=Q''(0)-Q''(p).
\]
The double prime on \(S_A\) denotes its Hessian in the three arguments. It follows from the expressions there that \(H_A\succ0,\ H_2>0,\ d>0\). Each of the three imaginary integration directions at the four-bounce point gives a positive quadratic variation. At the two-bounce corner the direct times have mixed term \(d\,yr\) on the positive quadrant. The time Jacobian for that integral is \(i^2=-1\).

Define the modified components by
\[
 K_A=-\lim_{T\to\infty}A(T,T),\qquad
 K_B=\lim_{T\to\infty}(A(T,T)+B_0(T,T)).
\]
Then as \(h\downarrow0\),
\[
 \boxed{\,K_A\sim-\frac{D^4(2\pi h)^{3/2}}{2\sqrt{\det H_A}}e^{-S_*/h},\qquad
 K_B\sim-\frac{2D^4 h\log(1/h)}{d}\sqrt{\frac{2\pi h}{H_2}}e^{-S/h}\,} . \tag{1}
\]
Fixed units for action are understood inside the logarithm. Changing them contributes only a lower-order term. Both formulas follow directly from the exact Gaussian traces, which include the oscillator fluctuation factors after normalization. In particular \(S_*>S\). Indeed, writing \(w=z/2,\ v=(b-z)/2\),
\[
 S_A(0,0,z)-(Q(z)-\epsilon z)
       =2\int_0^\infty K(\omega)
                (\cosh(v\omega)-1)(\cosh(w\omega)-1)\,d\omega .
\]
At \(z=p\) this is positive. The four-bounce stationary point maximizes its strictly concave real phase in \(z\).

## 2. Convergent decomposition on the equal-cutoff triangles

In the \(A\) integral take \(z=p_A+it\), and in the \(B_0\) integral take \(z=p+it\). These shifts are made at finite cutoffs only. The phases are entire. Estimates (4) of PROOF.md and (2) of BOTH.md, uniform for bounded real shifts, justify each contour shift by a rectangle. The subtracted slopes remain unchanged. Suppress \(D^4\) temporarily and write the exact exponential in a triangle \(y\ge r\ge0\) as \(e^{-P/h}\), and its \(y\to\infty\) factor as \(e^{-P_\infty/h}\). For \(A\), evenness in both direct times gives the multiplier 2 on the triangle after the factor \(1/2\). For \(B_0\) use the multiplier \(-2\operatorname{Re}\). These phases are
\[
 \begin{array}{ll}
 P=S_A(iy,ir,p_A+it),&
 P_\infty=Q(w+ir)+Q(w-ir)-\epsilon z,\\
 P=S_B(iy,ir,p+it),&
 P_\infty=Q(ir)+Q(z-ir)-\epsilon z .
 \end{array}
\]
In the other triangle exchange \(y,r\), replace \(z\) by \(b-z\), \(\epsilon\) by \(-\epsilon\), and subtract the real constant \(\epsilon b\) from both transformed phases, using the original \(\epsilon\) in that constant. This follows from the exact symmetries and keeps the reference stationary action unchanged. The quantity \(\ell\) in the second case is unchanged by this substitution.

After subtracting the corresponding linear term and passing to equal infinite cutoffs, the contribution from each triangle, before its multiplier, equals
\[
 \int_{\mathbb R}dt\int_0^\infty dr\int_r^\infty dy
       [e^{-P/h}-e^{-P_\infty/h}]
     -\int_{\mathbb R}dt\int_0^\infty dr\ r e^{-P_\infty/h}.             \tag{2}
\]
For \(A\), the integral of its constant factor over all \(r,t\) is the corresponding slope before the factor \(D^{-4}\), as in Section 3 of PROOF.md. For \(B_0\) use the half-line real-part identity in BOTH.md. The constant-factor tails in \(r\) decay exponentially, so the finite subtraction leaves exactly the last integral. Absolute convergence of the difference follows from the next estimates.

In either triangle there are fixed \(C,c_1>0\) with
\[
 \begin{split}
 \operatorname{Re}P,\ \operatorname{Re}P_\infty &\ \ge c_1(|t|+r)-C,\\
 |\partial_r^j(P-P_\infty)|&\ \le C e^{-c_1 y}\qquad
          (j=0,1,2,\quad y\ge 4(1+|t|+r)).                           \tag{3}
 \end{split}
\]
The first estimate is the low-frequency estimate already used for the shifts, and for \(P_\infty\) it follows from its two factors. For the second, use the cosine kernel in (3) of PROOF.md or the cosine and sine kernels in (1) of BOTH.md, after multiplying by \(h\). The cosine kernels are even and the sine kernel is odd in frequency. Their poles at zero are removable, also after the indicated derivatives. Indeed the brackets vanish to order at least two there. The identity
\(\ell-c=2\sinh((b-p)\omega/2)\sinh(-p\omega/2)\)
gives a strip about the frequency axis free of other poles. Extend the Fourier integral to the full line and shift by a fixed small height \(\zeta>0\). Absolute integration on the shifted line costs at most \(C_\zeta e^{\zeta(|t|+r)}\), including derivatives, since the Gaussian absorbs all factors depending on the fixed real times. The oscillatory term supplies \(e^{-\zeta y}\), proving (3).

For use below, if both real phases on a region exceed a reference \(S_0\) by a fixed positive amount, that region contributes \(O(e^{-(S_0+\eta)/h})\) to the first integral of (2), for some \(\eta>0\). For \(y\le4(1+|t|+r)\) use the sum of moduli, with only polynomial volume in \((t,r)\). For larger \(y\) use
\[
       |e^{-P/h}-e^{-P_\infty/h}|
         \le h^{-1}|P-P_\infty|\,e^{-\min(\operatorname{Re}P,\operatorname{Re}P_\infty)/h}.
\]
In either case the first bound in (3) controls the infinite tails. The factor \(h^{-1}\) can be absorbed by decreasing \(\eta\). These arguments also prove convergence at fixed \(h\) without a gap.

## 3. The four-bounce component

Put \(W=\cosh(p_A\omega/2),\ V=\cosh((b-p_A)\omega/2)\), and write \(x=\cos(t\omega/2),\ Y=\cos(y\omega),\ R=\cos(r\omega)\). The real part of \(P-S_*\) is the integral of
\[
             2K\,[V(1-xR)+W(1-xY)-(1-YR)] .
\]
Both \(V,W>1\) at positive frequencies. The bracket is bounded below by
\((V-1)(1-xR)+(W-1)(1-xY)\), because \(1+YR\ge|Y+R|\). Its integral is positive except at \(t=y=r=0\). It has a uniform gap outside every neighborhood of the origin. In fact each integrated term is half the sum of cosine differences \(1-\cos\) at the two corresponding frequencies \(t/2\pm r\) or \(t/2\pm y\), against a strictly positive integrable weight. Each such function is positive off zero and has a positive limit at infinity.

The limiting phase \(P_\infty\) has a strict gap everywhere. This follows by letting \(y\to\infty\) in the preceding bound and also holds in the other triangle. Thus only a fixed neighborhood of the origin of the full three-time space contributes to leading order. Gaussian rescaling with the positive Hessian \(H_A\) now gives the first formula of (1).

## 4. Global control of the two-bounce phase

Use the second pair of phases in Section 2. For brevity write
\[
 Z=e^{iy\omega}+e^{-ir\omega}-e^{i(y-r)\omega},\qquad
 D_0(s,t)=1-\cos s-\cos t+\cos(s+t).
\]
Then \(|Z|^2=1+2D_0(y\omega,r\omega)\). Direct substitution into \(S_B\) gives
\[
 \operatorname{Re} P-S
 =\frac12\int_0^\infty K\ell\,|1-e^{it\omega}Z|^2\,d\omega
       -a\int_0^\infty e^{-(\omega/\sigma)^2}D_0(y\omega,r\omega)\,d\omega . \tag{4}
\]
The opposite triangle has the same identity with the sign of \(t\) reversed.

Set \(m(x)=\min(1,x)\) for \(x\ge0\), and \(s_1=\sigma y,\ s_2=\sigma r\). The last integral without its factor \(a\) is
\[
     \tfrac12\sigma\sqrt\pi
        [1-e^{-s_1^2/4}-e^{-s_2^2/4}+e^{-(s_1+s_2)^2/4}]
       \le C \sigma\,m(s_1)^2 m(s_2)^2 .
\]
This uses \(s_1,s_2\ge0\), which bounds the last exponential by the product of the preceding two. Conversely
\[
 |1-e^{it\omega}Z|\ge ||Z|-1|\ge |D_0(y\omega,r\omega)|/2
\]
since \(|Z|\le3\). For \(0<\sigma\le1\), on \(\omega=\sigma u,\ 1/2\le u\le1\) we have \(K\ell\ge c_2 a/\sigma^2\). Also
\[
 \int_{1/2}^1 D_0(s_1u,s_2u)^2\,du
                \ge c_3 m(s_1)^2m(s_2)^2
\]
for a universal positive constant \(c_3\). To see this use
\(D_0(v,w)=-4\sin(v/2)\sin(w/2)\cos((v+w)/2)\).
For \(s\le1\) the sine factor \(\sin(su/2)\) is at least a fixed multiple of \(s\). For \(s\ge1\), the subset where \(|\sin(su/2)|<\eta\) has length \(O(\eta)\) uniformly in \(s\), by counting periods. The same holds for the cosine factor when \(s_1+s_2\ge1\), and otherwise the cosine is bounded away from zero. Choosing a small fixed \(\eta\) proves the estimate on the complement of these exceptional sets.

Consequently, by taking \(\sigma\) sufficiently small depending only on \(b,p\), (4) gives
\[
      \operatorname{Re}P-S
        \ge \tfrac14\int_0^\infty K\ell\,|1-e^{it\omega}Z|^2\,d\omega
                       +c_4 m(\sigma y)^2m(\sigma r)^2 .             \tag{5}
\]
Here \(c_4>0\) may depend on the fixed bath. In a triangle \(y\ge r\ge0\), there is a uniform positive gap whenever \(r\ge\eta\), for each fixed \(\eta>0\). For any fixed \(\eta>0\), there is also a gap for \(|t|\ge\eta\), uniformly in \(y,r\). Indeed \(|Z-1|\le2|1-e^{-ir\omega}|\), with weighted \(L^2(K\ell)\) norm \(O(r)\), whereas the norm of \(1-e^{it\omega}\) is bounded below on \(|t|\ge\eta\), by restricting to a fixed compact positive frequency interval. Use this for small \(r\) and the preceding gap otherwise. The two-factor phase \(P_\infty\) has the same gaps, directly or by passing to the limit. In a neighborhood of \(r=t=0\) it has positive definite real quadratic part, since its factors have positive variations in \(r\) and \(t-r\).

## 5. The axes away from the corner

On \(r=0\), \(P=P_\infty=Q(p+it)-\epsilon(p+it)\). For fixed small \(\eta>0\) and all \(y\ge\eta\), the phase derivatives \(\partial_r P,\partial_r P_\infty\) have modulus bounded below when \(|t|,r\le\delta\) for some \(0<\delta<\eta\). Indeed at \(t=r=0\),
\[
 \operatorname{Im}\partial_r P
   =\int_0^\infty K\omega[\sinh((L-p)\omega)-\sinh(L\omega)]
                                     [\cos(y\omega)-1]\,d\omega .
\]
The integral is negative on \(y>0\) and has a negative limit at infinity. For the other triangle the bracket of hyperbolic sines changes but remains of one strict sign, with \(L-p\) replaced by \(p-L\). Derivatives through order two are bounded uniformly near the axis, by the integral expressions and the low-frequency cancellations. The same assertion follows for \(P_\infty\) by its formula.

In that neighborhood both phases have real part at least \(S+c_5(t^2+r^2)\) uniformly for \(y\ge\eta\). In (5) the final term bounds \(r^2\) there. The first term controls \(t^2\) in combination with this bound by the triangle inequality and \(\|Z-1\|_{L^2(K\ell)}=O(r)\). The two-factor phase has the stated positive quadratic part.

We show the first integral of (2) over \(y\ge\eta\) is \(O(h^{3/2}e^{-S/h})\). By the gaps of Section 4 and (3) we may localize smoothly to \(|t|,r\le\delta\). For each \(y,t\), integrate by parts once in \(r\) in each exponential, using a common smooth cutoff \(\chi\) equal to one near zero. The upper endpoint vanishes since \(y\ge\eta>\delta\). The lower boundary difference is
\[
 h e^{-[Q(p+it)-\epsilon(p+it)]/h}\chi(0,t)
       \left(\frac1{\partial_r P(0)}-\frac1{\partial_r P_\infty(0)}\right).
\]
The parenthesis is \(O(e^{-c_6 y})\) by (3), enlarging the constant for bounded \(y\). The interior terms are \(h\) times the difference of the exponentials multiplied by their respective \(\partial_r(\chi/\partial_r P)\) factors. The factors are bounded and their difference is \(O(e^{-c_6 y})\). Since \(P-P_\infty=0\) at \(r=0\), its size is \(O(r e^{-c_6 y})\) here. Thus the absolute interior integrand is bounded by
\[
         C e^{-c_6 y}(h+r)\exp[-(S+c_5(t^2+r^2))/h].
\]
Integration in \(r,t,y\), and in \(t,y\) for the boundary, proves the claim. The final integral of (2) is also \(O(h^{3/2}e^{-S/h})\) by its factor \(r\) and the quadratic and tail bounds for \(P_\infty\).

## 6. Leading contribution of the corner

On \(0\le r\le y\le\eta\), the subtracted \(P_\infty\) exponential alone has integral \(O(\eta h e^{-S/h})\), which would exceed the target size. We now exploit its oscillatory phase. At \(r=t=0\) its derivative in \(r\) is \(i[Q'(0)-Q'(p)]\ne0\), or the corresponding nonzero expression in the exchanged triangle. Localize to small \(|t|,r\), using the gaps for the rest. Integrate first in \(y\), giving the factor \(\eta-r\). Integration by parts in \(r\) as above bounds the resulting integral by \(O_\eta(h^{3/2}e^{-S/h})\). All cutoff derivatives are bounded independently of \(h\).

For \(P\) itself, take \(\eta\) sufficiently small and restrict also to \(|t|\le\eta\), paying an exponentially small error. Since the phase on either axis is the golden-rule phase exactly, Taylor expansion gives
\[
       P=S+H_2 t^2/2+d\,yr
             +O\big(|t|^3+yr(|t|+y+r)\big) .                          \tag{6}
\]
The real part of \(P-S\) is bounded below by \(c_7(t^2+yr)\) there. The opposite triangle has the same quadratic terms. Replacing the exponential by that of the displayed quadratic terms costs \(O_\eta(h^{3/2}e^{-S/h})\). Indeed use the error in (6) divided by \(h\), times \(e^{-(S+c_7(t^2+yr))/h}\), decreasing \(c_7\) if needed. Integrating the \(|t|^3\) and \(yr|t|\) terms gives \(O_\eta(h^2\log(1/h)e^{-S/h})\). For the other terms use \(y+r\le2y\) and
\[
                 \int_0^\eta\int_0^y y\,(yr/h)e^{-c_7yr/h}\,dr\,dy
                                    =O_\eta(h)
\]
by \(u=yr/h\). This proves the replacement.

The Gaussian in \(t\) integrates to \(\sqrt{2\pi h/H_2}\) up to exponentially small error. The remaining integral is
\[
      \int_0^\eta\int_0^y e^{-d yr/h}\,dr\,dy
       =\frac{h}{2d}\int_0^{d\eta^2/h}\frac{1-e^{-u}}u\,du
       =\frac{h}{2d}[\log(1/h)+O_\eta(1)].
\]
Restoring both triangles, \(D^4\), and the multiplier \(-2\operatorname{Re}\), gives the second expression in (1) for \(B_0\). Its coefficient is nonzero. Since \(S_*>S\), adding \(A\) does not change that equivalent. This completes the two separate relative estimates for the modified problem.
