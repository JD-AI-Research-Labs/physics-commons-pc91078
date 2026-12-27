# Rigidity of the occupation gaps

Let $x_1\le\cdots\le x_n$ be the sorted mean occupations of any admissible network, include $x_0=0$ and $x_{n+1}=1$, and put $h_i=x_i-x_{i-1}$, $H_n(x)=n h_i$ inside that gap. Values at the finitely many endpoints are immaterial. Write $t_n=(n+1)^{-2/3}$ and $\lambda=1/p$ as in [the matching bounds](matching.md).

Suppose $F-F_n=o(n^{-2}\log n)$. Then
$$
 \int_{t_n}^{1-t_n}(H_n-\lambda)^2\,dx
 +\int_{[0,1]\setminus[t_n,1-t_n]}H_n^2\,dx=o(\log n).
 \tag{G1}
$$
This controls spacings even in networks with repeated occupation levels. The proof uses the strict remainder of (L15). No endpoint profile is needed for (G1).

## 1. Keeping the positive remainder

First consider distinct interior occupations on a chain. Use the notation of [matching §§1–4](matching.md). Call shells meeting the first two conditions of (L8) eligible, and put $J_s=n^2\sum_I |I|^3$ for the assigned gaps in the original coordinates. Fix a sufficiently large constant $K_0$. An eligible shell is retained when $J_s\le K_0$. In the scaled coordinates of (L9), put
$$
             D_s=\sum_I\int_I(z_I-\lambda(x))^2\,dx .
$$
Here and until returning to original coordinates, $\lambda$ denotes the scaled reciprocal density. Thus $D_s$ is exactly the squared error in (G1) over the assigned gaps, since both quantities being compared acquire a factor $\sqrt s$ under the change of scale.

On any retained shell, uniformly as $n\to\infty$ at fixed $K_0$, the lower bound obtained from (L6) and the supremum of its local improvements exceeds the corresponding integral of (L5) by at least
$$
                   \frac{D_s^{3/2}}{24\sqrt{K_0}}-o(1).
 \tag{G2}
$$
To see this, the difference between left and right in (L15) is bounded below by $|z_I-q_I|^3/24$ for both signs of $z_I-q_I$. Also
$$
 \delta\sum_I z_I |z_I-q_I|^2
  \le J_s^{1/3}\left(\delta\sum_I |z_I-q_I|^3\right)^{2/3},
         \qquad J_s=\delta\sum_I z_I^3.
$$
The square root of the left side differs from $\sqrt{D_s}$ by at most
$\|\lambda^*-q\|_{L^2([1,2])}+o(1)$ along the extraction of [matching §2](matching.md). Indeed use the triangle inequality, strong convergence on a compact enlargement, uniform continuity of fixed $q$ and convergence of the two ends of the assigned union. The $D_s$ are uniformly bounded at fixed $K_0$ by (L9) and the reciprocal norm bound. Pass to the same smooth approximations of $\lambda^*$ as in [matching §4](matching.md). The resulting extra term is (G2), with uniformity by the same countersequence argument.

## 2. Paying for the discarded gaps

On eligible shells with $J_s>K_0$ keep the cubic in (L6). The baseline is at least $J_s/3-K\sqrt{J_s}$ by [matching §1](matching.md). The target integral per shell has absolute value at most a fixed constant by (Q1). Thus the excess is at least $J_s/6$ for large enough fixed $K_0$.

For all gaps outside the eligible assignments write $J_{\rm out}=n^2\sum_I|I|^3$. Their baseline is at least $J_{\rm out}/3-o(\log n)$ by the discarded-region bounds in [matching §1](matching.md), which estimate the trace loss separately. The uncovered target integral costs $O(\log\log n)$ by (Q1). Sum the three bounds and use (L5) with the assumed excess noise. This gives
$$
    \sum_{\rm retained}D_s^{3/2}
      +\sum_{\rm eligible,\ discarded}J_s + J_{\rm out}
         =o(\log n).
$$
By Hölder over $O(\log n)$ shells, $\sum_{\rm retained}D_s=o(\log n)$. On any discarded eligible shell the squared error costs at most $2J_s+K$ by (Q1), with the constant absorbed by $J_s$.

Finally each eligible assignment lies inside $[t_n,1-t_n]$ for large $n$. On the rest of the interval the reciprocal square integral is $O(\log\log n)$. Indeed eligibility covers consecutive dyadic shells at either end between scales comparable to $((\log n)^2/n)^{2/3}$ and $1/\log n$. The maximum gap is $O(n^{-2/3}(\log n)^{1/3})$, smaller than the first scale by a vanishing factor. Thus at most $O(\log\log n)$ dyadic scales of the truncated interval remain uncovered, including fixed central scales. Use (Q1) and $\int_I H_n^2=n^2|I|^3$ on each original gap. This proves (G1).

By the chain comparison of [Zhang and Cui §3](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex) the same result holds on arbitrary graphs. To cover ties or endpoint occupations first perturb at each fixed $n$ as in that proof. The Fano factor and site means converge under these perturbations, and $H_n$ depends continuously in $L^2([0,1])$ on the finite list of means by bounded convergence at fixed $n$. Take perturbations changing the noise by at most $n^{-3}$ and this norm by at most $1/n$, and pass to chains without increasing the noise.

## 3. Evaluation under the endpoint law

By [(T)](rigidity.md) the endpoint density coefficient is $\alpha=\sqrt{E/C}$. By [density §4](density.md), $\sqrt s\,\lambda(sx)$ tends to $1/(\alpha\sqrt x)$ in $L^2([1,2])$ as $s\downarrow0$. Summing over dyadic shells, with reflection at one, gives
$$
 \int_{t_n}^{1/2}\left(n h(x)\sqrt x-\frac1\alpha\right)^2\frac{dx}{x}
       =o(\log n),\qquad
 \sum_{i=1}^{n+1}h_i^3\sim\frac{4C}{3E}\frac{\log n}{n^2},        \tag{G3}
$$
where $h(x)=H_n(x)/n$. Indeed the first estimate follows by (G1) and a vanishing mean of the shell errors. For the second use the reflected estimate as well and the triangle inequality in $L^2$. The full squared norm of $H_n$ is $n^2\sum h_i^3$, and each half contributes $(2/(3\alpha^2)+o(1))\log n$.
