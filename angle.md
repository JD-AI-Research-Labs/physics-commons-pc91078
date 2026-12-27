# The sharp constant for several counts

Let $r\to0$, $n\to\infty$ and fix distinct $z_1,\ldots,z_m>0$. Write
$$
 \tau=\frac{n(F-F_n)+1/n}{r^{3/2}},\qquad
 X_i=\frac{\nu([0,r z_i])/r^{3/2}-2z_i^{3/2}/(3\ell)}
                   {z_i^{3/4}},\qquad
                  c_*=\frac{1}{\sqrt{4\pi\ell^3}} .
$$
Here the notation is as in [the sharp order construction](stream.md). There is $\theta>0$ such that
$$
   \limsup\frac{\|X\|_2}{\sqrt{\tau\log(1/\tau)}}\le c_*
   \quad\text{if}\quad
   \tau\to0,\quad r^\theta=O(\tau),\quad n r^{3/2}\tau\to\infty .
                                                                 \tag{Ang1}
$$
This is attained in every direction. For **any** sequence $t\to0$ with $r^\theta=O(t)$ and $n r^{3/2} t\to\infty$, and any fixed real unit vector $v\in\mathbb R^m$, there exist chains with
$$
       \tau\sim t,\qquad
        \frac{X}{\sqrt{t\log(1/t)}}\longrightarrow c_* v.      \tag{Ang2}
$$
Endpoint conventions may be chosen separately. One can center at $\mu([0,r z_i])/r^{3/2}$ by (Dip2). This sharp constant applies when $n^2(F-F_n)\to\infty$. The separate order estimate (Dip1) reaches bounded excess.

Take $\theta$ strictly below the exponents in (Dip2), (Dip4), (Pow11) and (Pow12), and below one. These exponents can be fixed independently of the finite list of $z_i$, by fixed dilations.

## 1. The quadratic budget

Use scaled variables $x,y$ in units of $r$, $u=u_r$, $\rho(J)=\nu(rJ)/r^{3/2}$, $P_*(y)=\sqrt y/\ell$ and $dm_*=P_*\,dy$. Let $y_j$ denote the ordered scaled levels including endpoints, $h_j=y_j-y_{j-1}$. The assumptions in (Ang1) give a precise form of [the local residual estimate](local.md). For symmetric smooth $g$ supported on any fixed compact square in the open quadrant,
$$
  \left|\int u_x g_x\,dx\,d\rho-\sum_j h_j g(y_{j-1},y_j)\right|^2
       \le \left(\frac12+o(1)\right)\tau\int g_x^2\,dx\,d\rho.
                                                                 \tag{Ang3}
$$
The error is uniform over these tests including those depending on the parameters. To see the coefficient take any subsequence and pass to a further one along which $\Lambda=1+n^2(F-F_n)$ is either $O(\log n)$ or $\Lambda/\log n\to\infty$.

In the first case [the shell estimate (SL10)](sharp-lower.md) applies with any fixed multiple of the noise tolerance there. In the proof of (N2), the budget above the kept lower bound, omitting a bounded number of shells, is at most $(\Lambda-1)/2+O(1)$ by (SL1) and the definition of $P_n$. Thus the right side before optimization in local §2 is $\Lambda/2+O(1)$. The same estimate passes through the chain comparison and the perturbation limit as in local §4. In the second case the slack of [(F21)](networks.md) at the saddle is at most $n(F-F_n)/2+O(\log n/n)$ by (F18) and the completed square after (F21). In the units of $P_n$ this is $\Lambda/2+O(\log n)$. Now $\Lambda\to\infty$ in both cases. Optimize in the scalar test multiplier and scale as in [(Count1)](site-rate.md) to obtain (Ang3).

Put $L=\log(1/\tau)$ and $D=\sqrt{\tau L}$. On fixed compact intervals of the scaled half-line the cumulative discrepancies of $\rho-m_*$ are $O(D)$ by (Pow12) with $\epsilon_0$. In particular the integral of a compactly supported test of bounded variation against this difference costs $O(D)$ times its variation. We record that for every fixed smooth test $j$ supported in $(0,\infty)$ with compact support,
$$
                    \int j\,d(\rho-m_*)=o(D).                   \tag{Ang4}
$$
Indeed use $g=P_*(s)j(s)\phi((x-y)/\beta)$ with $s=(x+y)/2$ and $\phi$ as in site-rate §2. Fix $\beta$ small. The energy in (Ang3) is bounded at fixed $\beta$. Replacing $u$ by the homogeneous $U$ in (Dip3) costs $O_\beta(r^{\gamma_0})$ by (Pow11) after transferring the derivative onto $g_x$. The discrete sum differs from the diagonal integral by $O_\beta(\tau^{2/3})$ by the mesh bound in (Count1). The jump of $U_x$ gives $j$ and the regular term
$$
              J_g(y)=\int_{x\ne y} U_{xx}(x,y)g(x,y)\,dx
$$
has variation at most $K_j\beta$ by differentiating with $x-y$ fixed on the two sides. Its integral against $m_*$ vanishes by symmetry and (P1). Thus the limsup of the absolute error divided by $D$ is at most $K_j'\beta$. Send $\beta$ to zero.

## 2. Angular tests

Work first around $(1,1)$. Choose a smooth even $2\pi$-periodic function $H$ with $H(0)=0$, $H(\pi)=1$. Denote polar coordinates around $(1,1)$ by $s,\omega$, with angle measured from the positive diagonal. Let $a>0$ be a fixed small outer radius and $e=\sqrt\tau$. Use a smooth radial cutoff $\chi$ equal to one up to radius one and zero from radius two on. Our test is
$$
      g(x,y)=P_*((x+y)/2)\ H(\omega)\,
                          \chi(s/a)\,[1-\chi(s/e)] .            \tag{Ang5}
$$
This is smooth and symmetric. Constants in what follows can depend on $H$. Its derivatives of order $k=0,1,2$ are bounded by $K/(e+s)^k$ for $e<a/4$ and $a<1/10$.

Write $\mathcal R(g)$ for the signed difference on the left of (Ang3), before squaring. We claim
$$
       \mathcal R(g)
          =(\rho-m_*)([0,1])+O(aD)+o_a(D).                   \tag{Ang6}
$$
First, replacing $u$ by $U$ after integration by parts costs $O(r^{\gamma_0}/e)=o(D)$, since $\sup_y\int|g_{xx}|dx\le K/e$ and the scaled mass on this compact is bounded. The trace quadrature error is at most $K\tau^{2/3}\log(1/e)=o(D)$ by integrating $K\max h_j/(e+|y-1|)$ over the contributing range. This uses $\max h_j=O(\tau^{2/3})=o(e)$. The jump now gives $g(y,y)/P_*(y)$. The integral of $J_g$ against $m_*$ is zero as above. Its variation is at most $Ka$ by (Dip3), the derivative bound on $g$ and $\int_{s<2a}s^{-1}dx\,dy=O(a)$, including the moving jump term of size $O(1)$ over length $O(a)$.

The inner cutoff on the diagonal affects only $|y-1|\le 2e$. The total mass there in both measures is $O(e)$ by [the short interval bound](site-rate.md), since $r^{\gamma_0}=o(e)$ and a fixed dilation puts the point in the interior of a comparison interval. In particular the choice of whether to count the endpoint at one costs $O(e)$. Thus it remains to compare the outer cutoff times $\mathbf1_{\{y<1\}}$ with $\mathbf1_{\{y<1\}}$ itself. The difference is smooth for $y>0$ and constant near zero. Multiply it by a smooth cutoff vanishing below $b$ and equal to one above $2b$. Its integral against $\rho-m_*$ is $o_{a,b}(D)$ by (Ang4). The remainder costs at most $K b^{3/4}D+o_b(D)$ by (Pow12) at scale $br$, in the original $r$ units, and integration by parts. Here $b<1/8$ is fixed, then sent to zero. This proves (Ang6).

We also have
$$
   \int g_x^2\,dx\,d\rho
       =\left(\frac{1}{4\ell^3}
             \int_0^{2\pi} H'(\omega)^2\,d\omega+o_a(1)\right)L .
                                                                  \tag{Ang7}
$$
In fact the variation in $y$ of $\int g_x^2dx$ is at most $K/e$ by integration of $2|g_xg_{xy}|$. Thus the error in using $m_*$ instead is $O(D/e)=O(\sqrt L)$. In the integral with $m_*$, one can replace the factors $P_*$ by $P_*(1)=1/\ell$ at cost $O(1)$ by integrating the extra factor $O(s)$ or the bounded derivative of $P_*$. The radial cutoff regions cost $O(1)$ as well. Symmetry gives half the angular Dirichlet integral in the $x$ direction. This yields $(2\ell^3)^{-1}\log(a/(2e))\int H'^2+O(1)$, as claimed.

At $z_i$ use the test $g_i(x,y)=\sqrt{z_i}\,g(x/z_i,y/z_i)$, with the same $e$ and angles in its local coordinates. Choose $a$ small enough to make all supports disjoint. By the same proof or dilation, (Ang6) has leading term $(\rho-m_*)([0,z_i])$ for $g_i$, and (Ang7) acquires the factor $z_i^{3/2}$. Apply (Ang3) to $\sum v_i z_i^{-3/4}g_i$ for a fixed unit vector $v$. As the energies add, sending $a$ to zero after the sequence gives
$$
      \limsup\frac{|v\cdot X|^2}{D^2}\le
                         \frac{1}{8\ell^3}\int_0^{2\pi} H'^2 .
$$
Smooth the periodic extension of $|\omega|/\pi$ on $[-\pi,\pi]$ with even mollifiers, translating and scaling its values to preserve the two prescribed values of $H$. Its derivative energy tends to $2/\pi$. This proves (Ang1) by finite dimensionality, since $X/D$ is bounded.

## 3. A continuous range of transfers

We optimize the construction of [the stream function](stream.md). First use one count at one. Set
$$
          e=\sqrt t,\qquad J=\log(a/e),\qquad
                   \alpha=\sqrt{\frac{t}{2\pi\ell^3 J}}.
$$
Fix $0<a<1/20$. With the cutoff $\Psi$ used in stream §2 let
$$
      L_0(s)=\alpha\int_e^a\Psi(s/q)\,\frac{dq}{q},
          \qquad L(y)=L_0(|y-1|),\qquad h=L'.
$$
The integral of $h$ up to one equals $\alpha J$. Use the same signed perturbation as in (Dip6) and stream as in (Dip7), now with
$$
     Q(x,y)=\frac{L_0(z)}{P_*((x+y)/2)},\qquad
           z=\sqrt{((x-1)^2+(y-1)^2)/2}.
$$
The compensating bump $\chi$ in (Dip6) can be taken in $(1+3a,1+4a)$. Negate the perturbation and stream together when reversing the sign.

Here are details on uniformity and the leading cost. For $s>0$,
$$
      L_0'(s)=\alpha\,\frac{\Psi(s/e)-\Psi(s/a)}s .
$$
Thus the first two derivatives vanish outside $e\le s\le 2a$ and are bounded there by $K\alpha/s$ and $K\alpha/s^2$. In particular $\|h\|_\infty=O(J^{-1/2})=o(1)$ and the same holds for $w$ in (Dip6). The profile errors $O(r^\eta)$ there are $o(t)$ by choice of $\theta$. On every dyadic scale $d$ between $e$ and $2a$, the bound $\int_{1-3d}^{1+3d}1/P\le Kd$ follows as in stream §2. Integrating the weighted norms of the individual cutoffs against $\alpha\,dq/q$ gives $\int L^2(1+1/P)\le K\alpha^2$, just as for (Dip6). The $Q_{xy}$ terms of highest order have squared integral against $dx\,dy/P(y)$ at most $K\sum_d \alpha^2 d^{-2}\le K'\alpha^2/e^2=O(1)$. Thus (Dip10)–(Dip11) and the quadrature (Dip14) still hold. The residual in (Dip13), in the norm with weight $1/P$ on the square, is
$$
        \Phi-a_r wP
          =-\operatorname{sgn}(y-x)\,
             \frac{L_0'(z)\,\partial_y z}{P_*((x+y)/2)}
                  +O_{L^2(1/P)}(\alpha+r^{\eta/2}).           \tag{Ang8}
$$
Here $a_r=u_x$. Indeed the terms containing $L$, the one differentiating $1/P_*$ and the two profile replacements have exactly the estimates in (Dip9) and (Dip13) with $\alpha$ in place of $b$. The error is $o(\sqrt t)$.

To compute the norm squared of the main term in (Ang8), one can replace $1/P(y)$ by $1/P_*(y)$ at cost $O(r^\eta)=o(t)$ by (Dip2) and the uniform bound on the derivative. Freezing both smooth coefficients at the center costs $O(\alpha^2)$ by radial integration. With $s=\sqrt2 z$, the radial derivative of $L_0(s/\sqrt2)$ is $-\alpha/s$ between $2\sqrt2 e$ and $\sqrt2 a$. The two remaining derivative regions have bounded ratios of radii. By symmetry, half the Dirichlet integral gives the squared $y$ derivative. We obtain
$$
       \int\frac{(\Phi-a_r wP)^2}{(1+w)P}
                    =\pi\ell^3\alpha^2 J+o(t)=t/2+o(t).
                                                                 \tag{Ang9}
$$
This uses $\|w\|_\infty=o(1)$ to change the weight. The count increment in scaled units is $\alpha J+o(t)\sim c_*\sqrt{t\log(1/t)}$. With $\delta=o(t)$ the rounding and quadrature costs in (Dip12)–(Dip14) are negligible.

## 4. Simultaneous perturbations

For each $v_i\ne0$, perform §3 at scale $r_i=z_i r$ with parameter
$$
              t_i=t\, v_i^2/z_i^{3/2}
$$
and sign given by $v_i$. These parameters are fixed positive multiples of $t$. Choose $a$ small enough that the intervals $z_i[1-4a,1+4a]$ are disjoint. Add all the signed changes to the minimizing probability before taking quantiles. Each change has zero mass on its own interval, so does not affect the other counts. In scaled coordinates the combined count vector satisfies the second limit of (Ang2) by (Dip6) and §3, using the factor $z_i^{3/2}$ when rescaling masses from $r_i$ to $r$.

For precision, in coordinates at $r$ the individual streams are $z_i\Theta_i(x/z_i,y/z_i)$, so their $y$ derivatives add without any extra multiplier. Also $a_r(x,y)P(y)=a_{r_i}(x/z_i,y/z_i)P_{r_i}(y/z_i)$ with $P_s(y)=p(sy)/\sqrt{s}$. Thus the combined residual in (Ang8) is the sum of the rescaled residuals. The main terms have disjoint support and each squared norm in the weight $1/P$ acquires factor $z_i^{3/2}$. The error terms together are still $o(\sqrt t)$ in that norm. The combined weight change is uniformly $o(1)$. Summing (Ang9) therefore gives
$$
              \iint H=\frac12\sum_i z_i^{3/2} t_i+o(t)=t/2+o(t)
$$
in the notation of (Dip13).

For this fixed finite set of scales, the same grid bound (Grid1) applies by taking a single fixed enlargement $[c r,C' r]$ containing the changes. The common exterior nodes and local integrals in [the grid proof](regrid.md) use only estimates on such fixed enlargements. The proof of (Dip14) also applies with enlarged fixed intervals. In fact (Dip10) is stable under finitely many dilations and sums, while the two tails in (Dip11) retain their bounds outside a fixed enlarged compact by the power bounds there. Choose the compact intervals of stream §5 large enough for (K3) on the complementary regions. Thus (Dip12) gives $\tau\le t+o(t)$.

As in stream §6, (Pow12) first yields $\tau\ge c t$ from any one nonzero coordinate. Hence (Ang1) applies, giving $\tau\log(1/\tau)\ge(1-o(1))t\log(1/t)$ from the already determined vector limit. This proves $\tau\sim t$ and finishes (Ang2).

## 5. The continuum constant

Take arbitrary probabilities $\nu$ of finite design value, allowing dependence on $r$ and allowing atoms. Put
$$
      \tau_\nu=\frac{C(\nu)-C}{r^{3/2}},\qquad
                  c_{\rm cont}=\frac1{\sqrt{2\pi\ell^3}} .
$$
Use $X$ as above with this measure. Then (Ang1) and (Ang2) hold with $\tau_\nu,c_{\rm cont}$ in place of $\tau,c_*$ and without either condition involving $n$. In (Ang2) the realizing measures are two-sided comparable to $\mu$. We can decrease $\theta$ to lie below the exponent of [(Des1)](designs.md).

For the upper bound we have the exact inequality
$$
   \left|\int u_x g_x\,dx\,d\rho-\int g(y,y)\,dy\right|^2
                 \le\tau_\nu\int g_x^2\,dx\,d\rho .           \tag{Ang10}
$$
In original units, take the smooth heat approximations $f_s$ of [Zhang and Cui §5](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex) to the saddle $f$. They converge uniformly and have row energy at most $C$ everywhere. Hence the slack of the design inequality at $f_s$ has limsup at most $C(\nu)-C$, since $T(f_s)\to C$. Perturb by any real multiple of a smooth symmetric test and optimize in that multiplier. The cross term converges even for singular $\nu$, by integrating by parts in the horizontal variable onto the test. Rescaling gives (Ang10).

Use (Des1) in place of (Pow12), and set $e=\sqrt{\tau_\nu}$, $D=e\sqrt{\log(1/\tau_\nu)}$. The mass in $|y-1|\le 2e$ is $o(D)$. To see this take $g(x,y)=\phi((x-1)/e)\phi((y-1)/e)$ with $\phi$ smooth, equal to one on $[-2,2]$ and zero outside $[-3,3]$. By (Des1) the spectator mass in this support is $O(D)$. The square-root bound from (Ang10) is therefore $O(e\sqrt{D/e})=o(D)$. As in §2 the replacement by $U$ costs $o(D)$, and the diagonal integral and regular term each cost $O(e)$. The remaining jump term $\int g(y,y)\,d\rho(y)/P_*(y)$ dominates a positive fixed multiple of the requested mass. This works at every fixed $z_i$ by dilation.

Consequently §§1–2 apply with no trace quadrature and with twice the coefficient in (Ang3), yielding $c_{\rm cont}=\sqrt2\,c_*$. To realize the bound for a parameter $t$, use the simultaneous perturbation of §4 with parameter $2t$. By [the continuum flow argument](designs.md) and (Ang9), $\tau_\nu\le t+o(t)$. The counts have the desired limit since $\log(1/(2t))\sim\log(1/t)$. As before (Des1) gives $\tau_\nu\ge c t$ first and then the sharp upper constant forces $\tau_\nu\sim t$.
