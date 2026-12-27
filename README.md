# The reservoir law for minimum-noise exclusion networks

**Proposed full solution of [PC-91078](https://openrsi.foundation/openrsi-physics/commons/p/PC-091078/).** The conjectured coefficient holds. The proof concerns the order of limits in the question, with network size tending to infinity first.

For a symmetric exclusion network with reservoirs at occupations zero and one, the continuum design records the distribution of **mean site occupations** for asymptotically noise-minimizing graphs. Its coordinate measures proximity in occupation, regardless of graph distance. For a probability $\nu$ on $[0,1]$ set
$$
 C(\nu)=\sup_v\left(2\int_0^1 v(x,x)\,dx
   -\int_{[0,1]}\int_0^1 |v_x(x,y)|^2\,dx\,\nu(dy)\right)
$$
over smooth real symmetric functions on the closed square vanishing on the boundary. Put $C=\min_\nu C(\nu)$. Let $A$ solve
$$
 (1+t^{5/2})A''+t^{3/2}A'-\sqrt t\,A/4=0,\quad
 A(0)=0,\quad 2A'(1)-A(1)/2=1,
$$
and let $E=\int_0^1[A'^2+(A/2-tA')^2/t]\,dt$.

**Theorem.** Every minimizer $\mu$ has a density $p$ positive almost everywhere. For every fixed $T>0$,
$$
 \int_0^T\left|r^{-1/2}p(ry)-\sqrt{E/C}\sqrt y\right|dy
       \longrightarrow0\qquad (r\downarrow0).
$$
In particular
$$
 \mu([0,r])=\frac23\sqrt{E/C}\,r^{3/2}+o(r^{3/2}).
$$
Reflection gives the same law at the full reservoir. No assumption about a density, slow variation, or the existence of the endpoint limit enters the theorem. The integral statement controls all measurable occupation windows inside a fixed rescaled interval simultaneously.

**Rate.** For some $\gamma>0$ the displayed density error is $O_T(r^\gamma)$, so the remainder in the reservoir mass is $O(r^{3/2+\gamma})$. This is an existence result for a positive exponent. We do not give a numerical value or an optimal exponent.

## What selects the power law?

[Zhang and Cui](https://github.com/OpenRSI-Foundation/physics-commons/issues/9553) derived the continuum problem and the profile. [Soga](https://github.com/OpenRSI-Foundation/physics-commons/issues/10221) established saturation of row energy for every magnified limit at the reservoir and determined the answer for homogeneous limits. [Kuang](https://github.com/OpenRSI-Foundation/physics-commons/issues/10391) bounded the coefficient error in terms of a finite-scale shape error. The remaining question is why a nonhomogeneous limit is impossible.

The crucial quantity is the curvature of the kernel on its diagonal. A simultaneous displacement of both arguments gives a bound for two different second derivatives **together**. On a logarithmic scale this bounds the integral of four squared errors relative to the predicted profile. Two of them compare the same mixed derivative to the profile at two different local amplitudes. Their joint cost forces these amplitudes to coincide when the error vanishes. An exact identity for the profile first bounds the total error and then, by comparing the two ends of the logarithmic scale, makes it zero. Thus every rescaling limit has the same power law.

## Finite network results

Let $F$ be the zero-frequency variance-to-mean ratio of the injection count and $F_n$ its infimum with $n$ sites. We obtain the following additional results, which go beyond the iterated limit in the question.

**Minimum noise.** With the natural logarithm,
$$
 F_n=\frac13+\frac{2C}{n}
       -\frac{(4-3A(1)^2)C}{9E}\frac{\log n}{n^2}
       +O(n^{-2}).
$$
A chain using the $i/(n+1)$ quantiles of $\mu$ as its mean occupations and reciprocal gaps as edge rates comes within $O(n^{-2})$ of the infimum. The coefficient of the logarithm is strictly negative. The bounded remainder after multiplication by $n^2$ is not evaluated here.

**Site counts.** For any network let $\nu$ be the empirical probability of the $n$ mean occupations, including repetitions, and put $\tau=(n(F-F_n)+1/n)/r^{3/2}$. For fixed $T<\infty$ and small $r,\tau>0$ we have, for some $\gamma>0$,
$$
 \sup_{0\le z\le T}\left|
 \frac{\nu([0,rz])}{r^{3/2}}-\frac23\sqrt{E/C}\,z^{3/2}
 \right|\le K_T\left(r^\gamma+\sqrt{\tau\log(e/\tau)}\right).
$$
At accuracy $F-F_n=O(n^{-2})$ this gives relative counting at $z=1$ all the way down to $r\gg n^{-2/3}$ as $r\to0$. At $r$ of order $n^{-2/3}$ even the predicted count can be nonintegral and bounded. For larger excess noise the scale in $\tau$ is also necessary in general. See [the examples](local.md).

**Sharpness of the error.** The factor $\sqrt{\log(e/\tau)}$ is necessary, even for chains with $F-F_n=O(n^{-2})$. More precisely, for sufficiently small $r$ and
$\max(r^\theta,1/(nr^{3/2}))\le t\le t_0$
with some fixed $\theta,t_0>0$, there are chains with $\tau\asymp t$ and a scaled count error at $z=1$ of order $\sqrt{t\log(e/t)}$ in either direction. A similar bound with matching examples holds for the continuum design value $C(\nu)-C$ in place of the network error $n(F-F_n)+1/n$.

**Exact constant for several thresholds.** If $\tau\to0$, $n^2(F-F_n)\to\infty$ and $r^\theta=O(\tau)$ for sufficiently small fixed $\theta>0$, set $\ell=\sqrt{C/E}$. For any finite family of distinct $z_i>0$ the vector
$$
     X_i=\frac{\nu([0,rz_i])/r^{3/2}-2z_i^{3/2}/(3\ell)}
                       {z_i^{3/4}}
$$
satisfies
$$
      \limsup\frac{\|X\|_2}{\sqrt{\tau\log(1/\tau)}}
                        \le \frac{1}{\sqrt{4\pi\ell^3}} .
$$
Chains attain this bound in every direction. With $\tau$ replaced by $(C(\nu)-C)/r^{3/2}$ the corresponding continuum constant is $1/\sqrt{2\pi\ell^3}$. At bounded $n^2(F-F_n)$ we claim only the order of the error above.

**Spacing.** For the gaps $h_i$ of the sorted means, including the two reservoirs, we find
$$
     n^2\sum_{i=1}^{n+1}h_i^3=\frac{4C}{3E}\log n
                          +O(1+n^2(F-F_n)).
$$
The [gap estimates](gap-sum.md) also control the mean square deviation of $nh_i$ from the reciprocal continuum density, with a cutoff at the scale of a single site.

## Verification

This is an analytic proof for expert review. All steps can be checked in the following files. The [research record](log.md) gives the source versions, checks and scope.

1. [Variational and compactness inputs](inputs.md) gives the order of the finite and half-line arguments and derives the facts used from earlier work.
2. [Transport](transport.md) proves the finite displacement estimate, diagonal concavity, traces and absolute continuity, equations (1)–(9).
3. [Density](density.md) proves local compactness of the density and its reciprocal, (10)–(17).
4. [Curvature](curvature.md) proves the joint inequality (K1), separated derivative bounds and trace identities (K2)–(K5).
5. [Profile](profile.md) proves the one-dimensional multiplier identity and strict bound (P1)–(P4).
6. [Rigidity](rigidity.md) combines the estimates in (18)–(24), identifies every tangent and proves the theorem.
7. [Quadratic control of section errors](moments-rate.md) and [the rate proof](rates.md) give the additional estimates (M1)–(M3) and (Pow1)–(Pow8). These use only the estimates and identities through (22) of the main argument, together with the finite row equality.

The finite results are separate from the proof of the conjecture. They use the chain comparison and pair variational formula of [Zhang and Cui](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex). The proof proceeds in the following order.

| Step | Files | Main estimates |
|---|---|---|
| Initial finite bounds | [Network residual](networks.md), [chain flow](upper.md), [shrinking windows](reservoir.md) | (F18)–(F22), (Q1)–(Q5), (R1)–(R5) |
| First logarithmic expansion | [Upper](sharp.md), [site sampling](sampling.md), [lower](matching.md), [evaluation](expansion.md), [spacing](spacing.md) | (Q6)–(Q13), (L1)–(L15), (F23)–(F24), (G1)–(G3) |
| Quantitative estimates | [Counting test](site-rate.md), [summable upper errors](sharp-upper.md), [summable lower errors](sharp-lower.md) | (Pow9)–(Pow12), (SL1)–(SL11) |
| Final bounds | [Local residual](local.md), [adjacent pair test](gap-test.md), [summing the gaps](gap-sum.md) | (N1)–(N3), (G4)–(G12) |
| Sharp examples | [Changing one group of cells](regrid.md), [two-particle flow](stream.md) | (Grid1), (Dip1)–(Dip16) |
| Continuum stability | [Recovery by finite chains](recovery.md), [arbitrary designs](designs.md) | (Rec1)–(Rec7), (Des1)–(Des2) |
| Exact constants | [Angular tests and simultaneous transfers](angle.md) | (Ang1)–(Ang10) |

The first counting bound uses an error term containing $\log(2n)/n$. Apply (N1) to the same test to obtain the displayed site estimate with $1/n$ as in (G11). The sharp examples use this improved error. For arbitrary continuum laws we first approximate the law by a sequence of chains and then use the same flow to prove sharpness directly in the continuum problem.

Run **python3 verify.py** from this directory with Python 3.10 or later. This checks exact algebra on rational inputs and compares the finite pair formula with direct full generator calculations for small chains. It is an auxiliary check. The limiting statements rely on the analytic proof.

Jacob Damböck initiated the project and authorized autonomous research. OpenAI Codex (GPT-6) and collaborating agents performed the research, derivation, writing, programming and checks. Original text and results are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), and original code under [Apache-2.0](LICENSES/Apache-2.0.txt). Linked works retain their licenses.
