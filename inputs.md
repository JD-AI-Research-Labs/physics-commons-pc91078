# Why the starting facts apply

This appendix supplies the background implications used in [transport §1](transport.md) for the precise test class in the question. The variational facts and endpoint estimates come from [Zhang and Cui](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex) and the compactness, spectral testing and preservation of row energy from [Soga](https://github.com/gawakkyu0603-bit/physics/blob/49810b82790525eb0aaa798898b97f8c49c56c49/OpenRSI-Physics/physics-commons-pc91078/solution.md). We give details to separate the inputs from the rigidity step.

One can read the proof in the following order.

1. Establish the finite facts in §§1–3 below, initially allowing interior atoms.
2. Apply (4)–(9) of [transport](transport.md) on the finite interval. Those arguments require no prior exclusion of atoms. Use [curvature §2](curvature.md) on finite intervals, in particular (K3).
3. Prove the half-line facts in §4 below. Apply (4)–(9) on the half-line, again allowing interior atoms until (9). The density and curvature arguments now apply at all the indicated scales.

## 1. A saddle kernel for any minimizing measure

Write $T(v)=\int v(x,x)\,dx$, $E_v(y)=\int v_x(x,y)^2\,dx$. The value $C$ in the question is positive by scaling any test of positive trace and finite by bounding the payoff at uniform measure using $|v(y,y)|\le\sqrt{E_v(y)}$. The infimum is attained by compactness of probability measures and lower semicontinuity of the supremum of continuous affine payoffs. Fix any minimizer $\mu$. Then
$$
 C=\sup_v (2T(v)-\max_y E_v(y))
   =\sup_{v\ne0}T(v)^2/\max_y E_v(y)
$$
over the original smooth symmetric tests. Indeed for any level below $C$ a finite list of tests suffices by compactness for at least one payoff to exceed that level at every probability. Separate the compact convex image of probabilities under this finite payoff vector from the closed lower orthant at that level. The separating normal has nonnegative entries which we normalize to sum to one. The corresponding mixture of the tests has payoff above the level at every probability by concavity. Apply this to point masses. The reverse bound follows by integration and the last equality by scaling.

Take smooth tests with $\max_y E_v(y)=C$ and $T(v)\to C$. Their common one-half Hölder bound in each variable gives a uniformly convergent subsequence with continuous symmetric limit $f$, zero on the boundary. All rows satisfy $E_f(y)\le C$ by weak lower semicontinuity. In the norm of the horizontal derivative in $L^2(dx\,\mu(dy))$ the sequence is Cauchy, since the gain in payoff at the midpoint of two tests relative to their mean payoff is one quarter the squared norm of their difference and both payoffs approach the supremum. The limit derivative is $f_x$ by testing in $x$. Hence $\int E_f\,d\mu=C$, so $E_f=C$ almost everywhere for $\mu$ and $\mu$ has no endpoint atoms. Perturbing the limiting maximizer by a multiple of any smooth test is legitimate by this convergence. Differentiating and symmetrizing yields (2) at $r=1$.

Use in (2) the product of two identical triangular hats of height one supported on $[a,b]$. Smooth approximation in the one-dimensional derivative norm suffices. The trace is $(b-a)/3$, and the derivative norm of one hat is $2/\sqrt{b-a}$. The row bound gives
$\mu((a,b))\ge (b-a)^{3/2}/(6\sqrt C)$. In particular there is full support.

## 2. Admissible tests on bounded squares

For a finite measure with full support on the open coordinate interval, continuous tests zero on the perimeter with finite energies in the two mixed norms can be approximated uniformly and in those norms by finite sums of smooth tensor products vanishing on the perimeter. Use the Dirichlet eigenbasis of [curvature §2](curvature.md), whose existence by compact embedding does not require the absence of atoms. With coefficients $a_{ij}$ in the product basis the sum of the energies is $\sum(\lambda_i+\lambda_j)|a_{ij}|^2$ by Parseval on sections.

First apply in both coordinates the resolvent with multipliers $(1+\epsilon\lambda_i)^{-1}$. These operators contract the supremum norm by truncation of the minimizer of
$\int |v-g|^2dm+\epsilon\int |v'|^2 dx$ on $H^1_0$. They converge uniformly on continuous functions zero at the endpoints by convergence in $H^1_0$ for such Sobolev functions and uniform density. Thus the product converges uniformly by approximating with finite sums of continuous products, and in the two derivative norms by the energy formula. For fixed $\epsilon>0$ the series can be truncated uniformly by Cauchy–Schwarz, since
$\sum\lambda_i\lambda_j |a_{ij}/((1+\epsilon\lambda_i)(1+\epsilon\lambda_j))|^2<\infty$ and $\sum e_i(z)^2/\lambda_i$ is uniformly bounded. Truncation also works in energy. Approximate the finite factors by smooth compactly supported functions in $H^1_0$. This proves the claimed extension of (2) and the corresponding payoff bound for symmetric tests, including when $m$ has interior atoms.

## 3. Transport identity and upper mass bound

At scale one let $a=f_x$, $d(x)=f(x,x)$, $e(x)=\int a(x,y)^2\,\mu(dy)$. Take $U(x)=x+\tau\phi(x)$ with $\phi$ smooth and compactly supported in the interior, and small signed $\tau$. The test $f(U^{-1}x,U^{-1}y)$ is admissible by §2 and the uniform row bound. Its trace is $C+\tau\int d\phi'\,dx$. Its energy is
$$
 \int\!\!\int a(x,U^{-1}y)^2(1+\tau\phi'(x))^{-1}\,dx\,\mu(dy)
 \le C-\tau\int e\phi'\,dx+o(|\tau|).
$$
For the constant term use the row bound. For the linear term, at every saturated row $y$ the derivatives of the nearby rows converge strongly in $L^2(dx)$ to that at $y$, since uniform convergence gives weak derivative convergence and the limiting norm already reaches the bound. Apply dominated convergence. The payoff cannot exceed $C$. Both signs therefore give $\int (2d+e)\phi'\,dx=0$, so $2d+e=3C$ by integration.

Put $I(x)=\int f(x,y)^2\,\mu(dy)$. In (2) use $(\phi(x)+\phi(y))f$ and saturation to obtain $I''/2=(e-2d)\,dx+C\mu$. The bound $I(x)\le x\int_0^x e(s)ds=O(x^2)$ and absence of an atom at zero fix both integration constants. Integrating twice and comparing to the same bound gives
$$
 C\int_0^x(x-s)\,\mu(ds)\le \int_0^x (3x-4s)d(s)\,ds\le K x^{5/2}.
$$
Use $x=2z$ for $z<1/2$ and the total mass otherwise to get $\mu([0,z])\le Kz^{3/2}$. Scaling now gives (1)–(3) on finite intervals, together with the two mass bounds. For (3), the energy density acquires the factor $r^{-1/2}$ under this scaling.

## 4. Preservation of energy on the half-line

After the finite-interval steps indicated above, write the rescalings as $m_r,u_r$. The two mass bounds and the uniform row bound yield joint subsequential compactness, with vague convergence on the closed half-line and local uniform convergence after extension by zero. The upper mass bound passes by using slightly larger open intervals and the lower by slightly smaller closed intervals. The limit has no atom at zero. The row bound passes by weak lower semicontinuity on bounded segments. By (K3) the scaled kernels satisfy $|u_r(x,y)|\le Ky/\sqrt x$ for $x>2y$ by integration from zero, and
$$
 \int_R^\infty |(u_r)_x(x,y)|^2 dx\le K y^2/R^2\qquad (R\ge2y>0).
$$
Both estimates pass to the limit. The weak equation passes by integration by parts in $x$ for smooth tests. On bounded squares §2 applies also to the limit, taking the outer side beyond the compact supports and avoiding any atom there.

For a smooth symmetric compactly supported multiplier $\theta$ on the closed quadrant use $\theta u_r$ in (2). Integration by parts gives
$$
 \iint\theta |(u_r)_x|^2\,dx\,m_r(dy)
 =\int \theta(x,x)u_r(x,x)dx
   +\tfrac12\iint \theta_{xx}u_r^2\,dx\,m_r(dy).
$$
The right side converges to the corresponding expression for the limit, equal by (2) to its weighted energy. For an arbitrary smooth nonnegative compactly supported multiplier the lower limit is at least the limiting energy, by replacing the square by $2b(u_r)_x-b^2$ for smooth $b$, integrating by parts, passing to the limit and taking the supremum. Apply the same inequality to the transpose multiplier. The sum has equality by symmetry of the sum of the multipliers, proving convergence separately for each. Now use a multiplier depending only on $y$ with compact support, cutting off first at $x=R$ and then using the uniform tail estimate to remove the cutoff. The scaled row saturation shows that the limit energy integrated against this multiplier is $C$ times its integral against $m$. This proves (1) for the limit, completing the inputs needed before (4)–(9).
