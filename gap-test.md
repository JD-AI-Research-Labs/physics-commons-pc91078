# A quadratic spacing penalty from entries at distance one

We strengthen [(SL2)](sharp-lower.md). Use its notation, so $U$ is the union of the assigned scaled gaps, $z(x)=z_I=h/\delta$ on each, $q_*(x)=\ell/\sqrt{x}$, $k_*<0$, and $v=(s^\gamma+\delta)^{1/128}$. On retained shells with $J_s\le K_0$ the lower contribution can be made at least
$$
     k_*\log 2 +c\int_U(z-q_*)^2\,dx
         +c\delta\sum_I |z_I-q_I|^3-K\sqrt v                \tag{G4}
$$
where $c>0$ is fixed and $q_I$ is the tapered midpoint value in [sharp-lower §3](sharp-lower.md). For the excessive-count case of §2 set $q_I=0$ on all assigned gaps. The same choice of cutoffs as in the proof there works after decreasing them if necessary. Empty shells satisfy (G4) automatically.

In the case of excessive counts in [sharp-lower §2](sharp-lower.md) the plateau test already suffices. Indeed the two errors to be controlled in (G4) are bounded by $2J_s+K$ and $J_s$, whereas in that case the gain is bounded below by a positive constant times $v/\delta$, which can be made uniformly large. Thus assume (SL5).

## 1. A second short test

Use $q$ from [sharp-lower §3](sharp-lower.md) and let $q_I$ denote its midpoint value. Fix constants $0<a<b$ such that $2a\le q_*\le b/2$ on $[1,3]$. Select those gaps $I=[l,r]$ satisfying all of the following.

* The midpoint lies in $U_0$ at distance more than $9v$ from both ends.
* $a\le z_I\le b$.
* Both neighboring gaps have scaled length at least $a\delta$.

The mesh in $U$ is at most $m=O(v^{85})$, so both neighbors exist within $U$, and their midpoints and that of $I$ lie where $q=q_*$. Set
$$
          w'(l,r)=w'(r,l)=\alpha\delta(z_I-q_I)
$$
on selected pairs and zero on every other pair. Here $w'$ denotes a second array distinct from $w$. The constant $\alpha>0$ will be small and fixed. As in (L12), convert to the test array by multiplication by $\sqrt s/n$. Write $D$ for the scaled cost from [sharp-lower §2](sharp-lower.md).

The only differences involving this value are on the gap immediately to the right of $r$ in the column with spectator $l$, and on the gap immediately to the left of $l$ in the column with spectator $r$. The incident gaps are omitted. No such difference involves two selected entries. Hence its quadratic cost is bounded by $2w'(l,r)^2/(a\delta)$. The trace gain is $2z_Iw'(l,r)$. We claim
$$
          D(u,w')=\sum_{\rm selected}q_Iw'(l,r)+O(\sqrt v).       \tag{G5}
$$
In fact the exact multiplier of $w'(l,r)$ in the cross term before doubling is the mean slope in the column of $r$ on the left neighbor minus the mean slope in the column of $l$ on the right neighbor.

When $\delta>(\log n)^{-2}$, (SL4) permits replacement by $U_*$ on each neighboring gap at cost $K s^\gamma/\delta$ in slope, since both lengths are at least $a\delta$. The sum of the absolute entries is bounded by (SL5). The total error is $O(v)$ as in the first range of [sharp-lower §4](sharp-lower.md). The reference slopes can then be replaced by their traces at cost $O(m)$ using one-sided smoothness.

When $\delta\le(\log n)^{-2}$, use the quantitative estimate in the second range of that section with the fixed smooth reference traces. For each selected gap and spectator take the interval from the spectator to the far end of the relevant neighboring gap. Its length is between $2a\delta$ and $2m$ and the neighbor occupies a fraction at least $a/(a+b)$ of this length. If the total length is smaller than $\delta$, enlarge the interval from the same spectator to length $\delta$, in which the neighbor still occupies at least a fraction $a$. Thus the mean absolute slope error on the neighbor is at most a fixed multiple of the corresponding error in the sampling estimate, which requires an interval starting at the spectator. Apply it on each side separately. There is at most one selection for a given spectator and side, and $|w'|\le K\delta$, so the total error is $O(\sqrt v)$. The sampling estimate for a subset follows by extending to all sites in the fixed compact interval with arbitrary admissible lengths, since the errors are nonnegative.

In both cases the difference of the two reference traces is $a_-^*(r)-a_+^*(l)=q_I+O(m)$ by (K5) for the limit. This proves (G5). Consequently the net gain of the new test is at least
$$
      (2\alpha-2\alpha^2/a)\delta
           \sum_{\rm selected}(z_I-q_I)^2-O(\sqrt v).          \tag{G6}
$$
Take $\alpha=a/2$. Its square cost is bounded by a fixed constant by (SL5).

## 2. Mixing the tests

Use $19/20$ of the short array $w$ in (SL7) and $1/20$ of $w'$ as one array. By concavity of the objective its gain is at least the weighted mean of (SL7) and (G6). As $19\cdot3/(20\cdot8)=57/160>1/3$, (L15) in this calculation now holds with a positive remainder at least $(57/160-1/3)|z_I-q_I|^3$ for either sign of $z_I-q_I$. We can use the same broad correction as in [sharp-lower §5](sharp-lower.md), since the combined square cost of the short array is uniformly bounded and its interaction with the broad correction is $O(\sqrt{\delta/v})$. Thus in addition to the target lower bound there, we retain a fixed positive multiple of
$$
      \delta\sum_I |z_I-q_I|^3+
             \delta\sum_{\rm selected}(z_I-q_I)^2              \tag{G7}
$$
up to a total error $O(\sqrt v)$.

It remains to show that (G7) controls the integral in (G4). We may use $q_I$ instead of $q_*(x)$ on $I$ at cost $O(v+m)$ in the integral of the squared profile difference, by the taper strips, the possible right overshoot and smoothness of $q_*$. Apply the squared triangle inequality. The new integral is $\delta\sum z_I(z_I-q_I)^2$. On selected gaps $z_I\le b$. On gaps with midpoint outside the prescribed interior, use
$$
        z_I(z_I-q_I)^2\le K(|z_I-q_I|^3+z_I).
$$
Their combined length $\sum\delta z_I$ is $O(v+m)$ since they are disjoint and lie near the ends or in the overshoot. For all remaining gaps $q_I=q_*$ at the midpoint. If $z_I<a$ or $z_I>b$, then $z_I\le 2|z_I-q_I|$. Otherwise a neighboring gap has $z<a$ and lies where $q=q_*$ at its midpoint. Its cubic error is at least $a^3$, paying for the bounded quantity $z_I(z_I-q_I)^2$ of the unselected gap. A neighbor is charged at most twice. This proves the claimed control. Reserve half the cubic term of (G7) before this comparison to obtain both terms in (G4) simultaneously.
