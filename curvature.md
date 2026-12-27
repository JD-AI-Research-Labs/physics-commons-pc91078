# Joint curvature and decay off the diagonal

We work with any scale or tangent from [transport](transport.md). Use $c=u_{xy}$ and $b=u_{xx}$ for the weak derivatives **off** the diagonal. Constants denoted by $K$ may change from line to line.

## 1. Adding both costs

On $J$ we have the Radon measure inequality
$$
 \kappa(dy)\ge
 \left(\int_{x\ne y}|b(y,x)|^2p(x)\,dx
       +p(y)\int_{x\ne y}|c(x,y)|^2\,dx\right)dy.              \tag{K1}
$$
In the proof of (6), retain both disjoint sets $D\times(J\setminus U)$ and $(J\setminus U)\times D$ in (5), where $D$ is compactly contained in the open interval $U$, $\psi=1$ on $D$ and $0\le\psi\le1$ with support in $U$. On the first set these are horizontal difference quotients of $a$, on the second vertical ones. The joint squared norm in $L^2(dx\,p(y)dy)$ has limsup at most $\kappa(U)$. Take a weakly convergent subsequence in the joint space. A smooth test compactly supported in either open piece, divided by $p(y)$, belongs to that space by (9). Testing against it identifies the weak limits with ordinary distributional derivatives by translating the test in the corresponding coordinate. The boundary of each rectangle has zero area. Countably many rectangles cover the open triangles. The mixed derivative there is symmetric by symmetry of $u$.

Exhaust $U$ by such $D$. Relabeling variables on the first piece gives the integral in (K1) over $y\in U$, $x\notin U$, at cost at most $\kappa(U)$ **in total**. Partition an arbitrary relatively compact open interval into successively finer dyadic subintervals $U$ as in (6). The costs sum to at most its curvature mass and the cut points are Lebesgue null. Fatou gives the full bound on that interval, hence (K1).

## 2. Derivatives on separated rectangles

Off the diagonal there are continuous representatives of $a,c$ and a continuous function $P$ with
$$
      u_{xx}(dx,y)=P(x,y)m(dx),\quad P(x,y)=-P(y,x).           \tag{K2}
$$
The section identity holds at every interior $y$, so $b(x,y)=P(x,y)p(x)$ a.e. Continuity and (8) give antisymmetry by full support. For $0<x\le y/2$, $y\in J$ we have uniformly
$$
 \begin{aligned}
 |a(x,y)|&\le K y^{-1/2},& |a(y,x)|&\le Kx y^{-3/2},\\
 |c(x,y)|&\le K y^{-3/2},& |P(x,y)|&\le Kx y^{-3}.
 \end{aligned}                                                 \tag{K3}
$$

Here is the derivation from [Soga §§3–4,7](https://github.com/gawakkyu0603-bit/physics/blob/49810b82790525eb0aaa798898b97f8c49c56c49/OpenRSI-Physics/physics-commons-pc91078/solution.md). Take a bounded open rectangle with disjoint closed coordinate intervals, whose sides may lie on the finite boundary. On that rectangle (2) gives the harmonic equation
$$
 \int u_x v_x\,dx\,m(dy)+\int u_y v_y\,m(dx)\,dy=0
$$
for smooth tests with compact support there. Subtract the bilinear interpolation of the values at the corners, which satisfies the same equation. Each remaining boundary trace is in $H^1_0$ of its side by (1).

On either coordinate interval $D$ the compact embedding from $H^1_0(D)$ with derivative norm to $L^2(m|_D)$ is injective with dense range by full support and continuous approximation. Its singular vectors give Dirichlet eigenfunctions $e_i$, orthonormal in $L^2(m|_D)$, with $e_i''=-\lambda_i e_i m$, $\lambda_i>0$, and $e_i/\sqrt{\lambda_i}$ orthonormal and complete in $H^1_0$. Applying Parseval to point evaluation gives $\sum_i e_i(z)^2/\lambda_i\le |D|$. Integrating yields $\sum_i\lambda_i^{-1}\le |D|\,m(D)$. Also $\|e_i'\|_\infty\le\lambda_i\sqrt{m(D)}$ by the variation bound from the equation and the endpoint conditions. The derivative is continuous since $m$ is atomless.

For a side trace with coefficients $\alpha_i$ in the tangential basis, use the extension
$$
      \sum_i \alpha_i e_i(z)B_i(w)
$$
in tangential and normal coordinates $(z,w)$. Here $B_i''=\lambda_i B_i m$ has value one at the source side and zero at its opposite. Minimize $\int|B_i'|^2\,dw+\lambda_i\int B_i^2\,dm$ for these endpoints. The minimizer is between zero and one by truncation, is convex and monotone, and its cost is at most $K(1+\lambda_i)$ by the affine competitor. Each term satisfies the harmonic equation. Since $\sum_i \lambda_i\alpha_i^2<\infty$, the extension converges uniformly by the point evaluation bound and in both mixed energies by orthogonality and the cost estimate. After adding all four extensions and the bilinear term, the difference from $u$ has zero boundary values and zero mixed energy. Indeed use the difference as test by approximation. The product Dirichlet expansion of a continuous zero-boundary test with both mixed energies finite has summed squared derivative norms $\sum_{i,j}(\lambda_i+\widetilde\lambda_j)|a_{ij}|^2$ by Parseval on sections, using tildes for the other interval. Finite truncation followed by smooth approximation of the individual factors in $H^1_0$ suffices for the homogeneous equation. Full support and continuity then force the difference to vanish.

At a fixed positive distance from its source side, $|B_i|+|B_i'|\le K_j(1+\lambda_i)^{-j}$ for each $j$. For clarity orient the normal coordinate from zero to one in value. By convexity and the interval mass lower bound in [transport §1](transport.md),
$$
 B_i(w+h)\ge B_i(w)(1+c_0\lambda_i h^{5/2})
$$
whenever the interval fits, using its first half in the integrated equation. Iterate $j$ times over half the available distance and use a forward secant to bound the derivative, as in Soga (10). Thus the extension series can be differentiated once in either or both variables, and twice in one variable against $m$, with locally uniform convergence of the coefficients. Indeed $|\alpha_i|$ is bounded by the side $L^2(m)$ norm, $\|e_i\|_\infty\le\sqrt{|D|\lambda_i}$ and $\sum_i\lambda_i^{-1}$ is bounded. This proves the continuous representations in (K2) and for $a,c$.

Normalize the larger coordinate to one by dilating by $y$. In the new coordinates $(X,Y)$ corresponding to the smaller and larger argument use the rectangle
$$
 (0,5/8)\times(3/4,\min(5/4,B/y)).
$$
The bilinear part vanishes at $X=0$, so its $Y$-derivative is $O(X)$ and its other first and mixed derivatives are bounded. The source at $X=0$ is absent. A source at $Y=\min(5/4,B/y)$ can occur only when that side is at $5/4$, since on a finite terminal boundary $u$ vanishes. The side lengths are uniformly bounded below and all the nonzero sources are uniformly separated from the region $0\le X\le1/2$, $7/8<Y<\min(9/8,B/y)$. All constants above are uniform by (1) and the mass bounds.

In a term from the $X=5/8$ side the normal factor at $X$ vanishes at zero and is bounded by $K_j X(1+\lambda_i)^{-j}$ by the derivative estimate. In a term from a constant-$Y$ side the tangential factor at $X$ vanishes at zero and has size at most $K X\lambda_i$. Thus the large-coordinate first derivative and the pure second-derivative coefficients against the scaled measure are $O(X)$, while the other first derivative and the mixed derivative are $O(1)$. For the mixed derivative use one derivative of each factor. In all cases $j=5$ suffices for summation. These calculations apply directly on tangent rectangles by the same expansion argument. Returning from $y^{-1/2}u(yX,yY)$ and $y^{-3/2}m(y\,\cdot)$ gives (K3), since the coefficient against the scaled measure is $y^2P(yX,yY)$.

## 3. End contributions

In particular for $1\le y\le2$ and $0<x<1/2$, $|c(x,y)|\le K$ and $|b(x,y)|\le Kx p(x)$ a.e. For $0<t<1/2$ and $R>4$ let $G$ denote the integrand in (K1) before integration in $x$. Then
$$
 \begin{aligned}
 \int_{J\cap(0,t)} G(y,x)\,dx
      &\le K(t^{7/2}p(y)^2+t p(y)),\\
 \int_{J\cap(R,\infty)}G(y,x)\,dx
      &\le K(R^{-9/2}p(y)^2+R^{-2}p(y)).
 \end{aligned}                                                 \tag{K4}
$$
Indeed use (K3) and $\int_{x>R} x^{-6}m(dx)\le K R^{-9/2}$ by the upper mass bound and dyadic summation. Both right sides have uniformly bounded integrals over $[1,2]$ for all tangents and sufficiently small blowup scales, by [(10)](density.md). Also the energy tail $\int_{x>R}|a(x,y)|^2 dx$ is $O(R^{-2})$ by (K3). On tangents even $\int_{x>R} b(x,y)^2 dx\le K R^{-4}$ by (15) and a dyadic sum. The estimates extend to any fixed compact interior range of $y$ with adjusted constants.

## 4. Traces in both directions

With $a_\pm(y)=a(y\pm,y)$, almost everywhere on $J$,
$$
  a_-+a_+=d',\qquad a_- -a_+=\lambda=1/p,\qquad
  a(x,x-)=a_+(x),\qquad a(x,x+)=a_-(x).                      \tag{K5}
$$
The second identity is (8)–(9). For the first take $[u(y+t,y)-u(y-t,y)]/t$ for $t>0$. On a compact interior interval this tends in $L^1(dy)$ to the sum of the two traces. In fact (7) and its proof give local integrability of each trace by Cauchy–Schwarz with $p$ and $1/p$. The pointwise error is at most $2\sqrt t$ times the row $L^2$ norm of $b$ over a slightly enlarged interval off the diagonal. This norm too is locally integrable in $dy$ by (6) and (9). By symmetry the second term in the numerator is $u(y,y-t)$, the first function shifted by $-t$. The distributional limit is therefore $d'$ by uniform convergence on compact intervals of $u(y+t,y)$ to $d(y)$.

For the vertical traces, $c$ is locally integrable up to the diagonal on each triangle by (K1) and (9). In particular $a(x,x-t)$ tends in local $L^1(dx)$ to the lower vertical trace as $t\downarrow0$, by integration of $c$ over the intervening strip. It differs from $a_+(x-t)$ by at most $K\sqrt t$ in local $L^1$, by the same bound on the row norm of $b$. The latter translates tend to $a_+$ in that space. The other vertical trace follows by taking $x+t$ in the second coordinate. The continuous representatives from §2 agree on the open triangles with the absolutely continuous sections for almost every fixed coordinate, so evaluation on the translated lines is valid.
