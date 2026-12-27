# Exact transport and the diagonal curvature

We use the finite-interval minimizer $\mu$, saddle kernel $f$ and constant $C$ of [Zhang and Cui, §§5,7–8](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex), together with the half-line compactness of [Soga, §§1–7](https://github.com/gawakkyu0603-bit/physics/blob/49810b82790525eb0aaa798898b97f8c49c56c49/OpenRSI-Physics/physics-commons-pc91078/solution.md). These research contributions are subject to their own review. For completeness [the input proofs](inputs.md) give the needed implications and order of argument. For $0<r\le1$ let
$$
 B=1/r,\quad J=(0,B),\quad m(dy)=r^{-3/2}\mu(r\,dy),\quad
 u(x,y)=r^{-1/2}f(rx,ry).
$$
We also use $B=\infty$ for any joint limit along $r\to0$, with $m$ converging vaguely and $u$ locally uniformly on the closed half-line and quadrant.

## 1. Inputs

We list precisely the facts we use. Write $a(x,y)=u_x(x,y)$ for the horizontal section derivative and $d(x)=u(x,x)$. The kernel $u$ is continuous, symmetric, zero at the finite boundary, and
$$
  E(y)=\int_J a(x,y)^2 dx\le C \quad(y\in J),\qquad
  E(y)=C\quad(m\text{-almost everywhere}).
  \tag{1}
$$
In the half-line case $|u(x,y)|\le K y/\sqrt{x}$ for $x>2y$ by integrating Soga (13) from the zero boundary and passing to the limit. The measure $m$ has no endpoint atoms,
$m(I)\ge c |I|^{3/2}$ on every interval $I\subset J$, and
$m([0,t])\le Kt^{3/2}$. These are Soga (2), (7) and the upper mass bound at zero. Interior atoms are also excluded in Soga §7, but can be allowed here until (9). By (6), (12) there, for smooth compactly supported tests,
$$
  \int_{J^2} a(x,y)[v_x(x,y)+\partial_x(v^\top)(x,y)]\,dx\,m(dy)
         =2\int_J v(x,x)\,dx,\qquad v^\top(x,y)=v(y,x).
  \tag{2}
$$
In the finite case this extends to continuous tests vanishing on the perimeter with finite section energies in the two mixed norms by Soga §3. Also for finite $B$, scaling the transport identity (5) of Zhang and Cui gives
$$
        e(x):=\int_J a(x,y)^2m(dy)=3C r^{-1/2}-2d(x)
                 \quad\text{for a.e. }x\in J .
  \tag{3}
$$

## 2. A finite deformation

For any smooth increasing diffeomorphism $V:J\to J$ equal to the identity outside a compact subinterval, we claim
$$
  \int_{J^2}V'(x)|a(Vx,Vy)-a(x,y)|^2\,dx\,m(dy)
   \le -2\int_J [d(Vx)-d(x)+(V'(x)-1)d(x)]\,dx .
  \tag{4}
$$
In particular this estimate is independent of the divergent constant in (3).

For finite $B$, the integral of $V'a(Vx,Vy)^2$ is $\int E(Vy)m(dy)\le C m(J)$ by a change of variable in $x$ only. The integral of $V'a(x,y)^2$ is $C m(J)+\int(V'-1)e$. The cross term before multiplication by $-2$ is $\int d(Vx)\,dx$ by (2) with $v(x,y)=u(Vx,Vy)$, which is an allowed test by the row bound and symmetry. Likewise $\int d=Cm(J)$ by taking $v=u$. Substituting (3) proves (4).

Take any half-line limit. The right side converges by compact support of $V-\mathrm{id}$. For the left side use the dual formula for the squared norm, testing against smooth compactly supported functions in $J^2$. The linear part converges by integration by parts in $x$, since $V'(x)a(Vx,Vy)=\partial_x[u(Vx,Vy)]$. The quadratic cost converges by vague convergence. Taking the supremum proves (4) also in this case.

Now put $V(x)=x+h\psi(x)$ for real $\psi\in C_c^\infty(J)$ and small signed $h$. Changing variables by the inverse gives
$$
 (V^{-1})'=1-h\psi'+\tfrac12 h^2(\psi^2)''+O_\psi(|h|^3)
$$
uniformly with compactly supported error. Hence
$$
 \limsup_{h\to0} \int_{J^2}
   \left|\frac{a(Vx,Vy)-a(x,y)}{h}\right|^2\,dx\,m(dy)
       \le -\int_J d(x)(\psi^2)''(x)\,dx .                     \tag{5}
$$
In particular $d$ is concave. Indeed the right side is nonnegative, and an arbitrary nonnegative smooth test $\phi$ is approximated by squares $\chi^2(\phi+\epsilon)$ with $\chi$ compactly supported and one near its support. Write $\kappa=-d''$ for the resulting positive Radon measure. Its mass on a compact interval with a fixed interior buffer is bounded uniformly in all scales by (5) or integration against a smooth cutoff, since $|d(x)|\le\sqrt{Cx}$ by (1).

## 3. Second derivatives all the way up to the diagonal

For $m$-a.e. $y$ the function $a(\cdot,y)$ has weak derivative $b(\cdot,y)$ separately to the left and right of $y$, and for every open interval $I\Subset J$,
$$
   \int_J\int_{I\setminus\{y\}} |b(x,y)|^2\,dx\,m(dy)
                   \le\kappa(I).                               \tag{6}
$$
To see this, take a compact subinterval $K$ inside an open interval $U\Subset J$, with $\psi=1$ on $K$, $0\le\psi\le1$ and support in $U$. On $x\in K$, $y\notin U$, (5) controls pure horizontal difference quotients. By weak compactness in $L^2(dx\,m(dy))$ and testing in $x$ on the interior of $K$, this gives the weak derivative there with squared integral at most $\kappa(U)$. Tensor tests and separability give the section interpretation. Countably many such rectangles suffice to cover the open triangles. Exhaust $U$ by $K$ to retain the same bound on $U\times(J\setminus U)$.

Subdivide $I$ into successively finer equal dyadic intervals, omitting endpoints. Apply this last bound with $U$ each open subinterval and sum. The cost is at most $\kappa(I)$, even if some subdivision points carry curvature mass. Almost every $x$ avoids the cut points and for every $y\ne x$ the two coordinates eventually lie apart. Fatou proves (6).

In particular, on compact interior intervals the two traces $a(y-,y)$ and $a(y+,y)$ exist for $m$-a.e. $y$. Set
$$
               \lambda(y)=a(y-,y)-a(y+,y).
$$
For $I\Subset I'\Subset J$, the one-dimensional estimate on either side of $y\in I$ gives
$$
  |a(y\pm,y)|^2\le C/\ell + 2\sqrt C\,\|b(\cdot,y)\|_{L^2(I'\setminus\{y\})}
$$
for any fixed positive $\ell<\mathrm{dist}(I,\partial I')$. Average the fundamental theorem for the square on a segment of length $\ell$ and use (1). Thus
$$
         \int_I|\lambda|^4 dm \le K_{C,\ell}\big(m(I)+\kappa(I')\big).
  \tag{7}
$$
Integrate (2) by parts on the two sides. With the transpose denoted by swapping coordinates, the resulting measure equality has diagonal and off-diagonal parts
$$
 \lambda(y)m(dy)=dy,\qquad
 b(x,y)\,dx\,m(dy)+b(y,x)\,dy\,m(dx)=0
                   \quad(x\ne y).                              \tag{8}
$$
Indeed the regular terms are locally finite by (6) and charge no part of the diagonal. The jump terms each give the same diagonal measure, finite by (7).

## 4. Elimination of the singular part

Let $Z$ be a Lebesgue null set carrying the singular part of $m$. On $y\in Z$ the transposed term of the second identity in (8) vanishes. Hence for $m$-a.e. $y\in Z$, $b(\cdot,y)=0$ off $y$. The jump is zero too by the first identity. These sections are therefore affine on all of $J$. They vanish identically, by the zero boundary values on a finite interval or by the zero value at zero and finite energy on the half-line. This contradicts saturation (1) on any positive mass of such rows. Thus
$$
  m(dy)=p(y)\,dy,\qquad 0<p<\infty\ \text{a.e.},\qquad
  \lambda=1/p,\qquad
  \int_I p^{-3}\,dy\le K_{C,\ell}\big(m(I)+\kappa(I')\big).
  \tag{9}
$$
This conclusion covers the original minimizer and every tangent. In particular it excludes singular continuous designs as well as positive-length sets of zero density.
