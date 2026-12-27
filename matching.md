# Matching the quantile bound over all networks

Here is the lower bound matching (Q6) of [the quantile expansion](sharp.md). In this file $d,\lambda$ in unscaled coordinates refer to the original continuum design. With $t_0=(n+1)^{-2/3}$,
$$
  \frac{n(F_n-1/3)}2
       = C+\frac1n\int_{t_0}^{1-t_0}
           \left(\frac{d'^2}{2}-\frac{\lambda^2}{6}\right)dx
          +o\left(\frac{\log n}{n}\right).                       \tag{L5}
$$
This is also the expansion for the quantile chain. The coefficient is expressed using the continuum minimizer. No convergence of its normalized reservoir mass is assumed.

## 1. Localizing the lower bound

By [Zhang and Cui §3](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex) it suffices to prove the lower estimate along near-minimizing chains with distinct interior levels $0<x_1<\cdots<x_n<1$. Assume $F-F_n=O(n^{-2}\log n)$. The setup and estimate (F20) in [networks](networks.md) give
$$
      M=\sum_i h_i^3=O(n^{-2}\log n),\qquad h_i=x_i-x_{i-1}
$$
with $x_0=0$ and $x_{n+1}=1$. We will bound $n(A-C)$ for $A=n(F-1/3)/2$.

Use the array $f(x_i,x_j)/n$ for $i\ne j$ as the initial test in ZC (2). For each gap $I=[l,r]=[x_{i-1},x_i]$ put
$$
 \begin{split}
 B_I={}&\frac{n^2}3 |I|^3+2n\left(|I| f(l,r)-\int_I d\right)\\
       &+\sum_{y\in\{l,r\}\cap(0,1)}
                        \int_I |a(x,y)|^2\,dx .
 \end{split}                                                     \tag{L6}
$$
Then $n(A-C)\ge\sum_I B_I$. Indeed the exact cost subtracted for an unscaled test $v$ (array $v(x_i,x_j)/n$) in $nA$ is
$$
    \sum_{j=1}^n\sum_{I:\ x_j\notin I}
        |I|\left(\frac{v(r,x_j)-v(l,x_j)}{|I|}\right)^2 .
 \tag{L7}
$$
For $v=f$ this costs at most $nC$ less the last terms of (L6), by (1) and Cauchy–Schwarz. The trace term in $nA$ is $2n T_h(v)$. Later changes in the array will use their exact incremental costs in (L7).

Consider dyadic shells $[s,2s]$ on the left and their reflections on the right, $s=2^{-k}$ with $k\ge2$. Assign a gap to a left shell by its left endpoint in $[s,2s)$, and use the reflected rule on the right. Only retain shells with
$$
     s\le1/\log n,\qquad ns^{3/2}\ge(\log n)^2,\qquad
                   n^2\sum_{I\ \text{assigned}} |I|^3\le K_0
 \tag{L8}
$$
for a fixed large $K_0$. These assignments cannot overlap for large $n$. In any shell meeting the first two conditions the maximum gap divided by $s$ tends uniformly to zero by the bound on $M$.

Here are the costs of discarded regions.

* In a shell of the first two types the negative part of the sum in (L6) costs at most $K n\sqrt{\sum_I |I|^3}$ over its assigned gaps by the shell estimate proving (F20), since all gaps fit in $[s,4s]$ in the oriented coordinates. At most $K\log n/K_0$ such shells fail the last condition. Cauchy–Schwarz bounds the total lower-bound loss by $K\log n/\sqrt{K_0}$. Dropping those shells from the integral in (L5) costs $O(\log n/K_0)$ by (Q1).
* Outside the range of the first two conditions we lose $o(\log n)$. For the integral this is immediate from (Q1) and the $O(\log\log n)$ dyadic scales between the cutoffs. For the gaps use the same grouping as in (F20), with the following detail at the very ends. All gaps entirely within $n^{-2/3}$ of an endpoint cost in total $O(1)$ on the negative side by $K n\sum |I|^{3/2}$. The one crossing this threshold at each end costs $O(n\sqrt M)$. Among the remaining gaps only $O(\log\log n)$ shells or a fixed central compact interval are needed. Indeed the closer endpoint distance in each of these shells is at least $n^{-2/3}$ and either below $2((\log n)^2/n)^{2/3}$ or above $1/\log n$ up to fixed factors. A gap longer than its nearer endpoint distance occurs a bounded number of times per such scale by disjointness. Its loss is at most $K n |I|^{3/2}$. For shorter gaps use the shell estimate of (F20) on the appropriate side. Cauchy–Schwarz over these groups gives the assertion.

We shall use separate array corrections inside each retained shell. Each such correction is zero unless both coordinates belong to its open shell. Thus the costs and gains add, since different shells involve disjoint sets of spectator sites. Within a shell all corrected entries and all horizontal differences involving them can be kept a fixed relative distance from its ends.

## 2. The baseline in one shell

Take any sequence of retained left shells and extract as in [sampling](sampling.md). Reflect both coordinates for right shells. For §§2–4 measure coordinates in units of $s$ and use the scaled notation there. The shell is $[1,2]$, the nodes are $y_i=x_i/s$, the mesh parameter is $\delta=(ns^{3/2})^{-1}$ and $a_\pm$ denote the scaled traces. Now write $I=[l,r]$ for a **scaled** assigned gap, $h=r-l$ and $z_I=h/\delta$. Thus
$$
      \sum_I h^3/\delta^2\le K_0,\qquad
                   \max_I h\le K_0^{1/3}\delta^{2/3}.
 \tag{L9}
$$
The union of the assigned gaps differs from the shell by a set of length $o(1)$ at its ends. Throughout these sections, sums over $I$ are over assigned gaps.

In these units the three terms of (L6) are
$$
   \delta z_I^3/3,\quad
   \frac2\delta\left(h u(l,r)-\int_I d\right),\quad
   \int_I \big(|a(x,l)|^2+|a(x,r)|^2\big)\,dx .
$$
We record two asymptotics. First,
$$
 \sum_I\frac2\delta\left(h u(l,r)-\int_I d\right)
                    =-\sum_I z_I\int_I\lambda +o(1).             \tag{L10}
$$
The trapezoidal error costs $O(\max h^2/\delta)=o(1)$ by the uniform curvature bound on a compact enlargement. For the other term use
$$
 d(l)+d(r)-2u(l,r)
         =\int_I [a(x,r)-a(x,l)]dx .
$$
For $l<x<r$ the difference is $\lambda(x)$ plus the integral of $c(x,y)$ over $l<y<r$ off the diagonal, by the vertical traces in [sharp §1](sharp.md) and the section assertion in [sampling §1](sampling.md). Thus the absolute error after summation is bounded by
$$
   \sum_I \frac h\delta \left(h\int_I\lambda\right)^{1/2}
                  \left(\int_{I^2} c^2p(y)\,dx\,dy\right)^{1/2}
       \le K\sqrt{K_0}\left(\max_I\int_I\lambda\right)^{1/2}=o(1)
$$
by (L2) and (L9). This proves (L10).

Second,
$$
   \sum_I \int_I \big(|a(x,l)|^2+|a(x,r)|^2\big)\,dx
                =\frac12\int_1^2\big((d^{*\,\prime})^2+(\lambda^*)^2\big)+o(1).
 \tag{L11}
$$
Indeed replace the two derivatives by $a_+(x),a_-(x)$, respectively. Their integrated squared errors over all the gaps cost at most $K\max_I\int_I\lambda=o(1)$ by the same vertical estimate. Now use the strong convergence of the two traces in (L1) and its discussion. We write $d^{*\,\prime}$ for the derivative of the limiting diagonal.

## 3. Correcting short gaps

The approximation in (L10) alone leaves a signed cubic remainder at the candidate optimal spacing. Close groups of sites could benefit from the negative part of this cubic. We correct the test in a thin strip along the diagonal.

Fix any smooth nonnegative function $q$ compactly supported in $(1,2)$, extended by zero, and let $\beta=3/8$. Add the following symmetric correction in scaled units,
$$
        w(x,y)=-\beta\delta
              \left(q\left(\frac{x+y}{2}\right)
                          -\frac{|x-y|}{\delta}\right)_+^2 .
 \tag{L12}
$$
This means adding $\sqrt{s}\,w$ to the original unscaled $v$ before division by $n$ in the array. For large $n$ this affects only sites in the open shell, with a fixed positive buffer. Put
$$
      q_I=q((l+r)/2),\qquad D_I=(q_I-z_I)_+ .
$$
The trace change in $nA$ is $-2\beta\delta\sum_I z_I D_I^2$. We claim that the gain including the change of (L7) is at least
$$
   \delta\sum_I
       \left[2\beta(q_I-z_I)D_I^2-\frac83\beta^2D_I^3\right]
          -K(1+\|q\|_\infty)^2\int_1^2 |q-\lambda^*|p^* -o(1).
 \tag{L13}
$$
Here $K$ can be taken independent of $q$ and the $o(1)$ is for fixed $q$. The coefficient of $D_I^3$ in the brackets is $3/8>1/3$.

**Square cost.** For a spectator $y_j$ replace the squared differences of $w$ divided by gap length by integrals of $|w_x|^2$. This uses the scaled version of (L7), in which the square-root and length scalings cancel. Start on each side at the next node, since the incident gaps are omitted. On either side, with $v=|x-y_j|/\delta$, the derivative has modulus at most
$$
       2\beta(q(y_j)-v)_+ + O_q(\delta)
$$
for $v$ in a fixed bounded range containing its support and that of the leading term. Thus a side starting after gap $I$ costs at most
$$
             \frac43\beta^2\delta D_I^3+O_q(\delta^2)
$$
by integration from $v=z_I$ and replacing $q(y_j)$ by $q_I$ when the term can be nonzero. This replacement then costs $O_q(\delta)$ in its argument. Both endpoints together give the stated coefficient $8/3$. By (L1) the sum of all errors is $o(1)$.

**Cross cost.** On each nonincident gap write $\overline w_x(x,y_j)$ for the average of $w_x$ there. The cross cost before subtraction in the objective is
$$
               2\sum_j\int a(x,y_j)\overline w_x(x,y_j)\,dx ,
$$
where the averages are set to zero on incident gaps. First replace $a(x,y_j)$ by $P_+(y_j)$ on the right and $P_-(y_j)$ on the left for fixed smooth functions $P_\pm$ on $[1,2]$. The limsup of the absolute error is at most
$$
            K(1+\|q\|_\infty)^2
                  \int_1^2 (|P_+-a_+^*|+|P_--a_-^*|)p^* .
 \tag{L14}
$$
Indeed, on each side the multiplier is bounded by $K(1+\|q\|_\infty)$ up to distance $L\delta$, $L=1+\|q\|_\infty$, for sufficiently large $n$ at fixed $q$. There is at most one gap extending past that distance with a nonzero average. If its length is $b$, its multiplier is bounded by
$K(1+\|q\|_\infty)\min(1,L\delta/b)$.
The integrated absolute error per side is therefore bounded by $K L^2\delta$ times the sum of two mean absolute errors, one on the interval of length $L\delta$ and one on the interval of length $L\delta+b$ starting at the spectator. The second can be dropped if the extra gap is absent. Both lengths satisfy the hypothesis of (L4) by (L9), with fixed constants after $q$ is fixed. Apply (L4) on a compact inner interval containing all affected spectators. This proves (L14).

With the replaced slopes the sum telescopes on both sides. A gap $I$ contributes
$$
             2\beta\delta D_I^2\big(P_+(l)-P_-(r)\big)
$$
since $w(l,r)=-\beta\delta D_I^2$ and $w$ vanishes far from the diagonal. Choose $P_\pm=(P\mp q)/2$ where $P$ is smooth. Thus $P_+(l)-P_-(r)=-q_I+O_{P,q}(h)$, with total error $o(1)$. Now let $P$ approximate $d^{*\,\prime}$ in $L^1(p^*dy)$ in the limsup bound (L14). Together with the square cost and trace change this proves (L13).

## 4. The tangent calculation and the sum over shells

Letting the scaled gap length divided by $\delta$ be $z=z_I$, the key elementary inequality is
$$
          \frac{z^3}3-q_I z^2+\frac38(q_I-z)_+^3
                       \ge -q_I^2 z+\frac{q_I^3}3.
 \tag{L15}
$$
Indeed the uncorrected difference from the right side is $(z-q_I)^3/3$. The correction in (L12) thus permits a supporting line for every possible gap length.

In (L10) we may replace $\int_I\lambda$ by $h q_I$ with total limsup error at most $\sqrt{K_0}\|\lambda^*-q\|_{L^2([1,2])}$, by (L9), the strong convergence and uniform continuity of fixed $q$. Apply (L15) in (L6) with (L10), (L11) and (L13). The two terms on the right of (L15), multiplied by $\delta$ and summed, converge to
$$
                  -\int_1^2 q^2+\frac13\int_1^2 q^3 p^* .
$$
For the first use $\delta z_I=h$ and the mesh bound. For the second use (L1), replacing midpoint values by values at the left ends using the vanishing mesh and bounded scaled site counts.

Finally take $q$ approximating $\lambda^*$ by smooth nonnegative compactly supported functions. For precision, first truncate $\lambda^*$ at $B$ and approximate that truncation in $L^2(dy)$ and $L^3(p^*dy)$ with values between zero and $B$. This is possible by density on the finite interval with the sum of the two measures, using cutoff and convolution of bounded approximations. Then let $B$ tend to infinity. Both norms of the discarded tail tend to zero and
$$
        (1+B)^2\int_1^2(\lambda^*-B)_+p^*\longrightarrow0
$$
by (13) and $\lambda^*p^*=1$. Thus all losses vanish, and $q^3p^*$ gives $(\lambda^*)^2$ in the limit. The supremum over such corrections to the assigned baseline has lower limit at least
$$
      \frac12\int_1^2\big((d^{*\,\prime})^2+(\lambda^*)^2\big)
           -\frac23\int_1^2(\lambda^*)^2
             =\int_1^2\left(\frac{(d^{*\,\prime})^2}{2}
                         -\frac{(\lambda^*)^2}{6}\right).
$$

For each shell at each finite size we can take the supremum of the gain among array corrections supported at pairs strictly within that shell, allowing zero. These suprema add in the global lower bound by (L7) and disjointness of affected spectators. The preceding argument for every sequence satisfying (L8) shows that the negative discrepancy from the corresponding integral is $o(1)$ uniformly per retained shell at fixed $K_0$. Indeed a countersequence would admit just such a tangent extraction, and the original integral over that shell converges to the displayed integral by the scaling of the traces and their strong convergence. All approximations in §3 used fixed tests along this extraction.

Sum over $O(\log n)$ shells and use the discarded-region estimates of §1. Divide the discrepancy by $\log n$, take the lower limit and then send $K_0$ to infinity. This proves the lower half of (L5). Its upper half follows from (Q6), since replacing $1/(n+1)$ by $1/n$ there costs $o(n^{-1}\log n)$ by (Q1). It also proves the same expansion for the quantile chain by comparison with the infimum.
