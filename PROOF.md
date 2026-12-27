# PC-90914. The subtracted time integrals need not have the required limits

The requested approximation with separate relative errors does not exist on the stated domain. There are two distinct obstructions, both in the harmonic spin-boson case included under (i).

* For a smooth compactly cut off Ohmic density, the displayed **joint limit** defining the first regularized component fails. The subtraction uses the infinite-window slope even when the other window is finite.
* Replacing the joint limit by **equal time cutoffs** still fails for some of the allowed continuous Ohmic densities. After the constant slopes cancel, the residual contains a Fourier integral that need not converge.

All couplings below are constant, real and nonzero. Both examples have a finite positive golden-rule rate, a weak-coupling kinetic limit, fixed negative product time, and isolated nondegenerate reduced instanton saddles. The first obstruction already suffices for the literal question. The second identifies a further regularity issue for a possible change to the definition. Neither result rules out a theory with different subtractions and stronger hypotheses.

## 1. Model and exact phases

Use the displaced harmonic bath with equal frequencies on the two diabats and product energy shift \(-\epsilon\). We use the spin-boson conventions of Trenins and Richardson, *Nonadiabatic instanton rate theory beyond the golden-rule limit*, arXiv:2202.08874v2, Eqs. (36), (41), (E.1a), (E.2)–(E.4). Write \(b=\beta\hbar>0\), \(h=\hbar\), \(D=\Delta/h\) and fix \(b,\Delta\). Use
\[
 J(\omega)=\omega g(\omega),\quad g(0)>0,\quad
 K(\omega)=\frac{4J(\omega)}{\pi\omega^2\sinh(b\omega/2)},\qquad
 Q(u)=\int_0^\infty K(\omega)
       [\cosh(b\omega/2)-\cosh((b/2-u)\omega)]\,d\omega .                \tag{1}
\]
In the first example choose \(g\ge0\) even, smooth, equal to one near zero and supported in \([-2,2]\). In the second example it will be continuous with the same support. Only positive frequencies are used. Then \(Q\) is entire by cancellation at zero, \(Q(b-u)=Q(u)\), and \(Q''(u)<0\) on the real axis. Choose
\[
             \epsilon>Q'(0)=\frac4\pi\int_0^\infty J(\omega)/\omega\,d\omega
                    =\Lambda .
\]
Thus the free energy shift \(-\epsilon\) is in the strictly inverted regime. In ordinary mass-weighted coordinates these are smooth shifted quadratics with equal curvatures. For example the system coordinate can be taken along the displacement, with the others forming a linearly coupled harmonic bath. We use the explicitly included Condon spin-boson benchmark and its normalized continuum correlations.

Set
\[
 f(u)=D^2 e^{(\epsilon u-Q(u))/h},\qquad z=\tau+it,\quad w=z/2,\quad v=(b-z)/2 .
\]
We may fix \(0<\tau<b\). Let \(y=t_0,\ r=t_1\) and \(C(y,r,t)=c_{4A}(iy,ir,z)/Z_{\mathrm A,0}\). The exact expression is \(C=D^4\exp[-S_A(iy,ir,z)/h]\), with
\[
 \begin{aligned}
 S_A(u_0,u_1,z)
 &=Q(v+u_0)+Q(v-u_0)+Q(w+u_1)+Q(w-u_1)\\
 &\quad-Q(b/2-u_0-u_1)-Q(b/2-u_0+u_1)-\epsilon z .
 \end{aligned}                                                       \tag{2}
\]
Pair the coshes in (1). This gives the exact factorization
\[
 \begin{split}
 C(y,r,t)&=F(t,r)\exp R(y;t,r),\qquad F(t,r)=f(w+ir)f(w-ir),\\
 R(y;t,r)&=\int_0^\infty k(\omega;t,r)\cos(y\omega)\,d\omega,\qquad
 k(\omega;t,r)=\frac2h K(\omega)[\cosh(w\omega)-\cos(r\omega)] .
 \end{split}                                                        \tag{3}
\]
For fixed \(t,r\) the kernel belongs to \(L^1\cap L^2\). Therefore \(C(y,r,t)\to F(t,r)\) as \(|y|\to\infty\). There is a second exact factorization upon swapping \(y,r\), using \(v\) instead of \(w\), and replacing \(F\) by
\[
 F'(t,y)=e^{\epsilon b/h} f_-(v+iy)f_-(v-iy),\qquad
 f_-(u)=D^2 e^{(-\epsilon u-Q(u))/h}=e^{-\epsilon b/h} f(b-u).
\]
Indeed (2) is invariant under the swap and \(z\mapsto b-z\) except for its bias term. The forward rate is \(k_2=\int_{\mathbb R}f(c+it)\,dt\), independent of bounded real shifts \(c\), and the backward rate is \(k_{\rm b}=e^{-\epsilon b/h}k_2\).

## 2. Absolute estimates and the saddles

Here and below decay constants can depend on the fixed \(h>0\). Real shifts in bounded intervals change \(\operatorname{Re}Q(ix)\) by a bounded amount, uniformly in real \(x\), by the cosh difference in (1). For purely imaginary argument,
\[
 \operatorname{Re}Q(ix)=\int_0^\infty K(\omega)\cosh(b\omega/2)(1-\cos(x\omega))\,d\omega.
\]
The multiplier dominates \(c/\omega^2\) on a fixed neighborhood of zero. Thus \(|f(c'+ix)|\le C_1 e^{-c_1|x|}\) on each bounded strip, by the integral of \((1-\cos(x\omega))/\omega^2\). This proves the shift claim by rectangular contours.

There is also a uniform estimate
\[
 |C(y,r,t)|\le C_2\exp[-c_2\max(|t|/2,\min(|r|,|y|))].                \tag{4}
\]
To see this, put \(x=t/2\). Removing all real shifts in the real part of (2) costs only a bounded amount. The remaining integrand is \(K\cosh(b\omega/2)\) times
\[
 G=2[1-\cos(x\omega)\cos(r\omega)-\cos(x\omega)\cos(y\omega)
                       +\cos(r\omega)\cos(y\omega)] .
\]
This is nonnegative since \(1+ab\ge |a+b|\) for \(a,b\in[-1,1]\). Restrict to small frequencies, bound the multiplier below by \(c/\omega^2\), then extend that lower-bound integral to infinity at bounded cost. By product-to-sum,
\[
 \int_0^\infty G\,\omega^{-2}d\omega
 =\pi[\max(|x|,|r|)+\max(|x|,|y|)-\max(|r|,|y|)]
 \ge\pi\max(|x|,\min(|r|,|y|)).
\]
This proves (4), including at unequal cutoffs.

The golden-rule saddle \(\tau_p\) solves \(Q'(\tau_p)=\epsilon\). It is unique, strictly negative and independent of \(h\), with \(Q''(\tau_p)<0\). In particular the bias can be fixed at \(Q'(-b/4)\). On the shifted line the real part of \(Q(\tau_p+it)-Q(\tau_p)\) is the integral of \(K\cosh((b/2-\tau_p)\omega)(1-\cos(t\omega))\). It vanishes only at zero, grows at least linearly at infinity and is positive quadratic to leading order at zero. Taylor expansion and Gaussian rescaling, with exponential decay away from the saddle, give
\[
 \begin{split}
 k_2 &\sim D^2 e^{(\epsilon\tau_p-Q(\tau_p))/h}
                          \sqrt{2\pi h/(-Q''(\tau_p))},\\
 M &:=\int_{\mathbb R}(c+it) f(c+it)\,dt,\qquad M/k_2\longrightarrow\tau_p .
 \end{split}                                                        \tag{5}
\]
Both integrals are real by complex conjugation, and \(M\) is also independent of \(c\). Thus \(k_2>0,\ M\ne0\) at every sufficiently small \(h\).

For completeness, the stationary four-bounce point in (2) has \(u_0=u_1=0\) and \(z=\tau_A<0\), where \(Q'(\tau_A/2)-Q'((b-\tau_A)/2)=\epsilon\). The left side decreases strictly from infinity to \(\Lambda\) as \(z\) increases to zero. The Hessian is diagonal there. Its entries are \(2[Q''(v)-Q''(b/2)]\), \(2[Q''(w)-Q''(b/2)]\) and \([Q''(w)+Q''(v)]/2\), all negative. For the second phase, Eq. (E.4b) gives
\[
 S_B=Q(b-z-u_0)+Q(u_1)+Q(u_0)+Q(z-u_1)
            -Q(z+u_0-u_1)-Q(u_0+u_1)-\epsilon z .
\]
At the two-bounce corner \(u_0=u_1=0,\ z=\tau_p\), the \(z\) entry is \(Q''(\tau_p)\). Both mixed derivatives with \(z\) vanish. The other two diagonal entries vanish and the off-diagonal entry is \(Q''(\tau_p)-Q''(0)<0\). Thus the reduced saddle is nondegenerate. These checks concern the exact phases after the harmonic coordinates have been integrated out. For each oscillator the homogeneous matching problem around a full loop has multipliers \(e^{\pm b\omega}\ne1\), independent of the splitting into signed time segments. Hence no extra oscillator zero mode is hidden in the elimination. At a zero-length segment the adjacent endpoints coincide by the identity propagator.

## 3. Failure of the stated joint limit

Let \(A(T_0,T_1)\) be the bracket in the definition of \(\widetilde k_{4A}^{\rm reg}/Z_{\mathrm A,0}\), including both subtractions. With \(T_1>0\) fixed, (3), (4), dominated convergence and Cesàro averaging give
\[
        \lim_{T_0\to\infty}\frac{A(T_0,T_1)}{T_0}
                   =H(T_1)-k_2^2,\qquad
 H(R)=\int_{-R}^R dr\int_{\mathbb R}dt\,F(t,r).                       \tag{6}
\]
The factor \(1/2\) in Eq. (36a) cancels the two ends of the \(y\) interval. As \(R\to\infty\), the variables \(x_\pm=t/2\pm r\) have absolute Jacobian one, so \(H(R)\to k_2^2\).

The function \(H\) is real analytic on the entire real axis. Indeed \(F(t,r)\) is entire in \(r\) and decays exponentially as \(|t|\to\infty\), uniformly for \(r\) in each compact complex set by the strip estimate. But \(H(0)=0\) and \(k_2>0\). Consequently \(H(R)\ne k_2^2\) for arbitrarily large \(R\). For each integer \(j\) take such an \(R_j>j\) and then \(S_j>j\) large enough that \(|A(S_j,R_j)|>j\), possible by (6). This contradicts a finite joint limit as \(T_0,T_1\to\infty\).

In particular the issue persists for the smooth density of Section 1. The infinite-window factorization is true. Its use as a uniform subtraction over independently growing rectangles is the failing step. Since the exact first component is undefined, no approximation can satisfy the two requested relative-error limits on the specified class.

## 4. Even equal cutoffs need additional assumptions

This section addresses the alternative interpretation \(T_0=T_1=T\). Use a continuous \(g\) as in Section 1. All preceding steps through (6) still apply. Set
\[
        m(\omega)=\omega^2 K(\omega)=\frac{4\omega g(\omega)}{\pi\sinh(b\omega/2)}.
\]
We show that for a finite constant \(C_h\),
\[
 A(T,T)=C_h+\frac{M^2+e^{-\epsilon b/h}(b k_2-M)^2}{h}
                 \int_0^\infty m(\omega)\frac{\sin(T\omega)}{\omega}\,d\omega
                 +o(1) .                                            \tag{7}
\]
All asymptotics in this section take \(T\to\infty\) at fixed \(h\).

Split the square into \(|r|\le|y|\) and its complement, ignoring their common boundary. On the first triangle pair use (3). Its constant term, with \(C\) replaced by \(F\), gives
\[
 \int_{|r|\le T}(T-|r|)F(t,r)\,dt\,dr
        =Tk_2^2-\int |r|F(t,r)\,dt\,dr+o(1).
\]
The error estimate follows from exponential tails. The nonlinear remainder \(F(e^R-1-R)\) is absolutely integrable on the infinite triangle pair. Indeed
\[
 |F(e^R-1-R)|\le \tfrac12|R|^2\max(|F|,|C|).
\]
On this region the maximum decays exponentially in \(|t|+|r|\) by (4). Plancherel for the cosine transform bounds the integral of \(|R|^2\) in \(y\) by \(O_h((1+|t|+|r|)^4)\). This follows from (3), compact support and the second-order Taylor bound
\[
             |\cosh(w\omega)-\cos(r\omega)|\le C_b \omega^2(|w|^2+r^2)
\]
on the support. Here the real part of \(w\) is fixed.

The linear term after integrating \(y\) is
\[
 \int_{|r|\le T} F(t,r)\int_0^\infty k(\omega;t,r)
             \frac{\sin(T\omega)-\sin(|r|\omega)}{\omega}\,d\omega\,dt\,dr .
\]
The second sine gives a finite limit since \(|\sin(|r|\omega)|/\omega\le|r|\). For the first sine extend \(r\) to the whole line at cost \(o(1)\), using the bound \(T\) and exponential decay. Now
\[
 k(\omega;t,r)=\frac{m(\omega)}h(w^2+r^2)
           +O_h\big(\omega^2 m(\omega)(1+|t|+|r|)^4\big).
\]
After integration against \(F\), the remainder divided by \(\omega\) is integrable. Its sine transform tends to zero. The leading coefficient is
\[
         \int F(t,r)(w^2+r^2)\,dt\,dr=M^2
\]
because \(w^2+r^2=(w+ir)(w-ir)\) and the change of variables in Section 3 separates the integrals. On the other triangle pair use \(F'\). Its constant slope is \(k_2 k_{\rm b}\) and the corresponding first moment for \(f_-\) is
\[
                  M_-= e^{-\epsilon b/h}(b k_2-M).
\]
Consequently the coefficient from that pair is \(e^{\epsilon b/h}M_-^2\). This proves (7), with strictly positive coefficient of the integral.

Here is an existence construction of a single density for which this integral is unbounded. On the real Banach space of continuous functions on \([0,1]\) vanishing at both endpoints, with the supremum norm, take the functionals
\[
             L_j(a)=\int_0^1 a(\omega)\frac{\sin(j\omega)}{\omega}\,d\omega,
             \qquad j=1,2,\ldots .
\]
Their norms are \(\int_0^j|\sin u|/u\,du\), unbounded by summing over successive half periods. The equality of the norms follows by continuous approximation of the sign with cutoffs at the endpoints. The uniform boundedness principle gives a single real \(a\) with \(\sup_j|L_j(a)|=\infty\). Extend \(a\) evenly by zero outside \([-1,1]\).

Fix \(b>0\) and a smooth even cutoff \(g_0\) equal to one on \([-1,1]\), nonnegative and supported in \([-2,2]\). Take
\[
      g(\omega)=g_0(\omega)+c\,a(\omega)\frac{\pi\sinh(b\omega/2)}{4\omega}
\]
with \(c>0\) sufficiently small that \(g\ge1/2\) on \([-1,1]\). At zero use the continuous extension. This gives exactly \(J(\omega)\sim\omega\). All parameters, including \(g\), are independent of \(h\). The smooth part of \(m\) has bounded sine integrals after division by \(\omega\), by subtracting its value at zero on \([0,1]\) and using the bounded sine integral. The other part equals \(c a\), hence (7) is unbounded along integer cutoffs. This proof needs no imbalance between the two time windows.

For the smooth first example the integral in (7) converges, so imposing equal cutoffs would remove that example's specific obstruction. For the second, a new spectral assumption or a new prescription for time integration would be needed.

## 5. Existence of the weak-coupling rate

We detail the kinetic limit to separate the time-window obstruction from the existence of weak-coupling kinetics. Keep \(h,\beta\) fixed and multiply the electronic coupling by \(\lambda\). From reactant equilibrium the population limit on times \(s/\lambda^2\), \(\lambda\to0\), is the two-state continuous-time Markov evolution with rates \(k_2\) and \(k_{\rm b}\) above. This assertion concerns the leading weak-coupling rate. A separate convergent fourth-order expansion is not presumed.

First use finite oscillators with a positive low-frequency cutoff. Translate each diabat to the common oscillator origin. The interaction-picture hopping operators are \(D\) times phase factors and unitary displacements with opposite signs for opposite hops. The initial bath is in the common thermal state. Expand the population by time-ordered forward and backward hops. At fixed physical time the series is absolutely bounded by \(\exp(2|\lambda D|t)\), independently of the bath. We can take the normalized continuum limit termwise as below.

Merge the two branches into increasing physical times \(t_1<\cdots<t_{2l}\). A diagonal final population requires an even total number of hops. Between \(t_{2a-1}\) and \(t_{2a}\) the two electronic labels differ, and between such intervals they agree. Write \(\xi\) for the forward product-state occupation minus its backward counterpart, extended by zero outside this history. Thus the jumps \(\sigma_j=\pm1\) are opposite within each pair. Put \(u_a=t_{2a}-t_{2a-1}\).

For clarity, the displacement per frequency has squared amplitude measure
\[
                  d\mu(\omega)=\frac{4J(\omega)}{\pi h\omega^2}\,d\omega .
\]
The displacement at hop \(j\) is this amplitude times \(\sigma_j e^{i\omega t_j}\), up to a common sign. The backward branch contributes the adjoint and therefore the reversed jump sign. For a single mode the Weyl relations give a phase equal to the sum of the pairwise imaginary products in contour order. The thermal expectation of a net displacement \(\alpha\) is \(\exp[-|\alpha|^2\coth(b\omega/2)/2]\), by the Gaussian oscillator covariance. Hence the absolute bath factor is
\[
 \exp\!\left[-\frac12\int\coth(b\omega/2)
                  \left|\sum_j\sigma_j e^{i\omega t_j}\right|^2d\mu(\omega)\right]
 =\exp\!\left[-\frac12\int\omega^2\coth(b\omega/2)
                       |\widehat\xi(\omega)|^2d\mu(\omega)\right].       \tag{8}
\]
The imaginary products integrate signed terms \(\sin(\omega(t_j-t_k))\,d\mu\). Both real and imaginary integrals converge at zero by neutrality and the sine factor. This justifies the normalized continuum correlation limit without requiring a unitary translation in the limiting infrared representation.

There are \(c,C>0\) such that (8) is bounded by
\[
                    \exp[-c\sum_{a=1}^l u_a+C l] .                   \tag{9}
\]
Indeed \(\omega^2\coth(b\omega/2)d\mu/d\omega\) is bounded below on \([0,\omega_*]\) for some \(\omega_*>0\). The total Fourier mass of \(\xi\) is \(2\pi\sum u_a\). The mass outside \([-\omega_*,\omega_*]\) is \(O(l)\). To see this, \(\int|\xi(t+x)-\xi(t)|^2dt\le 4l|x|\), using \(|\xi|\le1\) and total variation \(2l\). Apply Plancherel and average in \(0<x<2/\omega_*\). The averaged multiplier \(2(1-\sin(2\omega/\omega_*)/(2\omega/\omega_*))\) is at least one for \(|\omega|\ge\omega_*\). Since \(\xi\) is real this proves (9).

For fixed pair lengths \(u_a\), separate all successive pairs by times tending to infinity. The bath factor tends to the product of its factors on individual pairs. In (8) the cross terms contain one difference \(1-e^{i\omega u_a}\) from each pair. These make the amplitude integrable at zero, and the oscillatory integrals vanish by the Riemann–Lebesgue lemma. For the Weyl phase, the order of any earlier hop relative to both hops of a later pair depends only on which contour branch contains the earlier hop. Indeed the backward factors occur in one reverse-ordered block and the forward factors in the other. Thus summing over that later pair supplies at least one difference. This suffices since \(d\mu/d\omega=O(1/\omega)\). The free bias phases factor already because \(\xi=0\) on the intervening intervals.

In the \(2l\)-hop integral use the \(l\) pair lengths \(u_a\) and the \(l\) preceding waiting times scaled by \(\lambda^2\). This cancels \(\lambda^{2l}\). The scaled waiting times range over a simplex of volume at most \(s^l/l!\) and the \(u_a\) range over the positive orthant. For almost every point of the limiting simplex all intervening gaps diverge. Equation (9) bounds the total absolute contribution by
\[
                     \frac{(4D^2 e^C s/c)^l}{l!},
\]
including the at most \(2^{2l}\) choices of branches. Dominated convergence therefore applies within each term and to the series.

It remains to identify a single pair. Starting in state A, a hop on each branch transfers the population to B with the two orders contributing the normalized two-time traces \(f(iu)\) and \(f(-iu)\). This follows directly from
\(\operatorname{Tr}(e^{-\beta H_{\rm A}}e^{iuH_{\rm A}/h}e^{-iuH_{\rm B}/h})/Z_{\rm A,0}\) times \(D^2\). The two same-branch orders give the negatives of these contributions on the A diagonal, since the two forward factors or two backward factors have the same imaginary sign. Starting in B gives \(f_-\) instead. Integrating \(u>0\) yields the generator, acting on column populations,
\[
              G=\begin{pmatrix}-k_2&k_{\rm b}\\ k_2&-k_{\rm b}\end{pmatrix}.
\]
Factorization and the waiting simplex give the limit \(\sum_l s^lG^l/l!=e^{sG}\). Thus both baths have well-defined positive forward weak-coupling rates for the small \(h\) in question. This kinetic limit does not supply either of the missing cutoff limits of Sections 3–4.
