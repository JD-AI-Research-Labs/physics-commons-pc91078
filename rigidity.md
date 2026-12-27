# Uniqueness of the reservoir tangent

Take **any** joint half-line limit $(m,u)$ in [transport §1](transport.md). Its dilations are again such limits. Throughout, $m(dy)=p(y)\,dy$ as in (9). We will show that for $0<x\le y$
$$
 u(x,y)=\ell\sqrt y\, A(x/y),\qquad p(y)=\sqrt y/\ell
 \ \text{a.e.},\qquad
 \ell=\sqrt{C/E},\qquad
 E=\int_0^1\left(A'^2+\frac{(A/2-tA')^2}{t}\right)dt .          \tag{T}
$$
The key is a nonnegative discrepancy whose integral over *all* logarithmic scales is finite. We then show that the contribution of the two ends of the log line cancels. This second step rules out an isolated departure from the power law, which a statement about averages would miss.

## 1. Coordinates

On $0<x<y$ use $s=\log y$, $t=x/y$, so $dx\,dy=y^2dt\,ds$. Define
$$
 \begin{gathered}
 L(s)=\sqrt y/p(y),\qquad L_y=L(s),\qquad L_x=L(s+\log t),\\
 F(s,t)=u(ty,y)/\sqrt y,\qquad D(s)=F(s,1),\\
 (B,G,H)=y^{3/2}(u_{xx},u_{yy},u_{xy})(ty,y).
 \end{gathered}
$$
Here $B$ denotes a rescaled derivative, no longer the interval endpoint. We use $B_0,G_0,H_0$ and the operators $B[w],G[w],H[w]$ from [the profile calculation](profile.md). The chain rule in the open triangle gives
$$
 B=F_{tt},\qquad
 G=G[F]+F_{ss}-2t F_{st},\qquad H=H[F]+F_{st},                 \tag{18}
$$
where the bracketed expressions differentiate only in $t$. These are distributional identities, also justified on separated rectangles by [(K2)](curvature.md). By (8) and the two traces in [curvature](curvature.md),
$$
 B/L_y+\sqrt t\,G/L_x=0,\qquad
 2F_t(s,1-)-D(s)/2=L_y+D'(s) .                               \tag{19}
$$
Indeed $F_t(s,1-)=\sqrt y\,a(y-,y)$ and $\sqrt y\, d'(y)=D'+D/2$. We have $F(s,0)=0$, $|F(s,t)|\le\sqrt{Ct}$, and $\int_0^1 F_t^2dt\le C$. Estimates (9) and [(10)–(16)](density.md) give uniformly bounded integrals of $L^q$ for each fixed finite $q>0$ and of $L^{-2}$ on every unit interval of $s$. This follows by dilating to $1\le y\le e$. Concavity and the bound on $d$ give a uniform bound for $D'$ as well.

## 2. A weighted curvature inequality

Take $0\le\chi\le1$ smooth with compact support on the log line. Use $\chi_y=\chi(s)$ and $\chi_x=\chi(s+\log t)$. Integrals over $s,t$ without other limits are over $\mathbb R\times(0,1)$, with measure $ds\,dt$. Applying (K1) with weight $\sqrt x\,\chi(\log x)$, and folding the two triangles together, gives
$$
 \begin{aligned}
 \int_{\mathbb R} D(\chi/4-\chi'')\,ds
 &\ge\iint \left\{
   \chi_x\sqrt t\, B^2/L_y+\chi_y\sqrt t\, G^2/L_x
       +\chi_y H^2/L_y+\chi_x t H^2/L_x \right\}\\
 &=\iint\{\chi_y J+(\chi_x-\chi_y)U\},\\
 J&=\sqrt t\, B^2/L_y+\sqrt t\,G^2/L_x+H^2/L_y+tH^2/L_x,\\
 U&=\sqrt t\,B^2/L_y+tH^2/L_x .
 \end{aligned}                                               \tag{20}
$$
For the left side use $\kappa=-d''$ and
$(\sqrt x\,\chi(\log x))''=x^{-3/2}(\chi''-\chi/4)$. On the right, for example, the horizontal derivative cost carries $p(y)\sqrt{x}$ and the mixed cost at $x$ carries $p(x)\sqrt{x}$.

Here are useful absolute integrability bounds. In each strip $a<s<a+1$, the integral of $J$ is bounded independently of $a$. Also, writing
$$
 V=L_x(\sqrt t\,G_0^2+tH_0^2),
$$
we have
$$
 \int_a^{a+1}\int_0^\delta (J+V)\,dt\,ds\le K\delta
                    \qquad(0<\delta<1/2).                     \tag{21}
$$
Indeed for $t<1/2$ bounds (K2)–(K3) give
$|H|\le K$, $|B|\le Kt^{3/2}/L_x$ and $|G|\le Kt/L_y$.
The two pure costs together are bounded by
$K(t^{7/2}L_x^{-2}L_y^{-1}+t^{5/2}L_y^{-2}L_x^{-1})$.
For the first product integrate $L_x^{-2}$ in $t$ first, using
$\int_0^\delta L_x^{-2}\,dt\le K\delta$ by dyadic subdivision and the unit-interval bound. For the second product do the same with $L_x^{-1}$. The mixed costs and $V$ follow directly by integrating in $s$. For $1/2\le t\le1$ choose a translate of a fixed cutoff equal to one on $[a-\log2,a+1]$ in (20). This directly bounds the unshifted $J$ there, using the first line of (20) with nonnegative terms. These arguments justify the split in (20) also for very small $t$, by summing over dyadic shells, since each shift ranges over a bounded interval on its own shell.

In particular $B$ is integrable over finite strips by Cauchy–Schwarz with $\sqrt t\,B^2/L_y$ and $L_y/\sqrt t$. Thus $F(s,\cdot)\in W^{2,1}(0,1)$ a.e. with norm integrable on such strips. Integration in $s$ commutes with the endpoint traces. The same weighted argument gives local strip integrability up to $t=0,1$ for $G$ and $H$.

## 3. Comparing with the profile at two local amplitudes

Complete four squares,
$$
 J_*=
 \sqrt t\,\frac{(B-L_y B_0)^2}{L_y}
 +\sqrt t\,\frac{(G-L_x G_0)^2}{L_x}
 +\frac{(H-L_y H_0)^2}{L_y}
 +t\,\frac{(H-L_x H_0)^2}{L_x}.
$$
With $q=G/L_x-G_0$, the first two terms sum to
$\sqrt t(L_x+tL_y)q^2$ by (19) and (P1).
The last two are at least
$t H_0^2(L_x-L_y)^2/(L_x+tL_y)$ by minimizing over $H$. Define
$$
 M=B+\sqrt t G-\sqrt t(L_x-L_y)G_0=\sqrt t(L_x-L_y)q .
$$
The arithmetic-geometric mean inequality therefore gives
$$
 J_*\ge 2t^{1/4}h\,|M|,\qquad
 |R M|\le\rho J_*                                             \tag{22}
$$
by (P2). Both mixed derivative costs are essential here.

We derive an integrated inequality, displaying the end terms to permit a second use of it. Define
$$
 \begin{aligned}
 \mathcal S(\chi)={}&\iint(\chi_y-\chi_x)U\\
    &+\iint[\chi(s-\log t)-\chi(s)]\,L_y(t^{3/2}G_0^2+tH_0^2),\\
 \mathcal D(\chi)={}&\int_{\mathbb R} D(-\chi''+A_1\chi'/4)\,ds\\
    &-\iint\left\{(2G_0+R)\sqrt t\,(\chi'' F+2t\chi' F_t)
                    -2(1+t)H_0\chi' F_t\right\},
 \end{aligned}
$$
where derivatives of $\chi$ are evaluated at $s$. We claim
$$
 (1-\rho)\iint\chi_y J_*
 \ \le\ \iint\chi_y[J_*-R M]
 \ \le\ \mathcal S(\chi)+\mathcal D(\chi).                    \tag{23}
$$

To see the second inequality, expand the squares. Use (20) for $J$. For the profile squares the terms involving $L_x$ equal $V$. Replacing $L_x$ by $L_y$ gives the total profile cost $(A_1/4)\int\chi L_y\,ds$ by (P4). Keep the difference and combine it with the last term of $-RM$. Together they give
$$
 \iint\chi_y(L_x-L_y)
 \big\{\sqrt t(G_0^2+R G_0)+tH_0^2\big\}.
$$
Since $G_0+R=tG_0$, a change of variable in $s$ gives the second term of $\mathcal S(\chi)$. Its first term comes from (20). Now take
$$
 w(t)=\int_{\mathbb R}\chi(s)F(s,t)\,ds .
$$
It is admissible in (P3) by §2. By (19),
$$
 w(1)=\int\chi D\,ds,\qquad
 2w'(1)-w(1)/2=\int(\chi L_y-\chi'D)\,ds .
$$
Consequently the remaining boundary terms give the first line of $\mathcal D$ plus the boundary expression of (P3). Under integration against $\chi$, (18) turns $B$ into $B[w]$ and $G,H$ into $G[w],H[w]$ plus the respective errors
$$
 \int (\chi''F+2t\chi' F_t)\,ds,\qquad -\int\chi' F_t\,ds .
$$
These follow by testing first inside $0<t<1$ and then using strip integrability. Their coefficients are $-\sqrt t(2G_0+R)$ and $-2(1+t)H_0$. This gives the rest of $\mathcal D$. All terms left cancel by (P3), proving (23).

## 4. Finite total discrepancy

Use $\chi_N=\mathbf 1_{[-N,N]}*\eta$, where $\eta\ge0$ is smooth of integral one supported in $(-1,1)$. The first two derivatives are supported within one unit of the two ends and uniformly bounded. Thus $\mathcal D(\chi_N)=O(1)$ by the row bound. On $2^{-j-1}<t\le 2^{-j}$, $j\ge0$, the differences of cutoffs in $\mathcal S$ vanish except within $1+(j+1)\log 2$ of the two ends. By (21) the cost there is $O((j+1)2^{-j})$, using the full strip bound on the first shell. For the second difference use the unit-interval bound for $L_y$ and bounded profile factors. Summation gives a bound uniform in $N$. From (23) and $\rho<1$ we obtain
$$
                   \iint J_*<\infty .                         \tag{24}
$$

## 5. What a vanishing discrepancy implies

First suppose a tangent has $J_*=0$ a.e. Then $H_0=-h$ never vanishes, and the two mixed squares force $L(s)=L(s+\log t)$ for almost every pair $(s,t)$. This is equality at almost every ordered pair of points on the log line by change of variables, so $L$ is a positive constant $l$. The first square and the boundary value at zero give $F=lA+\alpha(s)t$. The mixed square and (18) now give $\alpha'-\alpha/2=0$ in distributions. Boundedness on the entire log line forces $\alpha=0$. By symmetry the kernel is determined on both triangles. For each fixed $y$ the energy from $0<x<y$ is $l^2\int_0^1 A'^2dt$ and from $x>y$ it is
$l^2\int_0^1(A/2-tA')^2dt/t$ by setting $t=y/x$. Saturation (1) gives $l=\ell$, proving (T) for every such tangent.

Now translate $s$ by any sequence $a_j$ tending to either end of the line. This amounts to dilating the tangent by $\exp(a_j)$. After passage to a subsequence these dilations converge to a tangent of the original design. Indeed the set of joint limits is the intersection of the nested closures of all scales below $1/k$ in the local uniform and vague topologies. These are compact by the mass and row bounds with zero extension, or one can approximate each dilation on growing compact sets by a diagonal sequence of the original scales. The associated $F$ converge uniformly on compact strips including $0\le t\le1$. Their $t$ derivatives converge weakly in $L^2$ there by the row bound. By (13) and (16), the translated $L$ converge strongly in every finite $L^q$, $q\ge1$, on compact log intervals.

On a fixed bounded strip with $t\ge\delta>0$ the translated $J_*$ tend to zero in integral by (24). Cauchy–Schwarz and the bounds on $L$ then imply that the four differences in its numerators tend to zero in $L^1$. By (18) the derivative limits in distributions inside the strip are the corresponding derivatives of the limit kernel. Both $L_x$ and $L_y$ pass to the limit strongly there. Taking arbitrary strips and $\delta$ gives $J_*=0$ for the limiting tangent. The preceding paragraph identifies it uniquely. Thus the convergence to (T) holds under translation to **either** end without subsequence selection.

## 6. Removing the end terms

In $\mathcal D(\chi_N)$ the two translated derivative functions are opposite copies of $\eta$ or of $\eta'$. The limiting $D,F,F_t$ at the two ends are identical, so their contributions cancel in the limit by the convergence just proved. In particular weak convergence of $F_t$ suffices, since the coefficients are fixed and bounded after translation.

Fix $0<\delta<1$. On $t\ge\delta$ the terms in $\mathcal S(\chi_N)$ are supported in strips of fixed width around the two ends. On each of them
$$
 U\ \longrightarrow\ \ell(\sqrt t B_0^2+tH_0^2)
                              \quad\text{in }L^1
$$
after translation. Indeed (24) makes $t^{1/4}\,B/\sqrt{L_y}$ and $\sqrt t\,H/\sqrt{L_x}$ close in $L^2$ to $t^{1/4}\,\sqrt{L_y}B_0$ and $\sqrt t\,\sqrt{L_x}H_0$, respectively, and $L_x,L_y$ converge in $L^1$ to $\ell$. Thus we can replace both $U$ and $L_y$ in the two terms by their limits with error $o(1)$. For these limits, independent of $s$, the differences integrate to zero by translation invariance in $s$. Finally (21) and the summable bound of §4 allow $\delta\downarrow0$ uniformly in $N$. This proves $\mathcal S(\chi_N)\to0$.

By (23), $J_*=0$ on every bounded strip of the **original** tangent. Section 5 proves (T). Since the initial tangent was arbitrary and joint blowups are precompact, the full family converges to (T). The mass bound at zero and the absence of a limiting atom at one give
$$
 \boxed{\displaystyle
 \lim_{r\downarrow0}\frac{\mu([0,r])}{r^{3/2}}
   =\int_0^1\frac{\sqrt y}{\ell}\,dy
   =\frac23\sqrt{E/C}.}
$$
In fact the convergence of rescaled densities is locally in $L^1$ by (16), including at zero. This proves (17) as well.
