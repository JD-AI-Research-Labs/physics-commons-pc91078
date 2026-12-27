# Summable errors in the quantile upper bound

With (Pow1) and (Pow8) from [the power rate](rates.md), the upper estimate (Q6) of [the quantile expansion](sharp.md) improves to
$$
 \frac{n(F_n^{\rm q}-1/3)}2
       \le C+\delta\int_{t_0}^{1-t_0}
           \left(\frac{d'(x)^2}{2}-\frac{\lambda(x)^2}{6}\right)dx
          +O(\delta),                                          \tag{Pow9}
$$
where $N=n+1$, $\delta=1/N$ and $t_0=\delta^{2/3}$. Thus in [the explicit expansion](expansion.md) the quantile chain and the infimum satisfy
$$
 F_n\le F_n^{\rm q}\le
 \frac13+\frac{2C}{n}
       -\frac{(4-3A(1)^2)C}{9E}\frac{\log n}{n^2}
       +O(1/n^2).
$$

We work through the group errors of [sharp §§2–3](sharp.md). For an interior group of quantile cells at a sufficiently small dyadic distance $s$ from zero put $\rho=\delta/s^{3/2}$. The cells in the variable $v=x/s$ lie in a fixed compact subinterval $D$ of $(0,\infty)$. Set
$$
 p_s(v)=s^{-1/2}p(sv),\qquad p_*(v)=\sqrt v/\ell,\qquad
 q(v)=1/p_*(v),\qquad \widehat H(v)=\sqrt s\,h(sv)/\delta,
$$
where $h$ is the length of the containing cell. On the scaled group, $\widehat H=1/\bar p_s$ for the Lebesgue cell averages $\bar p_s$. Each scaled cell has length $O(\rho^{2/3})$ by the interval mass lower bound. By (Pow1), also on $D$ after rescaling its right endpoint, and the smoothness of $p_*$,
$$
                   \int_{\rm scaled\ group}|\bar p_s-p_*|
                                 \le K(s^\gamma+\rho^{2/3}).
$$
Indeed averaging contracts the $L^1$ error, and averaging $p_*$ changes its values by at most $K\rho^{2/3}$. The $L^3$ norm of $\widehat H$ is bounded independently of the group by Jensen and (9). Using $|\widehat H-q|=\widehat H q|\bar p_s-p_*|$ and Hölder gives
$$
 \int_{\rm scaled\ group}|\widehat H-q|^2
     \le K \int_{\rm scaled\ group}
                       (1+\widehat H)^2|\bar p_s-p_*|^{1/3}
     \le K(s^\gamma+\rho^{2/3})^{1/3}.
$$
For the first inequality interpolate with $|\widehat H-q|\le K(1+\widehat H)$. Thus by (Pow8) there exists $\alpha>0$ with
$$
      \left\|h/\delta-\lambda\right\|_{L^2(\mathrm{group},dx)}
                          \le K(s^\alpha+\rho^\alpha).          \tag{Pow10}
$$
The bound applies by reflection on the right. The sum of the right sides over all such groups stays bounded, since $s$ decreases geometrically to order $\delta^{2/3}$ and $\rho$ increases geometrically to order one.

The error in (Q12) on a group is at most $K\delta(s^\alpha+\rho^\alpha)$ by (Pow10) and the two bounded $L^2$ norms from (Q1)–(Q2), before the factor $n\delta=1-\delta$. That factor costs $O(\delta^2\log N)$ in the full expression. The extreme cells, shifts of cutoff and the bounded number of remaining central groups cost $O(\delta)$ as in (Q12). This gives an $O(\delta)$ remainder there.

The first term in (Q13) has the same summable replacement error by (Q10) and (Pow10). All other errors in the proof of (Q13), including the centered term and the integral of $C_L'$, already cost $O(\delta)$ in total, using the absolute group estimates on the finitely many central groups. Thus (Q6) gives (Pow9). Finally the last paragraph of [rates §5](rates.md) makes the integral equal to
$$
     \frac43\ell^2\left(\frac{A(1)^2}8-\frac16\right)\log N+O(1)
$$
by reflection. Substitution yields the stated upper bound.
