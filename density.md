# Strong compactness of the density near a reservoir

Use the notation and estimates of [transport](transport.md). In addition to the design and its blowups we consider all tangents there. Constants on a fixed compact subinterval of $(0,\infty)$ will be uniform for sufficiently small blowup scales and all tangents. No homogeneity is assumed.

## 1. An upper integrability estimate

For each compact interval $I\subset(0,\infty)$,
$$
                        \int_I p^2\,dy\le K_I.                 \tag{10}
$$
This is asserted for all tangents and sufficiently small blowup scales as above.

First take any tangent. Its diagonal $d$ is concave, starts at zero and satisfies $|d(x)|\le \sqrt{Cx}$. Hence it is nonnegative, since a negative slope would force at least linear decay. It is not identically zero. Otherwise (6) makes every typical row piecewise affine with at most one break at the diagonal. The limit at infinity is zero by the tail bound, so continuity, the value zero at the origin and linearity force the whole row to vanish, contradicting (1). Thus $d(x)>0$ for every $x>0$.

For each fixed $x_0>0$, there is a smooth compactly supported test $\phi$ on $(0,\infty)\setminus\{x_0\}$ such that
$$
          F_\phi(x)=-\int u(x,y)\phi''(y)\,dy
$$
is nonzero at $x_0$. Otherwise that horizontal section in the variable $y$ is piecewise affine and the same vanishing argument contradicts $d(x_0)>0$. On a neighborhood $U$ separated from the support of $\phi$ we have $|F_\phi|\ge c>0$. By (2), using a product test, on that neighborhood
$$
             p(x) F_\phi(x)=\int b(x,y)\phi(y)m(dy)
                         \quad\text{for a.e. }x .
$$
Cauchy–Schwarz and (6) bound the squared integral of the right side on $U$ by $\kappa(U)\int\phi^2dm$.

A finite such cover works on $I$ and continues to work, with half the lower bounds, along any blowup sequence converging to the chosen tangent. The integrals and curvature costs are uniformly bounded there by (5) and the mass bound. By subsequence compactness this proves a uniform (10) as $r\to0$, and the same bound passes to every tangent by weak compactness in $L^2(I)$ and the vague convergence, taking a slightly larger interval if needed.

## 2. Translation estimates

For $I$ as in §1 and small $|h|$,
$$
 \int_I\left|\frac1{\sqrt{p(y+h)}}-\frac1{\sqrt{p(y)}}\right|^2dy
                \le K_I |h|,\qquad
 \int_I |p(y+h)-p(y)|dy\le K_I|h|^{1/3}.                         \tag{11}
$$
The first estimate also holds on every interior compact of the original finite interval. All arguments use a fixed interior buffer around $I$.

Write $L=|h|>0$ and use a smoothed jump
$$
     J_L(y)=\frac{2u(y,y)-u(y-L,y)-u(y+L,y)}{L}.
$$
By the fundamental theorem on the two sides of the row and (6),
$$
         \int_I |J_L(y)-\lambda(y)|^2p(y)dy\le K_I L,             \tag{12}
$$
since $J_L$ is a difference of two averages of $a(\cdot,y)$ on the adjacent intervals. The same holds on $I+h$. In (4) take $V(x)=x+h\psi(x)$ where $\psi$ is one on a fixed neighborhood of $I$, supported inside the buffer. Then the right side is at most $K_I h^2$ by the expansion preceding (5), uniformly also at the finite scales. Comparing the two pairs of averages by Cauchy–Schwarz gives
$$
        \int_I |J_L(y+h)-J_L(y)|^2p(y)dy\le K_I h^2/L .
$$
Combining these estimates,
$$
        \int_I \min(p(y),p(y+h))
                      |\lambda(y+h)-\lambda(y)|^2dy \le K_I |h| .
$$
Because $\lambda=1/p$, taking the square root of the integrand bounds the absolute difference of $1/\sqrt p$. This proves the first assertion.

For $P=\max(p(y),p(y+h))$ and $Z$ the absolute difference of the reciprocal square roots, the absolute density difference is bounded by both $P$ and $2P^{3/2} Z$. Hence it is at most $2^{2/3}P^{4/3} Z^{2/3}$. Integrate by Hölder with (10) and the first assertion to get the second bound.

## 3. Thin sets

For each such $I$, including any fixed interior compact of the original interval, there exist constants $c_I,K_I>0$ such that
$$
             \int_I \exp(c_I/\sqrt{p(y)})\,dy\le K_I .             \tag{13}
$$
Here is a dyadic proof. Set $g=1/\sqrt p$, bounded in $L^2(I)$ by (9). For any subinterval $D\subset I$ of length $l$ and mean $g_D$, (11) gives
$$
       \int_D |g-g_D|^2
       =\frac1{2l}\int_{D^2}|g(x)-g(y)|^2dx\,dy \le K_I l
$$
by integrating over displacements $|h|\le l$. Large displacements can use the $L^2$ bound restricted to the two translated pieces in $I$. Consequently the mean absolute deviation is at most a fixed $H>0$. Starting in $D$, take maximal dyadic subintervals on which the average of $|g-g_D|$ exceeds $2H$. Their combined length is at most $l/2$, and the mean of $g$ on each differs from $g_D$ by at most $4H$ by the parent bound. Outside them $|g-g_D|\le2H$ a.e. by differentiation. Iterating inside these intervals starting from $I$ gives geometric length decay at linear thresholds of $g$, proving (13).

For an arbitrary measurable $D\subset I$ of length $l>0$, Jensen's inequality for the exponential and then for the convex reciprocal square yield
$$
            m(D)\ge \frac{c_I^2 l}{\log^2(K_I/l)} .             \tag{14}
$$
We may increase $K_I$ so the logarithm is positive. In particular very thin portions of a scaled design occupy exponentially small fractions of the coordinate interval.

## 4. Quantitative total variation

Denote the original density by $p_1$ and the blowup density by $p_r(y)=r^{-1/2}p_1(ry)$. This scaling convention applies also to dilations of a tangent, which are again tangents. From (10) and a dyadic sum,
$$
             \int_0^t p_r^2\le Kt^2
                    \qquad (t>0,\ rt\text{ sufficiently small}).
  \tag{15}
$$
Indeed on $[s,2s]$ use $p_r(sy)=\sqrt s\, p_{rs}(y)$ and the uniform bound on $[1,2]$. The same procedure gives the bound for all tangents and all $t$.

For fixed $T>0$, the second estimate of (11) extends to $[0,T]$ for positive $h<1$ with a uniform constant for sufficiently small $r$. On a dyadic piece $[s,2s]$ with $h/s$ sufficiently small the cost is at most $K s^{3/2}(h/s)^{1/3}$ by rescaling. All smaller pieces lie in $[0,O(h)]$, costing $O(h^{3/2})$ by the mass bound. This proof includes all tangents.

Let $p,\widetilde p$ be any two densities in this family, or allow the proposed power density $p_*(y)=\sqrt{E/C}\sqrt y$ as well, with $E$ the integral in the [question](https://github.com/OpenRSI-Foundation/physics-commons/issues/9553). Define
$$
             \delta=\sup_{0\le x\le T}\left|\int_0^x(p-\widetilde p)\right| .
$$
Then
$$
             \int_0^T |p-\widetilde p|\le K_T\delta^{1/4}.       \tag{16}
$$
In fact replace the functions on $[0,T-h]$ by their forward averages over length $h$. This costs at most $K_T h^{1/3}$ in $L^1$ by the translation estimate (also immediate for $p_*$). The difference of the averages is bounded by $2\delta/h$. The last piece costs at most $K_T\sqrt h$ by (15). Take $h=\delta^{3/4}$ for small positive $\delta$, use the mass bound for larger values, and send $h$ to zero if $\delta=0$.

Thus every vaguely convergent sequence of blowups at the reservoir converges locally in total variation, since cumulative masses converge uniformly on compact intervals to a continuous limit by monotonicity. Interpolation gives strong local $L^q$ convergence of densities, including at the origin, for $1\le q<2$. Away from zero the reciprocals converge strongly in every finite $L^q$ by (13), positivity and convergence in measure.

In particular the conjecture is equivalent to
$$
              \frac1{r^{3/2}}\int_0^r
                 \left|p_1(x)-\sqrt{E/C}\sqrt x\right|dx\longrightarrow0 .
  \tag{17}
$$
Indeed the proposed cumulative limit implies uniform convergence to the power cumulative function on $[0,1]$ in the scaled coordinates. Apply (16) with $T=1$. The converse follows by integration. The regularity and compactness arguments here apply before identifying the tangent.
