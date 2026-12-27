# Changing the grid on one scale

Let $\mu=p\,dx$ be the minimizing law and use the unscaled notation of [the quantile flow](upper.md). Suppose $r>0$ is sufficiently small, and let $\mu'$ be a probability equal to $\mu$ off $[r/2,2r]$ with $\mu/2\le\mu'\le 2\mu$. Use the $i/(n+1)$ quantile nodes of $\mu'$ and denote the successive gaps in the original coordinates by $h_i$. Let $S_{\rm old}$ be the enlarged (Q4), including both extreme spectator cells, with these nodes but the **original** integrand $a(x,y)^2p(y)$. If $1/((n+1)r^{3/2})$ is sufficiently small, then
$$
     \frac n3\sum_i h_i^3+\frac n{n+1} S_{\rm old}
             \le \frac{n(F_n-1/3)}2 + K/n .                 \tag{Grid1}
$$

To see this put $m=1/(n+1)$. Choose the last common quantile node at or before $r/2$ and the first common one at or after $2r$. They delimit an interval $J\subset [r/4,4r]$, since $(r/4,r/2)$ and $(2r,4r)$ each have mass at least $c r^{3/2}$ by (Q1) and Cauchy–Schwarz. The two grids coincide outside $J$. On either grid and on every cell $I$ in $J$, writing $h=|I|$,
$$
               h^3\le\mu(I)^2\int_I p^{-2}
                         \le 4m^2 \int_I p^{-2}
$$
by Hölder. Thus $n\sum_{I\subset J}h^3\le K/n$ by (Q1).

For the enlarged quadrature, the contribution from a horizontal cell depends only on its endpoints. In fact (Q13) of [the split quadrature](sharp.md) is valid for either grid, since it is an identity with the original split energies, independent of the subdivision of all spectator cells to either side. Its absolute error from $\int_I e$ is bounded by $K h\int_I (|e_L'|+|e_R'|)$. Summing over $J$, Cauchy–Schwarz gives a bound
$$
        K\left(\sum_{I\subset J} h^3\right)^{1/2}
          \left(\int_J (|e_L'|^2+|e_R'|^2)\right)^{1/2}
                \le K' m
$$
by (Q10). The extreme cells outside $J$ have unchanged contributions as well. This proves an absolute $O(1/n)$ difference separately for the cubic term and the enlarged quadrature between the two grids.

On the original grid, the left side of (Grid1) itself satisfies the upper bound in (Pow9) of [the summable upper estimate](sharp-upper.md). Indeed the estimates there apply directly to (Q12) and (Q13), with the extreme cells included. The factor $n/(n+1)$ in front of the nonnegative quadrature can also be dropped for an upper bound. The resulting explicit expansion has the same constant and logarithmic terms as the lower estimate [(SL1)](sharp-lower.md). Subtracting gives (Grid1).
