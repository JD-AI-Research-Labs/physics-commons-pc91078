# Rate for the number of sites near a reservoir

Let $\epsilon=n(F-F_n)+\log(2n)/n$ as in [the network bounds](networks.md). Put $\tau_r=\epsilon/r^{3/2}$ and let $\nu$ be the empirical probability law of the mean site occupations. For every fixed $T<\infty$ there is some $\gamma>0$ such that for small $r,\tau_r>0$
$$
 \sup_{0\le z\le T}\left|
     \frac{\nu([0,rz])}{r^{3/2}}-\frac{2z^{3/2}}{3\ell}\right|
      \le K_T\left(r^\gamma+
               \sqrt{\tau_r\log(e/\tau_r)}\right),\qquad \ell=\sqrt{C/E}.
                                                               \tag{Pow12}
$$
This strengthens (F24) of [the explicit expansion](expansion.md). Both choices of the upper endpoint and both reservoirs are allowed, including sites at the reservoir levels. The proof uses a symmetric test whose support narrows near the two ends of the interval being counted.

## 1. Uniform kernel approximation

Put $u_r(x,y)=r^{-1/2}f(rx,ry)$ and let
$$
      u_*(x,y)=\ell\sqrt{\max(x,y)}\,
                   A\big(\min(x,y)/\max(x,y)\big).
$$
For any fixed $0<b<B<\infty$ there exists $\gamma_0>0$ such that
$$
    \sup_{b\le\max(x,y)\le B,\ x,y\ge0}|u_r(x,y)-u_*(x,y)|
                                  \le K_{b,B} r^{\gamma_0}.     \tag{Pow11}
$$
Indeed use $s=\log(ry),\ t=x/y$ for $0\le x\le y$. By [the section estimate (M1)](moments-rate.md) and the exponentially small $M_N$ in [rates §4](rates.md), the integral of $|\delta V|^2$ over $0<t<1$ and $\log(rb/2)<s<\log(2rB)$ is $O(r^{c_0})$ for some $c_0>0$, covering by boundedly many unit strips. The square of $\sup_t|\delta F(s,t)|$ is bounded by the section integral of $|\delta V|^2$, using the common value zero at $t=0$. On $b/2<y<2B$ this supremum is uniformly $1/2$-Hölder in $y$, since $u_r$ is $1/2$-Hölder in each variable by (1) and symmetry. An interior maximum of size $m$ therefore costs at least a constant times $m^4$ in the squared integral, by taking a neighborhood of radius comparable to $m^2$. The same bound holds throughout $[b,B]$ by the buffers and uniform boundedness. This proves (Pow11).

## 2. A test supported in the counted interval

Fix $D=[1,2]$, and abbreviate $\rho(I)=r^{-3/2}\nu(rI)$, $\tau=\tau_r$, $m_*(dy)=\sqrt y\,dy/\ell$. It is enough first to bound
$$
     \Delta=\sup_{I\subset D}|\rho(I)-m_*(I)|
$$
over intervals with any endpoint convention, including points. We have $\rho(D)\le K$ by (R2) of [the reservoir estimates](reservoir.md).

By (F22), with unscaled test $\sqrt r\,g(x/r,y/r)$, every smooth symmetric $g$ compactly supported in $(1/2,3)^2$ satisfies
$$
 \left|\int (u_r)_x(x,y)g_x(x,y)\,dx\,\rho(dy)
         -\sum_i h_i g(y_{i-1},y_i)\right|
    \le K\sqrt{\tau}\left(\int g_x^2\,dx\,d\rho\right)^{1/2}. \tag{Count1}
$$
Here $y_i$ are the ordered levels divided by $r$, including endpoints, and $h_i=y_i-y_{i-1}$. In particular $\max_i h_i\le K\tau^{2/3}$ by [reservoir §1](reservoir.md). This uses the tested energy in (F22), so all bounds apply with repeated levels as well.

Fix a small $\beta>0$ independently of $r,\tau$. Let $l>0$ be a smoothing length such that $\max h_i\le l/100$ and $l<1/100$. For an interval $J=(a,b)\subset(1/2,3)$ of length at least $8l$ put
$$
             d(y)=\frac{(y-a)(b-y)}{b-a}\qquad (a<y<b).
$$
Only in this file, $d$ denotes this width function. It lies between half and all of the distance to the nearer endpoint. Take a smooth cutoff $\psi$ equal to one on $[a+2l,b-2l]$, zero outside $[a+l,b-l]$, with values in $[0,1]$ and derivative bounds $K_j l^{-j}$ of fixed orders. Take a fixed smooth even function $\phi$ equal to one at zero, supported in $(-1,1)$, with values in $[0,1]$. With $v=(x+y)/2$ use
$$
      g(x,y)=\psi(v)\frac{\sqrt v}{\ell}
                    \phi\left(\frac{x-y}{\beta d(v)}\right)
$$
inside $v\in J$, zero elsewhere.

On the support of $g$ or its derivatives we have $x,y\in J$ with $d(x),d(y),d(v)$ comparable, $d(y)\ge c l$ and $|x-y|\le K\beta d(y)$, with constants uniform for $0<\beta<1/4$. The first and second derivatives are bounded by $K_\beta/d(y)$ and $K_\beta/d(y)^2$, respectively. Indeed $|d'|\le1$, $|d''|\le 2/(b-a)$ and derivatives of $\psi$ occur only where $d$ is comparable to $l$. Moreover
$$
                 |(\partial_x+\partial_y)g(x,y)|\le K/d(y)
$$
with $K$ independent of $\beta$, because the numerator $x-y$ is fixed in that differentiation. Put $D_\beta(y)=\int_{x\ne y}(u_*)_{xx}(x,y)g(x,y)\,dx$. Integration by parts with the diagonal jump of $(u_*)_x$ equal to $\ell/\sqrt y$ in the convention of (8) gives
$$
          \int (u_*)_x g_x\,dx=\psi(y)-D_\beta(y).
$$
The function $D_\beta$ has total variation at most $K\beta$ with $K$ independent of $l,\beta,J$. To see this substitute $x=y+w$ and differentiate at fixed $w$ in each of $w<0,w>0$. The one-sided pure second derivative of the power profile and its derivative along $(1,1)$ are bounded there, since the argument ratio is separated from zero. The last derivative estimate and the support length $O(\beta d(y))$ give $|D_\beta'|\le K\beta$. It vanishes off $J$. In addition
$$
                       \int D_\beta\,dm_*=0
$$
by symmetry of $g$ and the off-diagonal equation (P1), which gives
$\sqrt y (u_*)_{xx}(x,y)+\sqrt x(u_*)_{yy}(x,y)=0$.

## 3. Short intervals

Choose
$$
                  l=K_0(r^{\gamma_0}+\sqrt\tau)
$$
with fixed large $K_0$, and take $r,\tau$ sufficiently small. We claim that every interval of length at most $l$ in $[1-10l,2+10l]$ has $\rho$-mass $O(l)$.

First consider such a short interval $I$ in $[3/4,9/4]$ and use a test from §2 with $J$ of length $10l$ centered at its midpoint, taking $\beta=1/8$. Thus $\psi$ dominates $\mathbf1_I$. The trace sum costs $O(l)$ since the relevant gaps are disjoint and occur inside $J$. We have $\|D_\beta\|_\infty\le K l$ and
$$
     \int (g_x^2+|g_{xx}|)\,dx\le (K/l)\mathbf1_J(y),
$$
since $d(y)\ge c l$ on the support. Integrating by parts to replace $u_r$ by $u_*$ with (Pow11), and applying (Count1), gives
$$
 \rho(I)\le K\left[l+(l+r^{\gamma_0}/l)\rho(J)
                            +\sqrt{\tau\rho(J)/l}\right].
$$
For any fixed small $\alpha>0$, bound the last term including its constant by $\alpha\rho(J)+K_\alpha\tau/l$. Hence by first choosing $\alpha$ small, then $K_0$ large and $l$ small, the bound is at most $K'l+\rho(J)/40$.

Let $M_j$ be the supremum of masses of intervals of length at most $l$ in $[1-10jl,2+10jl]$. For $1\le j<\lfloor1/(40l)\rfloor$ each $J$ as above fits in the next enlarged interval and can be covered by at most twenty intervals of length $l$ there. Thus $M_j\le K'l+M_{j+1}/2$. At the last index the bound is $O(1)$ by (R2). Iteration proves the claim. In particular every interval in $[1-10l,2+10l]$ of length $v$ has mass at most $K(v+l)$ by covering.

## 4. Counting and summing

Return to arbitrary $\beta$ as in §2 and intervals $J\subset [1-4l,2+4l]$ of length at least $8l$. Write $L=\log(e/l)$. The preceding mass estimate gives
$$
        \int (g_x^2+|g_{xx}|)\,dx\,d\rho\le K_\beta L .
$$
Indeed at fixed $y$ the inner integral costs $K_\beta/d(y)$ on $d(y)\ge c l$. Each dyadic layer $d(y)\asymp d_0$ there has mass at most $K d_0$ by §3. Also the trace sum in (Count1) differs from $\int g(y,y)\,dy$ by at most $K_\beta L\tau^{2/3}$. Each contributing gap of length $h_i$ lies inside $J$, at distance at least $c l$ from its ends, since $\max h_i\le l/100$. Replace $g(y_{i-1},y_i)$ by the diagonal values in the gap at pointwise cost $K_\beta\max h_i/d(y)$. The integral of $1/d$ over the relevant range is $O(L)$.

Replacing $(u_r)_x$ by $(u_*)_x$ in (Count1) costs at most $K_\beta r^{\gamma_0}L$ by (Pow11) after integration by parts. Since $\int g(y,y)\,dy=\int\psi\,dm_*$, the bound on the variation of $D_\beta$ now gives
$$
 \left|\int\psi\,d(\rho-m_*)\right|
   \le K\beta(\Delta+K'l)+
     K_\beta\left[
        r^{\gamma_0} L+\sqrt{\tau L}+L\tau^{2/3}\right].        \tag{Count2}
$$
In the variation estimate, intervals extending up to $4l$ beyond $D$ cost at most $\Delta+K'l$ by §3. The coefficient $K$ multiplying $\beta\Delta$ is independent of $\beta$.

For an arbitrary interval $I$ in $D$, take $J$ with both endpoints enlarged by $4l$. Then $\psi=1$ throughout $I$ and the differences on $J\setminus I$ cost $O(l)$ in both measures by §3. This works also for singletons. Taking the supremum and choosing $\beta$ small absorbs the $\Delta$ term in (Count2). Since $L\le K\min(\log(e/r),\log(e/\tau))$ we get
$$
               \Delta\le K\left(r^{\gamma_0/2}
                                +\sqrt{\tau\log(e/\tau)}\right).
$$

Apply this estimate at the scales $s=Tr\,2^{-j}$, $j\ge1$, for $T>0$, keeping those with $\epsilon/s^{3/2}$ smaller than a fixed sufficiently small constant. Each error is multiplied by $(s/r)^{3/2}$ on returning to units of $r$. The sum is bounded by the right side of (Pow12), since for the second contribution the remaining geometric power is $(s/r)^{3/4}$ and $\log(e s^{3/2}/\epsilon)\le K_T\log(e/\tau_r)$. The omitted interval at the origin has mass $O(\epsilon)$ in original units by (R2), and the power law has the same bound there. Intersect each shell with the requested interval, using disjoint endpoint conventions. This proves (Pow12). The case $T=0$ follows directly from (R2).
