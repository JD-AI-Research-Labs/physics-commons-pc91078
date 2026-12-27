# The leading correction for quantile chains

Use the notation of [the quantile construction](upper.md) and [the network bounds](networks.md). The chain here always has the quantiles of the original minimizing law as its occupations. Set $N=n+1$, $\delta=1/N$, $t_0=N^{-2/3}$. Write $\lambda=1/p$ as in (9). We will show
$$
 \frac{n(F-1/3)}2
       \le C+\delta\int_{t_0}^{1-t_0}
           \left(\frac{d'(x)^2}{2}-\frac{\lambda(x)^2}{6}\right)dx
          +o(\delta\log N).                                    \tag{Q6}
$$
This bound holds without assuming convergence to the proposed power profile.

## 1. Splitting the row energy

Put
$$
 e_L(x)=\int_{y<x}a(x,y)^2\,\mu(dy),\qquad
 e_R(x)=\int_{y>x}a(x,y)^2\,\mu(dy),\qquad
 C_L(x)=\int_{y<x}a(y,x)^2\,dy .
$$
Use $a_\pm(x)=a(x\pm,x)$. By [networks §1](networks.md) and (8),
$$
               a_-+a_+=d',\qquad a_- -a_+=\lambda .
$$
The variation proof of [upper §3](upper.md) gives local absolute continuity of $e_L,e_R$ with
$$
             e_L'=p a_+^2+2\int_{y<x}a(x,y)b(x,y)\,\mu(dy),
                     \qquad e_L'+e_R'=-2d'.                    \tag{Q7}
$$
In the first formula integrate the derivative of $\mathbf1_{x>y} a(x,y)^2$ over the spectator. The new boundary term is the right trace squared.

We justify the mixed derivative needed below. Off the diagonal, $c=\partial_y a$ exists weakly and for any open $I\Subset(0,1)$
$$
             \int_I p(y)\int_{x\ne y}|c(x,y)|^2\,dx\,dy
                           \le\kappa(I).                         \tag{Q8}
$$
This follows by retaining just the second term of [(K1)](curvature.md). In distributions $c(x,y)=c(y,x)$ off the diagonal by symmetry of $f$. Consequently on compact intervals of $x$,
$$
            \int \left(\int_{y\ne x} c(x,y)^2\,dy\right)^{1/2}dx
                             <\infty
$$
by (Q8), symmetry and (9).

By [(K5)](curvature.md), the vertical traces of $a(x,y)$ at $y=x$ from below and above are $a_+(x)$ and $a_-(x)$, respectively.

The function $C_L$ is locally absolutely continuous up to taking a representative, with $0\le C_L\le C$ and
$$
               C_L'=a_-^2+2\int_{y<x} c(x,y)a(y,x)\,dy .
$$
Indeed differentiate $\mathbf1_{x>y}a(y,x)^2$ in $x$ at fixed $y$. The trace just established gives the boundary term. Integrability of the regular term follows from (1), (Q8) and (9).

For a.e. $x$, the regular terms in (8) give $b(x,y)p(y)=-p(x)b(y,x)$ for a.e. $y<x$. Thus
$$
 \begin{aligned}
 \lambda(x)e_L'(x)
   &=a_+^2-2\int_{y<x}a(x,y)b(y,x)\,dy\\
   &=a_+^2-2a_+ a_-+2\int_{y<x} c(x,y)a(y,x)\,dy\\
   &=a_+^2-2a_+ a_-+C_L'-a_-^2 .
 \end{aligned}
$$
The integration by parts is first on a truncated interval in $y$. At zero use $|a(x,y)|\le K y x^{-3/2}$ and $|a(y,x)|\le K x^{-1/2}$ for $2y<x$, by [Soga (11), (13)](https://github.com/gawakkyu0603-bit/physics/blob/49810b82790525eb0aaa798898b97f8c49c56c49/OpenRSI-Physics/physics-commons-pc91078/solution.md). These a.e. bounds suffice by taking typical cutoffs. The original integral is absolutely convergent locally in $x$ after multiplication by $p(x)$ by (1), (6), and the last integral exists by the estimate for $C_L'$. Combining with (Q7) now gives the identity
$$
          \frac{\lambda}2(e_R'-e_L')
              =2a_-a_+-C_L'=\frac{d'^2-\lambda^2}{2}-C_L'.
  \tag{Q9}
$$

## 2. Replacing cell lengths by reciprocal densities

Use the interior cell groups at scale $s$ in [upper §1](upper.md), with each group contained in an interval $J$ at distance comparable to $s$ from the nearer endpoint. On groups near the left endpoint, uniformly as $s\to0$,
$$
                     \int_J (|e_L'|^2+|e_R'|^2)\,dx\le K.         \tag{Q10}
$$
Indeed $p a_+^2$ is bounded by $K(p/s+\lambda)$, whose norm is bounded by (10), (15) and (Q1). For the integral term of (Q7) use
$\int_{y<x}a(x,y)^2\,\mu(dy)\le K\sqrt s$
from the proof of (Q5), then integrate the other squared factor by (6). Finally $\|d'\|_{L^2(J)}\le K$. Reflect for right groups. We need (Q10) only near the endpoints.

Put $H(x)=h(x)/\delta$ with $h$ the length of the containing cell. Along any sequence of left groups with
$s\to0$ and $\rho=\delta/s^{3/2}\to0$,
$$
            \int_{\rm group}|H-\lambda|^2\,dx=o(1).
  \tag{Q11}
$$
In the coordinates $x=su$, these are the $L^2(du)$ differences of $\sqrt s H(su)$ and $1/p_s(u)$ on a fixed compact subset of $(0,\infty)$, with $p_s(u)=s^{-1/2}p(su)$. The scaled cell lengths have maximum $O(\rho^{2/3})$ by the interval mass lower bound. On each cell $\sqrt s H(su)$ is the reciprocal of the Lebesgue average of $p_s$ on that cell, since the rescaled mass is $\rho$.

Extract a tangent and use the strong $L^1$ convergence of the densities in [density §4](density.md). The cell averages differ in $L^1$ on the groups from the limiting density by $o(1)$ as well. This follows by the contraction of averaging in $L^1$, then continuous approximation of the limit on the fixed compact interval and uniform smallness of the cell lengths. The limit density is positive a.e., so the reciprocals differ in measure by $o(1)$. Both reciprocals have bounded $L^3$ norm by (9) in the scaled coordinates and Jensen for the reciprocal cube. This proves (Q11) along the extraction, hence along the original sequence. Again the right side follows by reflection.

On every group $\int(H^2+\lambda^2)\le K$ by (Q1)–(Q2). Therefore
$$
     n\sum_{i=1}^{N} h_i^3
        =\delta\int_{t_0}^{1-t_0}\lambda^2\,dx+o(\delta\log N).
  \tag{Q12}
$$
Indeed (Q11) gives $o(1)$ for the integrated difference of squares per group under its two limiting conditions. For any error tolerance all groups with $s$ and $\rho$ sufficiently small satisfy that tolerance. Only boundedly many of the $O(\log N)$ groups are left for each fixed tolerance, since $s$ decreases dyadically down to order $\delta^{2/3}$. The extreme cells cost $O(\delta)$ after multiplication by $n$. Moving either inner cutoff from its extreme quantile to distance $t_0$ costs $O(\delta)$ by comparability to $t_0$ and (Q1). Finally $n\delta^2=\delta(1-\delta)$.

## 3. The endpoint quadrature

Include both extreme spectator cells in $S$ of (Q4), writing $\overline S$ for the result. For any interior cell $I=(l,r)$ of length $h$ its contribution is exactly $h(e_L(l)+e_R(r))$. This follows from sampling the left endpoint for every spectator to the left of the cell and the right endpoint for every spectator to the right, with none inside. Subtracting $\int_I e$ gives
$$
 \frac h2 \int_I(e_R'-e_L')\,dx
               + \int_I (x-(l+r)/2)e'(x)\,dx.                  \tag{Q13}
$$
For the first term replace $h$ by $\delta\lambda(x)$ inside the integral. The cost on groups with $s,\rho\to0$ is $o(\delta)$ by (Q10) and (Q11). For any remaining groups the full quadrature difference is bounded in absolute value after summation by $K\delta$. To see the absolute bound, use (Q7) and, on left groups, the same estimates as for (Q5) on $\int h(|e_L'|+|e_R'|)$. For clarity the trace part costs at most
$$
  K\int_{\rm group} h(p/s+\lambda)
       \le K\delta
$$
because $\int_{\rm group}hp=\delta\sum_{I\ {\rm in\ group}} |I|\le K\delta s$, and $\int h\lambda\le K\delta$ by (Q1)–(Q2). The $ab$ and $d'$ terms are bounded in (Q5). The replacement term with $\delta\lambda$ costs $O(\delta)$ on these same groups by the identical estimates with $h$ replaced by $\delta\lambda$, since $\int \lambda p=O(s)$ and $\int\lambda^2\le K$ on a group. Equivalently the $ab$ term uses $(\int_{y<x}a^2d\mu)^{1/2}\le K s^{1/4}$, (6), and $\|\lambda\|_{L^2(J)}\le K$.

For the centered second term of (Q13), use $e'=-2d'$ and subtract a constant on each cell. The sum of absolute costs on a group is at most $K\max h_i^2/\sqrt s$, with the maximum over its cells, by monotonicity of $d'$ and (Q1). Since every length is $O(\delta^{2/3})$ this is $O(\delta\sqrt{t_0/s})$, summable to $O(\delta)$ over all groups.

Thus the same group summation as in (Q12), the $O(\delta)$ extreme-cell costs from [upper §3](upper.md), and (Q9) give
$$
 \overline S-C
       =\frac{\delta}2\int_{t_0}^{1-t_0}
                    (d'^2-\lambda^2)\,dx+o(\delta\log N).
$$
Here the integral of $C_L'$ on the whole interior range costs at most $C$ by its bounded primitive. The changes of cutoffs on the remaining terms use (Q1). Since $T_n^2\le n\delta D_n\overline S$ and $n\delta\le1$, combining with (Q12) proves (Q6).
