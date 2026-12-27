# PC-90914. A joint-limit example with an analytic physical relaxation rate

A possible stronger reading of weak-coupling kinetics asks that the actual population relaxation rate admit a power expansion through fourth order. Here we obtain this property while the joint limit of the proposed component still fails. This proof only concerns the obstruction in Section 3 of PROOF.md. It does not need the rough spectrum of Section 4.

## 1. A Gaussian cutoff

Take \(J(x)=x e^{-x^2}\) for \(x\ge0\), in fixed frequency units. In Sections 1–3 and 5 of PROOF.md replace compact support by this Gaussian tail. All estimates there still hold. Every extra real shift over a bounded set costs at most an exponential in the frequency, integrable at infinity against the Gaussian. At zero the same cancellations and the same positive Ohmic coefficient apply. Thus \(A(T_0,T_1)\) has no finite joint limit for any sufficiently small \(h\).

The reaction-coordinate construction of MODEL.md also applies. Here \(K\) is unbounded, but the constant vector \(e\) belongs to its domain by Gaussian decay, the off-diagonal block is bounded and the diagonal compression \(B\) is self-adjoint. Indeed subtracting the bounded off-diagonal operator leaves a self-adjoint block diagonal operator on a domain stable under projection onto \(e\). The density of \(S\) is positive at every positive \(t\) and \(S(0)>0\). The boundary-value proof is local and gives the same residual bath density. For large \(t\), \(\operatorname{Re} S(t+i0)=-1/t+O(t^{-2})\). Integrate first on \([0,t/2]\) using the finite first moment. On \([t/2,3t/2]\) subtract the density at \(t\) in the principal value, using exponential decay of the derivative. The remaining tail is exponentially small as well. Consequently \(J_{\rm bath}(x)=O(x^5e^{-x^2})\), which has the required super-exponential cutoff.

We now prove the following property at each fixed positive \(h,\beta\) with \(k_2>0\). Multiply \(\Delta\) by a real \(\lambda\). For sufficiently small nonzero \(\lambda\), the population matrix at physical time \(t\), with each column initialized at its respective diabatic thermal equilibrium, satisfies
\[
 P(t)=\pi(\lambda)\mathbf1^T+C(\lambda)e^{-\kappa(\lambda)t}
                                     +O_\lambda(e^{-c t}) ,           \tag{1}
\]
with \(c>0\) independent of small \(\lambda\). The equilibrium column \(\pi\) and \(\kappa\) are analytic in \(\lambda^2\) near zero. Moreover
\[
 \kappa(\lambda)=\lambda^2(k_2+k_{\rm b})+O(\lambda^4),
 \quad
 \pi(0)=\frac{(k_{\rm b},k_2)^T}{k_2+k_{\rm b}}.
\]
Thus the forward rate determined by the relaxation exponent and asymptotic population, \(\kappa(\lambda)\pi_{\rm B}(\lambda)\), has a finite expansion beginning at \(\lambda^2 k_2\), including a fourth-order coefficient. The failure of the proposed joint subtractions is compatible with this expansion.

## 2. Bath correlations between time intervals

Use the chronological pairs of Section 5 of PROOF.md. Call their physical intervals \(I_i\) with lengths \(u_i\). Let \(y_i\ge0\) be the waiting time between \(I_i\) and \(I_{i+1}\), and \(d_{ij}\) the distance between intervals. For any fixed path, the bath weight is
\[
                    \exp\left(\sum_i L_i+\sum_{i<j}V_{ij}\right),
\]
where \(L_i\) contains its single-pair terms and \(V_{ij}\) the cross terms from the real quadratic form and the Weyl phase. Free bias factors have modulus one and multiply over single intervals. Two estimates will be used.

First, there are \(a,C>0\) with
\[
                         |V_{ij}|\le C e^{-a d_{ij}} .                \tag{2}
\]
Indeed the cross term from (8) of PROOF.md integrates over \(I_i\times I_j\) the cosine transform of a constant times \(x e^{-x^2}\coth(bx/2)\), up to interval signs. This multiplier is even, analytic in \(|\operatorname{Im}x|<2\pi/b\) with removable singularity at zero and integrable on every fixed interior horizontal line. Shifting the Fourier contour gives exponential decay. Integrating that decay on disjoint intervals costs at most a fixed multiple of \(e^{-a d_{ij}}\), independent of their lengths. For the Weyl phase, pair the two later hops as in Section 5 of PROOF.md. The difference of two sines is the integral of the derivative along the later interval. The resulting cosine transform is that of a constant times \(e^{-x^2}\), evaluated at distances from each earlier endpoint. This proves (2) also for the imaginary part.

Second, for any partition of the \(l\) intervals into groups, delete the interactions between different groups. The absolute weight still obeys
\[
                   \exp\left(C_0 l-c_0\sum_i u_i\right) .             \tag{3}
\]
The real quadratic form within each group is precisely (8) for the signed indicator of that group's intervals. The proof of (9) there needs only the number of intervals and the sum of their lengths. Multiplying gives (3). The estimate also holds for an exponent which is any convex combination of these partition exponents.

## 3. Forest expansion and chronological blocks

For fixed times and path, expand the interaction exponential in forests \(F\) on the \(l\) intervals. Its term for \(F\), including the single-pair exponent, is
\[
 \int_{[0,1]^{F}}\prod_{e\in F}(V_e\,dt_e)
       \exp\left(\sum_i L_i+\sum_{i<j}w_{ij}V_{ij}\right) .             \tag{4}
\]
Here \(w_{ij}\) is zero between distinct components and is the minimum edge parameter on the path from \(i\) to \(j\) within a component.

For a direct derivation start with all pair weights equal to one. Lower the common weight of all edges between current components to zero by the fundamental theorem of calculus. The endpoint term stops that step. Each derivative term selects an edge between distinct components at weight \(t\), gives a factor \(V_e\,dt\) and merges the two components. Freeze all internal weights and continue lowering the remaining common weight from \(t\). Initially each vertex is a component. The construction terminates after at most \(l-1\) derivatives. For any forest the parameter orderings from these integrations partition its unit cube up to null sets and give precisely the stated \(w_{ij}\). Also \(w_{ij}\) is the integral over \(r\in[0,1]\) of the indicator that \(i,j\) are connected by edges with \(t_e\ge r\). Thus (3) applies to (4).

A chronological cut separates vertices \(1,\ldots,i\) from the rest. At any cut crossed by no edge the weight factors into a product of the two forest weights, since all cross parameters vanish. The electronic paths also concatenate there, with the diagonal label as the common index. In the translated oscillator picture the free phases depend only on the intervals, and the pair interactions depend only on their time differences and branch choices. Therefore each forest uniquely decomposes into consecutive blocks with every internal chronological cut crossed. Sum the weights for a single such block of size \(l\) over paths and forests, including electronic factors but excluding \(\lambda^{2l}\). Integrate against
\[
             \exp[-z(\sum u_i+\sum_{i<l}y_i)]\prod_i du_i\prod_{i<l}dy_i
\]
on the positive orthant. Call the resulting two-by-two matrix \(B_l(z)\), with input and output diagonal labels. No waiting time outside the block is included.

## 4. Uniform bound on the block series

There are \(c_1,C_1>0\) such that \(B_l(z)\) is analytic for \(\operatorname{Re}z>-c_1\), with norm at most \(C_1^l\) on the closed half-plane. To prove this, take \(c_1<\min(c_0/2,a/4)\). The integrals over \(u_i\) cost only a constant per vertex by (3). Electronic factors cost at most \((4D^2)^l\) including all branch choices. Edge constants in (2) cost at most \(\max(1,C)^l\).

For the remaining exponential terms put \(x_1=0,\ x_i=\sum_{j<i}y_j\). Since \(d_{ij}\ge |x_i-x_j|\) and every cut is crossed,
\[
  \sum_{ij\in F} d_{ij}\ge\sum_{i<l}y_i=x_l .
\]
After absorbing the waiting-time Laplace factor we can thus bound the integrand by
\[
                 e^{-a x_l/4}\prod_{ij\in F}e^{-a|x_i-x_j|/2}.
\]
Now sum over all forests, dropping the cut restriction. This enlarged sum is symmetric in \(x_2,\ldots,x_l\) if \(x_l\) in the first exponential is replaced by the maximum. Hence its integral on the ordered simplex equals \(1/(l-1)!\) times the integral over all nonnegative \(x_2,\ldots,x_l\).

For each forest with \(r\) components choose one root per component, including vertex one. Bound the first exponential using just the maximum of the root positions. Integrate out the other vertices from the leaves inwards at cost at most \(4/a\) per nonroot. The \(r-1\) free root positions have integral \((r-1)!(4/a)^{r-1}\). The number of forests at this \(r\) is bounded by \(\binom{l-1}{r-1} l^{l-r}\), by choosing roots and a parent for each nonroot. Including the divisor from symmetrization gives an overall bound
\[
          (4/a)^{l-1}\sum_{r=1}^{l}\frac{l^{l-r}}{(l-r)!}
                   \le (4/a)^{l-1}e^l .
\]
This proves the block bound and analyticity by dominated integration.

## 5. Resolvent and physical rate

Consequently \(B(z,\lambda)=\sum_{l\ge1}\lambda^{2l} B_l(z)\) is bounded by \(O(\lambda^2)\) on the half-plane for small \(\lambda\). Laplace transforming the full population expansion gives
\[
              \widehat P(z)=(zI-B(z,\lambda))^{-1}.                  \tag{5}
\]
Indeed each initial, intervening and final waiting interval outside blocks contributes \(1/z\). Concatenating blocks yields the geometric series. For \(\operatorname{Re}z\) large the unexpanded Dyson series is absolutely integrable, and the block expansion is absolutely integrable there by the same bounds applied before cancellation. Equivalently one can compare coefficients at each finite order there. Identity (5) gives the continuation.

Conservation of total population implies \(\mathbf1^T B(z,\lambda)=0\), first for large \(z\) by (5), then everywhere by analyticity. Thus write
\[
        B=\begin{pmatrix}-u&v\\u&-v\end{pmatrix},\qquad b_1=u+v .
\]
The first coefficient \(B_1(0)\) is the generator of Section 5 of PROOF.md by the single-pair calculation. The determinant in (5) is \(z(z+b_1(z,\lambda))\). Besides the equilibrium pole at zero, the only pole for \(\operatorname{Re}z\ge-c_1/2\) is at \(z=-\kappa(\lambda)\). Indeed a zero of the second factor must have modulus \(O(\lambda^2)\), and the implicit function theorem gives the unique simple root near zero. It is real for real \(\lambda\) by reality of the population matrix, and
\[
                  \kappa(\lambda)=\lambda^2(k_2+k_{\rm b})+O(\lambda^4).
\]
The residue at zero equals \(\pi(\lambda)\mathbf1^T\), with \(\pi=(v(0,\lambda),u(0,\lambda))^T/b_1(0,\lambda)\). Dividing out \(\lambda^2\) proves analyticity and the claimed value at zero. The second residue is nonzero since on the zero-sum line the resolvent is multiplication by \(1/(z+b_1)\).

To invert, first subtract \(I/(z+2c_1)\). The difference is \(O(|z|^{-2})\) uniformly for large \(|z|\) in the closed strip down to \(-c_1/2\) by the bound on \(B\). Shift the inversion contour to that line, taking the two residues. Absolute integrability there gives (1) with \(c=c_1/2\), and the subtracted exponential decays faster. This completes the argument for the analytic-rate example.
