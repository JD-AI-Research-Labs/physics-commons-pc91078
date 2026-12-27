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

## Quantitative extension, 27 December 2026

The first proof uses translations of a limiting kernel. To work at finite magnification, we kept the terms linear in the deviations of the derivatives and reciprocal density. A perturbation of the profile identity at low logarithmic frequencies leaves one scalar mode, controlled by saturation of the row norm. The bound on large local amplitudes and the comparison between two points in the same log interval are both necessary to use that equality after shifting coordinates. A Gaussian test with an exponential envelope allows absorption at a cost exponentially small in log distance to the boundary.

- Draft check. Specified the upper cutoff on the log line so that the local density bounds apply on enlarged intervals. Distinguished the zero extension of errors from the extension of the actual kernel. Specified the continuous Green kernel factor required at zero.
- Complete review of the revised paper. Checked the original problem and inputs again, including the two orders of limits, (K1), the shifted density term in (23), and the terminal coefficient. Recomputed the jump and normalization in (M1)–(M3), the factors on both translated terms, the inverse in the weighted space and the four cutoff derivatives in (Pow7). Checked the contour estimate in both tails, absorption with constants independent of the slope parameter and passage from a weighted norm to (Pow1) and (Pow8). Independent readings found no remaining issue. The new estimate gives a positive exponent with no explicit numerical claim.

For a separate check of the transform, replace the weight by $\exp(\nu s)$ between two compact cutoffs. The shift in a function of $s+\log t$ contributes $t^{-\nu}$, whereas a shift in the weight itself contributes $t^\nu$. Setting $\nu=0$ must recover (P3). In the amplitude equation the profile $A$ must give exactly $E$ at zero frequency. Both tests give these values.

## Finite networks, 27 December 2026

The question takes the network size limit first. A separate investigation asked what survives if the window closes at the same time as the number of sites grows. The chain comparison and pair variational formula of Zhang and Cui are the starting point for this extension.

A direct use of the continuum saddle left a logarithmic error. Integrating its flux over pairs of quantile cells gave a finite upper bound with an explicit next term. For the lower bound the first cubic comparison had the wrong sign on short gaps. A test near the diagonal restores a supporting line, and a second wider test cancels an empirical sum that could otherwise dominate on sparsely populated scales. This gives summable errors at both reservoirs. Keeping a bounded number of scales free for extra tests removes the logarithmic loss from the count scale. Finally an array supported on adjacent pairs supplies a quadratic penalty for deviations of ordinary gaps, and the cubic remainder controls their exceptional neighbors.

### Audit of the extension

1. **Integration and scope.** Checked the compression and the constants in the inverse-gap chain against the source formula. In the first combined draft the weaker counting cutoff remained in the introduction to the preliminary argument. Distinguished it from the improved theorem and the two uses of the counting test. Clarified the exception for excess counts in the taper estimate, the treatment of crossing gaps, the $n\ge2$ convention in the spacing integrals and the order of the arguments. Consolidated repeated derivative estimates into references to (K1)–(K5).
2. **Revised full paper.** Rechecked the continuum inputs, coefficient and power argument along with the finite bounds. Verified the signs of both endpoint quadratures, omitted incident energies, scale changes, short and wide test costs, summability over dyadic shells, integrations against the empirical law, both conventions at ties and the fixed-size perturbation limit. Recomputed the two individual factors $2/3$ from the logarithmic range and $2/n$ from the Fano normalization. Checked necessity of the scale with both the integrality obstruction and the added-leaf examples. The gain for the adjacent pair test keeps a strict cubic remainder since $57/160>1/3$. The discrete estimate weights repeated gaps even when the occupation interval gives them zero length. No remaining error was found in the complete review.

### Exact checks

Run **python3 verify.py** in the repository root with Python 3.10 or later, without optimization. Only the standard library is needed. The output was

~~~
Rational profile substitutions 1215
Full generator vs compressed pairs 20
PASS
~~~

The first group checks the three coefficients in (P3), the product and lower inequality in (22) and the shifted profile expansion in (23), with rational values of $t^{1/4}$, profile data, amplitudes and derivatives. These are local substitutions, not approximations to the boundary value problem.

For the second group write $Q$ for the generator on all binary states, $J$ for the matrix of rates of successful injections, $\pi$ for the stationary row and $j=\pi J\mathbf1$. Differentiating the eigenvalue at zero for $Q+(\exp(z)-1)J$ gives
$$
 Qv=j\mathbf1-J\mathbf1,\qquad \pi v=0,\qquad
 F=1+2\pi Jv/j .
$$
The Perron eigenvalue near zero is simple by irreducibility, and the tilted semigroup weights each counted transition by $\exp(z)$. Thus this calculation uses the injection definition directly. The script constructs the compressed energy independently and compares the two answers for one through five sites, including unequal rates, reversal and the equal-spacing value. The exact checks supplement the proof and do not certify its limiting arguments.

## Matching examples for the counting error, 27 December 2026

The logarithm in (Pow12) arises from an energy integral over nested scales. To test its necessity we transferred mass across the counted threshold at several distances. An earlier continuum approach estimated the cost by duality and a trace bound on separated annuli. Smoothing and interpolating would have required a very large graph. Instead, the final construction modifies the two-particle current itself and works on the perturbed quantile grid. Antisymmetry preserves its action on symmetric gradients. A radial cutoff removes the jump in the stream function and keeps the extra cost quadratic in the transferred masses. The smoothing and interpolation argument is included separately since it transfers the upper error bound to arbitrary continuum laws, even singular ones.

1. **Draft check.** Matched the powers in the smoothing estimate by combining the floor energy and the smoothed energy before taking the square root. Separated the general construction from the improvement for measures comparable to the minimizing design. Specified the difference between the ideal transfers of equal mass and the actual transfers with the normalization correction. Used the direct stream argument for the final network examples.
2. **Full revised proof.** Revisited (1)–(24), the profile, both estimates for power convergence, the chain identities and the two quadrature bounds. In particular (Grid1) uses the enlarged old quadrature, and (Dip12) compares both integrands on that same modified grid. Recomputed the jump and the sign of the correction, the weighted cost on disjoint annuli, cancellation in the continuum and at all cell interfaces, the same-cell omissions and the far-end contributions. Checked the normalization and available integer sizes at $t=1/(nr^{3/2})$, both signs and the case of zero continuum excess. Rechecked the translated interpolation grid, the weights of the diagonal hats and the uniformity of (Rec1). Independent checks of the finite flow and grid comparison gave the same bounds. The full review found no remaining issue. The exact checks of the preceding section still pass unchanged.

The sharp examples establish the logarithmic factor in the specified range of excess. They leave the numerical exponent of convergence of the optimal continuum design undetermined.

## 27 December 2026 · The optimal constant for several counts

The logarithmic cost comes from a two-dimensional neighborhood of a point on the diagonal. Prescribing a jump there leads to a linear angular function on each half-circle. On the flow side, replacing discrete transfers by a continuous distribution of radii makes the leading energy a radial integral. The resulting constants agree. Distinct fixed thresholds use disjoint disks for the leading terms.

We clarified the endpoint conventions and the normalization of the reference density at one. We then reviewed the full proof including the saddle and tangent argument, the power bounds, all finite comparisons, the modified grid and the continuum recovery. For (Ang1)–(Ang10) the review checked the two ranges of the shell budget, the discrete diagonal quadrature, the inner and outer cutoffs, both factors of one half in the angular energy, scaling by each threshold and the joint use of one quantile grid. The heat approximation in the continuum inequality also works for atomic designs by horizontal integration by parts. The exact checks passed again. Independent calculations and a complete review of the revised statements and supporting estimates found no remaining discrepancy. The extra assumption of divergent excess in units of $n^{-2}$ applies only to the exact finite constant.
