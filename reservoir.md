# Relative counting down to the scale of the excess noise

Use [the network notation](networks.md). Define
$$
             \epsilon=n(F-F_n)+\frac{\log(2n)}n .
$$
For any sequence of networks and any $r=r_n\downarrow0$ with $\epsilon/r^{3/2}\to0$,
$$
  \boxed{\quad\sup_{0\le z\le T}
   \frac{|\nu([0,rz])-\mu([0,rz])|}{r^{3/2}}\longrightarrow0
                    \quad(T<\infty).\quad}                       \tag{R1}
$$
This includes the open upper endpoint convention and reflection at the other reservoir. In particular at the optimum up to $O(n^{-2}\log n)$ noise error we can take **every** $r\gg(\log n/n)^{2/3}$. For general excess noise the exponent $2/3$ cannot be increased. The [continuum theorem](rigidity.md) identifies the comparison law explicitly. The [local estimate](local.md) later removes the logarithmic loss from this preliminary bound.

## 1. Keeping mass from escaping to the origin

Write $A=n(F-1/3)/2$. By (F18), $A\le C+K\epsilon$. For the chain potential gaps in [networks §2](networks.md), the bounds there give
$$
 M=\sum_i h_i^3\le K\epsilon/n,\qquad
 \max_i h_i\le K\epsilon^{2/3},\qquad
 T_h(f)\ge C-K\epsilon.
$$
The second estimate uses $1/n\le K\epsilon$. For a fixed $0<s<1$ interpolate $f$ linearly in $[0,s]$ in each variable, keeping the values at 0 and $s$ and leaving the rest unchanged in that variable. Denote the result by $v$. Interpolation in the differentiated variable decreases each row energy by Cauchy–Schwarz. The other interpolation multiplies the derivative of the row at $s$ by $y/s$ when $0\le y\le s$. Thus
$$
 E_y(v)\le C\min(1,(y/s)^2),\qquad
 |T_h(v)-T_h(f)|\le K\sqrt s\,(s+\max_i h_i).
$$
Indeed only gaps starting below $s$ are affected and both functions have magnitude at most $\sqrt{Cs}$ at the corresponding pairs by symmetry and the row bounds. Apply (F21) to $v$ and drop the nonnegative cubic term. We obtain, uniformly for $0<t<1/2$,
$$
                     \nu([0,t])\le K(t^{3/2}+\epsilon).           \tag{R2}
$$
Here $s=2t$ and $\sqrt s\,\epsilon^{2/3}\le K(s^{3/2}+\epsilon)$. The estimate concerns actual counts even at the zero endpoint.

The inequalities for this argument hold also with tied potentials and at the endpoints. One may perturb at each fixed $n$ as in Zhang and Cui §3 and choose the perturbation small enough in all site means and the noise. Specifically $M$ and $T_h$ for continuous tests pass to the limit. To obtain the count bound use $t+\eta$ and let $\eta\downarrow0$. For the smooth tests used in the next step the energy pairings against $f$ also pass by integration by parts in the differentiated coordinate. Alternatively choose perturbations of size $o(r)$ in every site mean and $o(\epsilon/n)$ in noise, and use continuity of the limiting cumulative functions after scaling.

## 2. A second measure for the same kernel

Pass to a tangent $(u,m)$ of $f,\mu$ at the scales $r$, as in [transport §1](transport.md). Along a further subsequence $\rho_n=r^{-3/2}\nu(r\,\cdot)$ has a vague limit $\rho$ on the closed half-line by (R2), with no atom at zero. We claim the **same kernel** satisfies
$$
     \int u_x(x,y)g_x(x,y)\,dx\,\rho(dy)=\int g(x,x)\,dx          \tag{R3}
$$
for symmetric smooth tests compactly supported in the open quadrant. Interpret the left side also as $-\int u g_{xx}\,dx\,d\rho$. Use (F22) with $\sqrt r\,g(x/r,y/r)$. Its squared energy against $\nu$ is at most $K_g r^{3/2}$ by (R2). The error divided by $r^{3/2}$ is $O_g(\sqrt{\epsilon/r^{3/2}})$. The rescaled mesh has maximum gap $O(\epsilon^{2/3}/r)=o(1)$, so the trace sum converges by uniform continuity, including the two adjacent arguments instead of identical ones. For the other term integrate by parts in $x$ and use local uniform convergence of the rescaled kernels and vague convergence. This gives (R3).

We prove a uniqueness property on the half-line. Any locally finite positive measure $\rho$ on the open half-line satisfying (R3) equals $m$ there. No growth assumption at infinity is necessary.

On any two disjoint compact interior intervals, in a neighborhood of their product,
$$
                     u_{xx}(dx,y)=K(x,y)m(dx)                     \tag{R4}
$$
in the first variable at **every** $y$, with a continuous bounded factor on the product. This is precisely [(K2)](curvature.md) with $K=P$. In particular the factor is bounded uniformly across magnifications on each fixed pair of separated compact intervals, by the spectral proof there and the uniform mass bounds.

Fix $x_0>0$. As in [density §1](density.md), choose a smooth test $\phi$ compactly supported away from $x_0$ with
$$
        F_\phi(x_0)=-\int u(x_0,y)\phi''(y)\,dy\ne0 .
$$
This uses the positive diagonal and the zero tail of the row. Shrink to a neighborhood of $x_0$ where $F_\phi$ is bounded away from zero and apply (R3) to symmetrized products supported off the diagonal. By (R4),
$$
                 F_\phi(x)\rho(dx)
                =m(dx)\int K(x,y)\phi(y)\,\rho(dy)
$$
there. One can split the support into finitely many small intervals to apply (R4). Hence $\rho$ has locally bounded density with respect to $m$. Now the integration by parts giving (8) applies with $\rho$ on every compact subinterval, since the same row traces and local integrability bounds are valid. The off-diagonal terms are absolutely continuous with respect to planar area. The diagonal part gives $\lambda(y)\rho(dy)=dy$, so $\rho=m$ by (9).

We have therefore identified every subsequential limit of the scaled empirical measure with the simultaneous limit of the continuum design. That limit has no atoms anywhere, so cumulative convergence on each compact interval is uniform for both conventions, by finite grids and monotonicity. This proves (R1).

## 3. Sharpness with respect to the excess

Take integers $k\gg\log n$ with $k=o(n)$. Start with the quantile chain of [the upper estimate](upper.md) on $n-k$ sites. Attach $k$ new leaves to the empty reservoir only, each at any positive rate. They are always empty in stationarity. The augmented graph is connected, and the original injection process is unchanged. If connectivity of the sites after removing the reservoirs is desired, connect the leaves also to the nearest chain site with sufficiently small positive rates. At each fixed $n$ the stationary statistics and long-time Fano factor converge to the unperturbed ones as those rates tend to zero. Indeed the unperturbed finite chain has a unique closed communicating class with a simple stationary eigenvalue, so the stationary projection and inverse on its complement are continuous. Equivalently use the pair system in Zhang and Cui §2. Choose the perturbations so the noise changes by $o(k/n^2)$ and all new site means are $o((k/n)^{2/3})$.

By (F18) for both sizes and the matching quantile-chain bound, $\epsilon\sim 2C k/n$. For $r=c(k/n)^{2/3}$ with $c>0$ sufficiently small, the continuum mass is less than $k/(2n)$ by its upper bound, but the empirical mass is at least $k/n$. Thus the relative comparison can fail already at a fixed multiple of $\epsilon^{2/3}$. For the optimal scale and a sharper version of this example, see [local §4](local.md).

## 4. Small intervals inside the scaled region

Let $D$ be a fixed compact subinterval of $(0,\infty)$. Put $\rho_r=r^{-3/2}\nu(r\,\cdot)$ and $\tau=\epsilon/r^{3/2}$. Uniformly for sufficiently small $r,\tau$, every interval $I\subset D$ of length $l$ satisfies
$$
                \rho_r(I)\le K_D(\sqrt l+\tau^{1/8}).            \tag{R5}
$$
This includes singletons and is useful even for much smaller lengths than the largest scaled mesh gap.

Here are the details. For each tangent kernel cover $D$ by finitely many open intervals with a fixed buffer in which a corresponding $F_\phi$ from §2 is strictly positive, changing the sign of $\phi$ as necessary. The cover and positive lower bounds with a factor of two loss continue to work under local uniform convergence. In the separated rectangles (R4) holds for the scaled finite designs as well with uniformly bounded $K$. Indeed all factors used in its proof are bounded uniformly on fixed rectangles by the interval mass bounds, (1) and the uniform distance from each side. In particular the sum of inverse squared eigenvalues is bounded by the squared Hilbert–Schmidt norm of the one-dimensional Green operator, bounded uniformly there. By compactness the estimates below can use fixed constants for all small scales. Equivalently a violating sequence with diverging required constants could be extracted to a single tangent with such a cover.

It suffices by (R2) to treat small lengths. Set $h=\max(l,\tau^{1/4})$ and choose a smooth cutoff $\psi$ equal to one on $I$, valued in $[0,1]$, supported in an interval of length at most $4h$ inside a chosen buffer and with $|\psi'|\le K/h$. Use $g(x,y)=\psi(x)\phi(y)+\phi(x)\psi(y)$ in the scaled test of (R3) **before** passing to the limit. The discrete trace vanishes since the mesh is $O(\tau^{2/3})$ and the supports have fixed separation. The scaled squared energy against $\rho_r$ is $O(1/h)$ by (R2). Consequently (F22) and (R4) imply
$$
         c\,\rho_r(I)
          \le K\left(m_r(\operatorname{supp}\psi)
                                +\sqrt{\tau/h}\right),
          \qquad m_r=r^{-3/2}\mu(r\,\cdot).
$$
Indeed in the term with $\phi$ in the differentiated coordinate integrate by parts against $\phi''$ to obtain $F_\phi$ for the scaled finite kernel. For the other term use (R4) and bounded scaled mass on the support of $\phi$. Now (10) gives $m_r(\operatorname{supp}\psi)\le K\sqrt h$. This proves (R5).
