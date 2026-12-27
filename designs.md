# Stability for the continuum design functional

Let $\nu$ be **any** probability on $[0,1]$ with $C(\nu)<\infty$ in [the variational problem](README.md). Write
$$
   e_\nu=C(\nu)-C,\qquad \tau_\nu=e_\nu/r^{3/2},\qquad \ell=\sqrt{C/E}.
$$
There is a $\gamma>0$ such that for every fixed $T<\infty$ and all sufficiently small $r>0$ and $\tau_\nu\ge0$,
$$
 \sup_{0\le z\le T}\left|
     \frac{\nu([0,rz])}{r^{3/2}}-\frac{2z^{3/2}}{3\ell}\right|
       \le K_T\left(r^\gamma+
               \sqrt{\tau_\nu\log(e/\tau_\nu)}\right),         \tag{Des1}
$$
where the second term is zero at zero. Both endpoint conventions and reflection are allowed. The logarithm is necessary. For $r^\theta\le t\le t_0$ as in [the flow construction](stream.md), the constructed measures $\mu'$ satisfy
$$
  \tau_{\mu'}\asymp t,\qquad
  \left|\frac{\mu'([0,r])}{r^{3/2}}-\frac{2}{3\ell}\right|
       \asymp\sqrt{t\log(e/t)} .                              \tag{Des2}
$$
Either sign occurs. Decrease $\theta$ if needed so that $\theta<\gamma$.

## 1. Passing the counting estimate to a continuum law

For fixed $\nu$ use the first construction of [uniform recovery](recovery.md), without any comparison hypothesis. Its chains have empirical laws converging weakly to $\nu$ as $n\to\infty$. Indeed the displacement in §1 there tends to zero in probability, the added floor has vanishing mass and the quantile rounding changes the cumulative function by $O(1/n)$. By (Rec1) and (F18),
$$
       \limsup_{n\to\infty}\big(n(F-F_n)+1/n\big)\le 2e_\nu .
$$
Apply (Pow12) with the local error of [(N1)](local.md), holding $r$ fixed and enlarging $T$ by one. At each continuity point of the limiting cumulative function pass to the limit. The function $\sqrt{t\log(e/t)}$ is continuous and increasing for small nonnegative $t$ with value zero at zero, and doubling its argument costs at most a constant factor. The uniform bound extends to both choices of an endpoint by one-sided limits along continuity points. At zero use a decreasing sequence for the atom and the empty set for the open convention. This proves (Des1).

## 2. A feasible continuum current

Use scaled coordinates, variables $P,P',a,u,w,\Phi,H$ and square $(0,R)^2$ of [stream §§1–4](stream.md), before choosing a chain. For any smooth symmetric zero-boundary test $v$ on this square write $T_R(v)=\int_0^R v(x,x)\,dx$. The flux satisfies
$$
             T_R(v)=\iint (a(x,y)P(y)+\Phi(x,y))v_x(x,y)\,dx\,dy .
$$
Indeed use (2), and pair the divergence-free field of (Dip8) with $\nabla v$. Both components give equal integrals by symmetry. Completing the square pointwise yields
$$
 \begin{aligned}
 2T_R(v)-\iint v_x^2 P'(y)\,dx\,dy
 &\le \iint\frac{(a P+\Phi)^2}{P'}\,dx\,dy\\
 &= r^{-3/2} C + \iint H
 \le r^{-3/2} C + K b^2 M .
 \end{aligned}
$$
Here the reference integral uses saturation (1) and total scaled mass $r^{-3/2}$, and the final bound is (Dip13). Taking the supremum on the left gives $r^{-3/2}C(\mu')$ by rescaling the test as $v(x,y)=r^{-1/2}g(rx,ry)$. Thus $\tau_{\mu'}\le K b^2 M\le K' t$ with the choice of §6 there. Equation (Dip6) gives the count difference of order $Mb\asymp\sqrt{t\log(e/t)}$. Now (Des1) at $z=1$ implies $\tau_{\mu'}\ge c t$ by the same monotonicity estimate as in §6, proving (Des2). No discretization of the perturbation is needed for this direction.
