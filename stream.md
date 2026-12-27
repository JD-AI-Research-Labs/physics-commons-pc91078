# Sharp site-count errors even at bounded excess

For an $n$-site network of noise $F$ with empirical mean occupation law $\nu$, put
$$
     \tau=\frac{1/n+n(F-F_n)}{r^{3/2}},\qquad \ell=\sqrt{C/E}.
$$
We show that the term $\sqrt{\tau\log(e/\tau)}$ in [(Pow12)](site-rate.md), used with [the local bound](local.md), is necessary. It already occurs on chains with $F-F_n=O(n^{-2})$.

There are $\theta,t_0,r_0>0$ such that for every
$$
    0<r<r_0,\qquad
       \max\left(r^\theta,\frac1{n r^{3/2}}\right)\le t\le t_0
$$
and either choice of sign there is an $n$-site chain with
$$
  \tau\asymp t,\qquad
  \pm\left(\frac{\nu([0,r])}{r^{3/2}}-\frac{2}{3\ell}\right)
                      \asymp\sqrt{t\log(e/t)} .                 \tag{Dip1}
$$
This holds also for the open upper endpoint and with $\mu([0,r])/r^{3/2}$ in place of $2/(3\ell)$. For example take $r=n^{-1/(3/2+\alpha)}$ and $t=r^\alpha$ with fixed $0<\alpha\le\theta$. Then $t=1/(n r^{3/2})$, giving bounded excess in units of $n^{-2}$.

We perturb the quantile measure by transferring nearly equal small masses across $r$ on each of several scales. Each transfer contributes to the count. To control the noise we construct a two-particle flow whose extra cost is bounded by the sum of squared transfers. Its main corrections are supported on disjoint annuli around $(r,r)$.

## 1. A row estimate

Work in scaled coordinates on $(0,R)$ with $R=1/r$, using the minimizing density $p$ and saddle $f$ of [transport](transport.md). Put
$$
 \begin{split}
   P(y)&=p(ry)/\sqrt r,\qquad p_*(y)=\sqrt y/\ell,\qquad I=[1/2,2],\\
   u(x,y)&=r^{-1/2}f(rx,ry),\qquad a=u_x,\qquad
   U(x,y)=\ell\sqrt{\max(x,y)}\,A\left(\frac{\min(x,y)}{\max(x,y)}\right).
 \end{split}
$$
Write $a_*=U_x$ and $B=U_{xx}$ off the diagonal. From [(Pow8)](rates.md) and [(10)](density.md), for some $0<\eta<1$,
$$
 \|P^{-1}-p_*^{-1}\|_{L^2(I)}+
 \|P-p_*\|_{L^1(I)}+\int_I\frac{(P-p_*)^2}{P}\le K r^\eta .    \tag{Dip2}
$$
For the second summand use $|P-p_*|=P p_*|1/P-1/p_*|$ and the uniform $L^2$ bound on $P$. For the third expand the square. Rescaling and summing the $L^1$ estimate on smaller dyadic intervals gives $\int_0^1(P-p_*)=O(r^\eta)$.

For $y\in I$, [the profile equation (P1)](profile.md) gives
$$
  |B(x,y)|+|B_y(x,y)|\le K\,\min(x^{3/2},x^{-5/2})=:W(x)
          \quad(x\ne y),\qquad
       -\partial_x a_*=p_*^{-1}(y)\delta_y-B(x,y)\,dx .         \tag{Dip3}
$$
Indeed $B$ is $\ell y^{-3/2}B_0(x/y)$ for $x<y$ and $\ell x^{-3/2}G_0(y/x)$ for $x>y$. In (P1) $G_0'$ is bounded and $B_0'=O(\sqrt t)$. Also $|a_*|+|U_{xy}|\le K\min(1,x^{-3/2})$ in this range. The jump follows from the boundary condition of $A$.

Extend $u$ by zero past $R$. After possibly decreasing $\eta$,
$$
 \sup_{y\in I}\int_0^\infty |a(x,y)-a_*(x,y)|^2\,dx
                        \le K r^\eta .                         \tag{Dip4}
$$
In fact the first row energy is at most $C$ by (1), and the second is $\ell^2 E=C$ by [(T)](rigidity.md). Expanding the square therefore gives an upper bound $2|\int (u-U)_x a_*|$. Integrate by parts using (Dip3). On $x\le4$ apply [(Pow11)](site-rate.md) directly. On $s\le x\le2s$ for dyadic $s\ge4$ with $rs$ sufficiently small, that estimate gives $|u-U|\le K\sqrt s\,(rs)^\eta$ by scaling. The cost on this interval is $O(r^\eta s^{-1+\eta})$, summable. On the remaining tail $x\gtrsim 1/r$ both functions are bounded by $\sqrt{Cy}$ by symmetry and row control, so the cost is $O(r^{3/2})$. Boundary terms vanish at zero and infinity.

We also use
$$
     \int_s^{2s}\frac{dx}{P(x)}\le K\sqrt s\quad(2s\le R/2),
     \qquad
     \int_{R/2}^R\frac{dx}{P(x)}\le K\sqrt R.                  \tag{Dip5}
$$
This follows by scaling (Dip2) for small $rs$, [(9)](transport.md) on the original interior and reflection. In particular $\int_0^R W(x)^2/P(x)\,dx\le K$.

## 2. A change of quantiles

We first construct a positive discrepancy. Choose a smooth odd function $\psi$ supported where $1<|z|<2$, nonnegative on the left with integral one there. Let $\Psi(z)=\int_{-\infty}^z\psi$. This is an even cutoff equal to one on $[-1,1]$ and zero outside $[-2,2]$. Put
$$
   d_j=4^{-j-1},\qquad b=\kappa d_M,\qquad
   L(y)=b\sum_{j=1}^M\Psi((y-1)/d_j),\qquad h=L'.
$$
Take $\kappa>0$ sufficiently small and fixed. By disjointness of derivative supports, $|h|\le p_*/4$. We have $\int h=0$ and $\int_0^1 h=Mb$. Assume $r^\eta\le b^2$. Choose a fixed smooth nonnegative bump $\chi$ of integral one in $(3/2,2)$ and define
$$
    w(y)=\frac{h(y)-c_r\chi(y)}{p_*(y)},\qquad
        \int_0^R w P=0,\qquad d\mu'(x)=(1+w(x/r))\,d\mu(x).
$$
By (Dip2), $c_r=O(r^\eta)$ uniformly, so $|w|\le1/2$ for small $r$. This probability has
$$
      \frac{\mu'([0,r])}{r^{3/2}}
                 =\frac{2}{3\ell}+Mb+O(r^\eta),
       \qquad \int_I\frac{(wP-h)^2}{P}\le K r^\eta .           \tag{Dip6}
$$
In addition, for every $j$,
$$
     \int_{1-3d_j}^{1+3d_j}\frac{dy}{P(y)}
             \le K(d_j+\sqrt{d_j}\,r^\eta)\le K' d_j.
$$
This uses (Dip2) and $r^\eta\le b^2$. Consequently
$\int L^2(1+1/P)\le K b^2$ by the triangle inequality for the weighted norm and summability of $\sqrt{d_j}$.

Use the $i/(n+1)$ quantiles of $\mu'$ as the site levels with rates reciprocal to successive gaps. Put
$$
      \delta=\frac1{(n+1)r^{3/2}}.
$$
The resulting count differs from the left side in (Dip6) by $O(\delta)$ after scaling, with either endpoint convention. We always take $\delta$ sufficiently small.

## 3. A flow correcting the change of quantiles

We seek a flow approximating $a(x,y)P(y)w(y)$ which makes zero contribution against every symmetric test gradient. An antisymmetric stream function supplies the latter property. The starting expression $L(y)a_*(x,y)-L(x)a_*(y,x)$ has a jump across $x=y$. We cancel it using the radial extension
$$
     z=\left(\frac{(x-1)^2+(y-1)^2}{2}\right)^{1/2},\qquad
     Q(x,y)=\frac{b}{p_*((x+y)/2)}
                       \sum_{j=1}^M\Psi(z/d_j).
$$
This is smooth, supported inside $I^2$ and has diagonal value $L(y)/p_*(y)$. For $x\ne y$ define
$$
  \Theta(x,y)=L(y)a_*(x,y)-L(x)a_*(y,x)
                           -\operatorname{sgn}(y-x)Q(x,y).
$$
By (Dip3) the two traces are zero. With value zero on the diagonal, $\Theta$ is antisymmetric and Lipschitz on the finite square for each choice of parameters. In particular its weak derivative $\Phi=\partial_y\Theta$ is given almost everywhere by
$$
  \Phi(x,y)= h(y)a_*(x,y)+L(y)U_{xy}(x,y)-L(x)B(y,x)
                         -\operatorname{sgn}(y-x)Q_y(x,y).
                                                                    \tag{Dip7}
$$
The vector field $(\Phi(x,y),\Phi(y,x))=(\Theta_y,-\Theta_x)$ has zero divergence. Thus
$$
                       \int_{(0,R)^2} a\Phi\,dx\,dy=0 .        \tag{Dip8}
$$
In fact $u$ belongs to $H^1_0((0,R)^2)$ by (1), symmetry and continuity up to the zero boundary. Approximate it by smooth tests and use symmetry in the pairing with its gradient.

We claim the bound
$$
       \int_{(0,R)^2}\frac{|\Phi-h(y)a_*|^2}{P(y)}\,dx\,dy
                           \le K b^2 M.                        \tag{Dip9}
$$
For the two terms in (Dip7) containing $L$, use the section bounds following (Dip3), (Dip5) for $W$ and the squared integral bounds on $L$ after (Dip6). These terms cost $O(b^2)$. In $Q_y$ the term differentiating $1/p_*$ has weighted norm $O(b)$ by summing the norms of the individual cutoffs. The other derivative on the annulus $d_j\le z\le 2d_j$ has size $O(b/d_j)$. These annuli are disjoint, and the weighted area with weight $1/P(y)$ of $z\le 2d_j$ is at most $K d_j^2$ by §2. This gives (Dip9).

For use in quadrature, with $D=[1/16,16]$,
$$
   \sup_{D^2\setminus\{x=y\}}|\Phi|\le K,\qquad
   \int_{D^2\setminus\{x=y\}}
             \frac{|\partial_x\Phi|^2}{P(y)}\,dx\,dy\le K .    \tag{Dip10}
$$
Indeed $b/d_j$ is bounded, $L'=h$ is bounded, and the regular derivatives in (Dip7) are bounded on either closed triangle apart from the cutoff derivatives. In $Q_{xy}$ the new terms of order $b/d_j^2$ have total squared cost at most $K b^2\sum d_j^{-2}\le K$. This uses the same weighted areas as above.

Outside the compact region we need only the following bounds, for $x<1/4$ or $x>4$, with $y\in I$,
$$
 \begin{split}
 |\Phi(x,y)|&\le K\min(1,x^{-3/2}),\qquad
               |\partial_x\Phi(x,y)|\le W(x),\\
 |\Phi(y,x)|+|(\partial_1\Phi)(y,x)|&\le W(x).
 \end{split}                                                     \tag{Dip11}
$$
Here and below enlarge the constant in $W$ as needed. These follow from (Dip7) and (Dip3), since $\partial_xU_{xy}=B_y$. In particular $\Phi(y,x)=-L(y)B(x,y)$ here, so $(\partial_1\Phi)(y,x)=-h(y)B(x,y)-L(y)B_y(x,y)$. Both arguments outside $I$ give zero.

## 4. Inserting the flow in a chain

Let $Y_i$ be the quantile nodes of §2 divided by $r$, including reservoirs. Write $I_j=(Y_j,Y_{j+1})$ for $0\le j\le n$. Every cell has mass $\delta$ for $P'(y)\,dy=(1+w(y))P(y)\,dy$, where the prime denotes the new density. In [(Q3)](upper.md) use the interfaces of this mesh in original units and the old measure and derivative. The proof by summation over rectangles works unchanged for this partition. Thus the interface flux in that formula at $rY_i$ in column $j$ is
$$
                r\int_{I_j} a(Y_i,y)P(y)\,dy .
$$
We can replace $aP$ here by $aP+\Phi$ without changing the trace functional. Indeed $\int_{I_j}\Phi(Y_i,y)\,dy$ is the difference of the endpoint values of $\Theta(Y_i,\cdot)$. Summing by parts in $i$ leaves one mixed corner difference of $\Theta$ per interior cell pair, contracted against the test array. These differences are antisymmetric under interchange of the two indices, the array is symmetric, and boundary entries vanish.

For an integrand $H$ define $\mathcal Q(H)$ by the enlarged quadrature of (Q4) in scaled coordinates. In each rectangle $I_i\times I_j$ with $i\ne j$, integrate in $y$ and use the length of $I_i$ times the value at the endpoint of $I_i$ facing $I_j$ in $x$. Sum over all such rectangles, including the extreme spectator cells. Put
$$
    H(x,y)=\frac{(a(x,y)P(y)+\Phi(x,y))^2}{P'(y)}
                                           -a(x,y)^2P(y).
$$
Applying Cauchy–Schwarz as in (Q4) with measure $P'(y)\,dy$ now gives
$$
 \frac{n(F-1/3)}2
     \le\frac n3\sum_i h_i^3+
          \frac n{n+1}\left[S_{\rm old}+r^{3/2}\mathcal Q(H)\right].
                                                                  \tag{Dip12}
$$
Here $h_i$ denotes the successive gaps in original units and $S_{\rm old}=r^{3/2}\mathcal Q(a^2P)$ uses the old kernel and old density on the new mesh. In the Cauchy–Schwarz bound each squared interface flux costs at most $r^2\delta$ times the corresponding integral of $(aP+\Phi)^2/P'$. The energy supplies $n$ times the original gap length, giving the factor in (Dip12). The extreme spectators may be included since the combined integrand is nonnegative.

For the full integral, expand
$$
  H=2a\Phi-a^2wP+\frac{(\Phi-a wP)^2}{P'}.
$$
The first term integrates to zero by (Dip8) and the second by saturation (1) and $\int wP=0$. Using (Dip9), (Dip6) and (Dip4) on the last term yields
$$
              \iint H\le K b^2 M .                             \tag{Dip13}
$$
Indeed split $\Phi-a wP=(\Phi-h a_*)+(h-wP)a_*+wP(a_*-a)$, use $P'\ge P/2$ and $r^\eta\le b^2$.

## 5. Quadrature of the flow correction

We prove
$$
          \left|\mathcal Q(H)-\iint H\right|\le K\delta .       \tag{Dip14}
$$
Write $m(x)$ for the scaled length of the containing cell, $D_0=[1/4,4]$, and keep $D=[1/16,16]$. By the interval lower bound in [transport §1](transport.md) and $P'\ge P/2$, $\max m\le K\delta^{2/3}$. In particular cells meeting $D_0$ lie in $D$ for small $\delta$. For any whole cell $J$,
$$
      \int_J m^2\le 4\delta^2\int_J 1/P^2,\quad
      \int_J m\le 2\delta\int_J 1/P,\quad
      \int_J m P\le 2\delta |J|.
$$
The first two use Jensen for $1/P$ under the normalized $P$ measure, since $\int_J P\le 2\delta$. Thus
$$
       \int_{D_0} m^2(1+P)\le K\delta^2                         \tag{Dip15}
$$
by (Dip2) on a fixed enlargement and $\int_J m^2P\le 2\delta\int_J m$.

First consider the omitted same-cell rectangles. Only cells meeting $I$ matter, and each is contained in $D_0$. There $|H|\le K(a^2P+1/P)$ by (Dip10). Put $b_0=\partial_x a$ off the diagonal and
$$
          A_0(y)=\sup_{x\in D_0,\ x\ne y}|a(x,y)|^2 .
$$
For almost every $y\in D$ this is at most $K(1+\|b_0(\cdot,y)\|_{L^2([1/8,8]\setminus\{y\})})$. Indeed at every $x$ use an interval of fixed length extending away from $y$, the row bound (1) and the integral of $2|a b_0|$ along it. Hence $\int_D A_0(y)^2P(y)\,dy\le K$ by (6). The omitted cost is at most
$$
 K\int_{D_0}m(y)(A_0(y)P(y)+1/P(y))\,dy\le K'\delta
$$
by (Dip15), (Dip2) and Cauchy–Schwarz.

On each of the other rectangles use the regular variation in $x$ at fixed $y$. Only one side of the row jump occurs, so the error is bounded in total by
$$
           \int_0^R m(x)\int_0^R |\partial_x H(x,y)|\,dy\,dx .
$$
For $x\ne y$,
$$
 |\partial_x H|\le K\left(
       {\bf1}_{y\in I}\,|a b_0|P(y)
        +|b_0\Phi|+|a\partial_x\Phi|
           +|\Phi\partial_x\Phi|/P(y)\right).                  \tag{Dip16}
$$
In particular this differentiation never needs a bound on $w'$.

For $x\in D_0,\ y\in D$, integrate first in $y$. The $L^2(P(y)dy)$ norms of $a$ and $\Phi/P(y)$ are uniformly bounded on these rows by the bound on $A_0$ and (Dip10), (Dip2). The corresponding norms of $b_0$ and $\partial_x\Phi/P(y)$ are bounded in $L^2(dx)$ by (6) and (Dip10). Cauchy–Schwarz in $y$ and then (Dip15) in $x$ give cost $O(\delta)$.

For $x\in D_0,\ y\notin D$, the correction vanishes unless $x\in I$. By [(K2)–(K3)](curvature.md), $|a|\le K$ and $|b_0|\le K P(x)$ there. By (Dip11) the two flow terms $\Phi,\partial_x\Phi$ are bounded by $W(y)$. The inner integral of (Dip16) is thus $O(1+P(x))$ since $\int W(y)^2/P(y)\,dy\le K$ and $W$ is integrable. The stated cell bounds give cost $O(\delta)$.

For $x\notin D_0$ only $y\in I$ matters. By (K2)–(K3),
$$
 |a|\le K\min(1,x^{-3/2}),\qquad
 |b_0|\le K P(x)\min(x,x^{-3}).
$$
Consequently the inner integral is bounded by
$$
       K\left[P(x)\min(x,x^{-9/2})+\min(x^{3/2},x^{-4})\right]
$$
using (Dip11) and the integral bounds on $P,1/P$ on $I$. On $x<1/4$ use the whole-cell bounds for $mP,m$ and (Dip5). On $x>4$ the two decreasing powers are within fixed factors throughout a cell. Therefore the cost there is bounded by
$$
     K\delta\int_2^R\big(x^{-9/2}+x^{-4}/P(x)\big)\,dx
                           \le K'\delta
$$
by (Dip5), including cells next to the opposite reservoir. This completes the proof of (Dip14).

## 6. The choice of parameters

Take the largest $M\ge1$ with $Mb^2\ge t$, recalling $b=\kappa4^{-M-1}$. This works for sufficiently small $t_0$ and gives
$$
      M\asymp\log(e/t),\qquad Mb^2\asymp t,\qquad
                  Mb\asymp \sqrt{t\log(e/t)}.
$$
Choose $\theta>0$ smaller than $\eta$ and than the exponent in [(Pow12)](site-rate.md). Since $t\ge r^\theta$, we have $r^\eta=o(t/\log(e/t))$ uniformly as $r\to0$, justifying $r^\eta\le b^2$. We also have $\delta\le t$.

The original integrand on the changed grid satisfies [(Grid1)](regrid.md), since $\mu'$ equals $\mu$ off $[r/2,2r]$ and lies between $\mu/2$ and $2\mu$. Consequently (Dip12)–(Dip14) give
$$
      \frac{n(F-F_n)}2\le K/n+K r^{3/2}(b^2 M+\delta).
$$
Hence $\tau\le K't$. By (Dip6) and the rounding error, the discrepancy in (Dip1) is $Mb+O(t)$, of the desired size after decreasing $t_0$ if needed. Conversely (Pow12), valid with $\epsilon_0$ by [local §4](local.md), implies $\tau\log(e/\tau)\ge c\,t\log(e/t)$, the power of $r$ being negligible. Thus $\tau\ge c't$ by monotonicity on $(0,1)$, since the ratio at $\tau=c't$ is at most $c'(1+\log(1/c'))$. Comparison to the actual scaled minimizing count follows from (Dip2) summed toward zero. Negate $w$ and $\Theta$ throughout the construction to obtain the negative discrepancy with the same estimates.
