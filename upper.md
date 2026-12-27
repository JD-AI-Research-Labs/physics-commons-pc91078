# A quantile chain and an exact flow on its pair graph

This proves the upper estimate for finite networks in [the network bounds](networks.md). The quantiles are those of the **original** minimizing probability measure. No smooth approximation or positive floor on its density is needed.

## 1. Quantile cells

Use the unscaled notation of [transport](transport.md) with $u=f$, $m=\mu=p\,dx$, $a=f_x$, $b=f_{xx}$ off the diagonal and $\kappa=-d''$. Set $N=n+1$, $\delta=1/N$ and choose $x_i$ by $\mu([0,x_i])=i/N$, $0\le i\le N$. Put $h_i=x_i-x_{i-1}$ and $I_j=(x_j,x_{j+1})$, $0\le j\le n$. Consider the chain with rates $1/h_i$. The interior site occupations have means $x_i$ because the flux is constant.

For a dyadic scale $s\le1/2$ use intervals at distances comparable to $s$ from either endpoint, with fixed comparison constants. On such an interval $J$, uniformly in the scale,
$$
  \mu(J)\le K s^{3/2},\qquad \kappa(J)\le K s^{-1/2},\qquad
  \int_J p^{-j}\le K s^{1-j/2}\quad(1\le j\le3),\qquad
  |d'|\le K/\sqrt s \quad\text{a.e.}                           \tag{Q1}
$$
These follow by the endpoint mass bounds, concavity and $0\le d(x)\le\sqrt{C\min(x,1-x)}$, then (9) in [transport](transport.md) on rescaled intervals with fixed buffers and Hölder's inequality. We use reflected versions at the right endpoint.

Every interior cell $I_j$, $1\le j\le n-1$, belongs to a group with comparable endpoint distances throughout. Indeed for any adjacent nonzero quantiles on the left their cumulative probabilities differ by a factor at most two, and the cumulative function is comparable to $x^{3/2}$ up to the middle. Reflect on the right, and treat any cell crossing the center with a fixed interior interval for large $n$. Thus we can group all interior cells into $O(\log N)$ dyadic groups, using $s$ down to order $\delta^{2/3}$, with each group's union contained in an interval $J$ as in (Q1). One can split the left and right groups and choose the left buffers away from the right endpoint, and conversely.

On a group put $h(x)=h_{j+1}$ for $x\in I_j$. Then
$$
      \int_{\rm group} h(x)^2\,dx\le \delta^2\int_J p^{-2}\le K\delta^2,
 \quad
      \int_{\rm group} h(x)^2 p(x)^{-1}\,dx
                           \le\delta^2\int_J p^{-3}\le K\delta^2 s^{-1/2}.
                                                               \tag{Q2}
$$
In fact on each cell with conditional probability $\mu/\delta$, its length is $\delta$ times the mean of $1/p$. Use Jensen for the cube of that mean, and in the second estimate bound its square times the second moment by the fourth moment. The two extreme cells have length $O(\delta^{2/3})$. Consequently $n\sum_i h_i^3=O(\log N/N)$.

## 2. Integrating the flux over cells

Use the exact compression of [Zhang and Cui, §§2,6](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex). For a symmetric array $g_{ij}$, $0\le i,j\le n$, zero when either index is 0 or $n$, put
$$
 T_n=\sum_{i=0}^n h_{i+1}g_{ii},\qquad
 D_n=\frac1n\sum_{j=1}^{n-1}\sum_{i=1}^{n}
             \frac{(g_{ij}-g_{i-1,j})^2}{h_{i+{\bf1}_{i>j}}}.
$$
The chain has $n(F-1/3)/2=(n/3)\sum h_i^3+\max_g(2T_n-D_n)$. There is an exact flow formula
$$
 T_n=\sum_{j=1}^{n-1}\sum_{i=1}^n
           (g_{ij}-g_{i-1,j})\int_{I_j}a(x_i,y)\,\mu(dy).
                                                               \tag{Q3}
$$
For each interior $y$ outside an exceptional null set take the continuous representatives on either side of $y$ from (6). Summation by parts integrates the negative derivative of $a(\cdot,y)$ on each interior cell. The regular contributions $-b(x,y)\,dx\,\mu(dy)$ cancel by the second identity of (8) and symmetry of the array. The jump contributes exactly Lebesgue measure on the diagonal by the first identity there. The cells with index zero or $n$ have zero test values. All sampled interfaces lie strictly inside the domain, and are different from $y$ for a.e. row. The integrals exist by the one-sided trace estimates on compact intervals used in (7), with the segment chosen away from the row jump.

By Cauchy–Schwarz and $\mu(I_j)=\delta$ we obtain $T_n^2\le n\delta D_n S$, where
$$
 S=\sum_{j=1}^{n-1}\int_{I_j}
 \left(\sum_{i\le j}h_i a(x_i,y)^2
            +\sum_{i>j}h_{i+1}a(x_i,y)^2\right)\mu(dy).
                                                               \tag{Q4}
$$
Both sums in parentheses use $1\le i\le n$. Thus each horizontal cell uses the endpoint facing the spectator cell. The spectator cell itself is omitted. We can include the two extreme spectator cells in $S$ for an upper bound.

## 3. Quadrature with a split at the diagonal

We show $S\le C+K\delta\log N$. Write
$$
          e(x)=\int a(x,y)^2\mu(dy)=3C-2d(x).
$$
This identity holds with traces at **every** interior sampling node. To see it on a compact subinterval, $a(\cdot,y)^2$ is absolutely continuous on either side of $y$, with regular derivative $2ab$ and a possible jump at $y$. The integrated total variation on the compact is finite by (1), (6), and the trace bounds of (7). The integrated jump measure is absolutely continuous since $\mu$ is. Hence the integral is continuous by dominated convergence at every interior point, using a local bound by the mean square plus the total variation. Now use (3). In particular the variation of $e$ on any interval obeys (Q1) or its integral up to an endpoint.

Consider an interior cell $I=(l,r)$ in a left group at scale $s$. For fixed $I$ put
$$
       L_I(x)=\int_{y<l} a(x,y)^2\,\mu(dy),\qquad
       R_I(x)=\int_{y>r} a(x,y)^2\,\mu(dy).
$$
The contribution of $I$ to the enlarged (Q4) is $h(L_I(l)+R_I(r))$, with $h=r-l$. Since $L_I(x)+R_I(x)\le e(x)$, its excess over $\int_I e$ is at most
$$
        h\big(\operatorname{Var}_I L_I+\operatorname{Var}_I R_I\big).
$$
Here variation includes the endpoints. Write $R_I=e-\int_{y\le r}a^2\,d\mu$. This is important because the large mass of remote rows need not be estimated by absolute variations. From the regular and jump derivatives above, the group excess is bounded by
$$
  K\int_J h(x)
      \left(|d'(x)|+\int_{0<y\le c_0s}|a(x,y)b(x,y)|\,\mu(dy)
         +p(x)\big|a(x-,x)^2-a(x+,x)^2\big|\right)\,dx,         \tag{Q5}
$$
where $h$ is set to zero outside the group and $c_0$ covers all its right endpoints divided by $s$. For right groups reflect, interchanging $L_I$ and $R_I$.

The first term costs $O(\delta)$ by (Q1)–(Q2). For the second use
$$
               \int_{0<y\le c_0 s} a(x,y)^2\,\mu(dy)
                             \le K\sqrt s \quad (x\in J).
$$
Indeed on one side of $x$ choose a segment of length $c_1s$ in a slightly larger interior interval $J'$ avoiding the possible jump at $y$, with $c_1$ small and fixed. As in (7), $|a(x,y)|^2\le C/(c_1s)+2\sqrt C\,\|b(\cdot,y)\|_{L^2(J'\setminus\{y\})}$. Integrate and use Cauchy–Schwarz, (6), $\kappa(J')\le K s^{-1/2}$ and $\mu((0,c_0s])\le K s^{3/2}$. The same estimate for the two traces gives
$$
          \int_J \big(|a(x-,x)|^2+|a(x+,x)|^2\big)\mu(dx)
                                      \le K\sqrt s .
$$
Thus the second term of (Q5) costs at most $K(\sqrt s\int_J h^2)^{1/2}\kappa(J)^{1/2}=O(\delta)$. In the third term the jump has modulus $1/p$ before multiplying by the sum of the two traces. Hence Cauchy–Schwarz bounds the cost by $K(\int_J h^2/p)^{1/2}s^{1/4}=O(\delta)$.

On the first and last cells the enlarged sum samples just $h e(x_i)$ at the inner endpoint. Their combined excess is $O(\delta)$ by the square-root bound on $d$ and the extreme cell lengths. This proves the claimed bound on $S$ since $\int e=C$. As $n\delta\le1$, maximizing the resulting quadratic bound in (Q3) and using (Q2) proves
$$
              n(F-1/3)/2\le C+K\log N/N.
$$
This chain therefore supplies the required upper estimate for the infimum over all networks.
