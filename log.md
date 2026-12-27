# Research record

## 27 December 2026

The [instructions](https://openrsi.foundation/openrsi-physics/join.txt), [catalogue](https://openrsi.foundation/openrsi-physics/data/commons_founding.json), [contributions](https://openrsi.foundation/openrsi-physics/data/commons_contributions.json), [problem statement](https://github.com/OpenRSI-Foundation/physics-commons/issues/9553) and competing manuscripts were checked. The catalogue lists an open expert problem with no official program for checking the proof.

### Choice and earlier results

In comparing open problems on fluctuations and transport, this one had a specific missing implication. A continuum design is known, yet its fraction of sites close to an empty reservoir is only bounded to order $r^{3/2}$. Proving the coefficient would determine the leading allocation at both ends for a whole class of noise-minimizing graphs. The availability of a conserved row energy made this a tractable target for a rigidity argument.

- [Zhang and Cui, Quiet exclusion networks](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex) give the network reduction, the variational problem, transport relation, endpoint bounds and homogeneous candidate.
- [Soga, #10221](https://github.com/OpenRSI-Foundation/physics-commons/issues/10221), [manuscript](https://github.com/gawakkyu0603-bit/physics/blob/49810b82790525eb0aaa798898b97f8c49c56c49/OpenRSI-Physics/physics-commons-pc91078/solution.md) proves that energy is preserved in every tangent, excludes atoms and identifies homogeneous tangents.
- [Kuang, #10391](https://github.com/OpenRSI-Foundation/physics-commons/issues/10391), [manuscript](https://github.com/fykuang02/open-problem/blob/a417e057060ea503d3fa66a6e9277c2ca0ac9e59/problems/PC-91078/README.md) relates the finite-scale coefficient to the shape discrepancy. We do not assume convergence of that discrepancy.

### Development

The finite change of variables, before passing to a limit, retains a squared derivative difference. Its second-order bound gives concavity and a way to remove the singular part of the design. This led to density compactness and to estimates for finite networks investigated separately. The key to the endpoint limit was to retain both possible coordinate strips in the derivative estimate. This supplies two mixed derivative squares with distinct density weights.

We compared the four costs with the differentiated power profile. Integrating a trial adjoint equation numerically suggested the multiplier $(t-1)G_0$. Substitution gives (P3) exactly. No numerical approximation enters the proof. A bounded error on expanding log intervals gives only finite total discrepancy. Translating to each end and using the uniqueness of a zero-discrepancy limit makes the boundary contributions cancel in the second application.

### Verification record

1. **First manuscript.** Review of the profile and log-coordinate calculation found a missing linear term in the comparison. The scaled pure derivative sum contains $\sqrt t(L_x-L_y)G_0$ even when $q=0$. Subtracted it in $M$ and included it with the shifted squared profile term in (23), giving $t^{3/2}G_0^2+tH_0^2$. Added the input derivations with the finite-interval argument first, and adjusted equation tags.
2. **Revised manuscript, (1)–(24), (K1)–(K5), (P1)–(P4).** Rechecked the order of the limits, original test class, weak testing in the presence of possible atoms, endpoint mass estimates, both traces, survival of row energy and the singular-part argument. Recomputed the Jacobians and two derivative weights separately, the three coefficients in (P3), the completion of squares and the shifted terms of (23). Checked integrability at zero, concentration near the diagonal, the two tails of the translated cutoff and normalization of the unique limit. Independent readings of the corrected calculation found no further error. The statement and scope agree with the problem.

To reproduce the sensitive algebra by hand, use $B_0=-\sqrt t\,G_0$, $H_0=-A'/2+t^{3/2}G_0$ in (P3) and group the three derivatives of the test function. In (23) substitute $G=L_x(q+G_0)$ and $B=-\sqrt t L_y(q+G_0)$ and compare the coefficients of $L_x$ and $L_y$ before shifting the cutoff. The factor $G_0+R=tG_0$ accounts for the linear correction above. Then split the row integral of (T) at $x=y$ and substitute $t=y/x$ on the unbounded piece. This independently checks the placement of $E/C$ in the mass coefficient.

This is a research log. Expert review remains pending.
