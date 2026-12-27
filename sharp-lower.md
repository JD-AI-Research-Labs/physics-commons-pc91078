# Summable errors in the lower bound for arbitrary networks

Combining the following lower bound with [(Pow9)](sharp-upper.md) gives
$$
 \boxed{\quad
 F_n=\frac13+\frac{2C}{n}
       -\frac{(4-3A(1)^2)C}{9E}\frac{\log n}{n^2}
       +O(n^{-2}),\qquad 0\le F_n^{\rm q}-F_n=O(n^{-2}).
 \quad}                                                       \tag{SL1}
$$
This strengthens [(F23)](expansion.md). We keep its notation, including $\ell=\sqrt{C/E}$. The proof refines the gap argument of [matching](matching.md), using a second test on a larger width to cancel a sum weighted by the unknown site counts.

## 1. Localization

As in (L6)–(L7), use chains with distinct interior means and $F-F_n=O(n^{-2}\log n)$, testing first with $f$. Write
$$
    P_n=n\left(\frac{n(F-1/3)}2-C\right),\qquad
    k_*=\ell^2\left(\frac{A(1)^2}{8}-\frac16\right)<0.
$$
The strict sign was checked in [expansion](expansion.md). Let the target contribution per dyadic shell be $k_*\log 2$.

Assign each gap by the endpoint nearer a reservoir, breaking ties arbitrarily. Reflect for the full reservoir so the assigned end is on the left. Group gaps by that endpoint being in $[s,2s)$, $s=2^{-j}$, $j\ge2$, and write
$$
        \delta=\frac1{n s^{3/2}},\qquad
        J_s=n^2\sum_{I\ \text{assigned}}|I|^3 .
$$
Retain shells with $s\le s_0$ and $\delta\le\delta_0$ for fixed sufficiently small constants. There are $(2/3)\log n/\log 2+O(1)$ per side. In each retained shell we prove a lower contribution
$$
     k_*\log 2-O((s^\gamma+\delta)^\alpha)                      \tag{SL2}
$$
for some fixed $\alpha,\gamma>0$. This means the sum of (L6) over assigned gaps plus the gain from an array correction supported at pairs strictly within the shell. These bounds add by (L7), since each horizontal difference uses a single spectator. Their errors sum to $O(1)$ by geometric series in the two directions.

On each shell with $s\le1/8$ the baseline (L6) alone is at least
$$
                  J_s/3-K\sqrt{J_s}.                           \tag{SL3}
$$
Indeed use the shell estimate proving [(F20)](networks.md) on gaps of length at most $s$, all contained in $[s,3s]$. At most one longer gap starts in the shell. Its trace loss is at most $K n |I|^{3/2}$ by the global half-Hölder estimate. The same proof works at $s=1/4$ using the middle compact for shorter gaps. In particular with $K_0$ sufficiently large any retained shell with $J_s>K_0$ already satisfies (SL2) with zero correction. The finitely many larger-scale groups omitted at the center cost $O(1)$ in total. Near either reservoir, assigned starts below the smallest retained scale (including zero) lie within $O(n^{-2/3})$ of it. Their gaps entirely inside this range cost $O(1)$ in total on the negative side by $K n\sum |I|^{3/2}$. For the single possible gap crossing the range use its own cubic term against this loss, at worst $O(1)$ by completing a square. Thus (SL2) suffices for $P_n\ge(4/3)k_*\log n-O(1)$, proving (SL1).

## 2. Scaled shell and control of excessive counts

Work in one retained shell with $J_s\le K_0$, using the scaled notation of (L9)–(L14). Its assigned gaps $I=[l,r]$ of scaled length $h=\delta z_I$ form a consecutive interval $U$ up to endpoints, with
$$
             \delta\sum_I z_I^3=J_s,\qquad
             h\le m=K_0^{1/3}\delta^{2/3}.
$$
Indeed for a left shell the nearer-end assignment is preserved for every subsequent start in the shell until the midpoint of a gap passes the middle of the unit interval. Reflection gives the same description on the right. Thus $U\subset[1,2+m]$ and $U_0=U\cap[1,2]$ is an interval. An empty shell needs no work because $k_*<0$. A missing part of the shell from a large incoming gap will also be harmless by this sign.

Use the reference kernel
$$
 U_*(x,y)=\ell\sqrt{\max(x,y)}\,A\left(\frac{\min(x,y)}{\max(x,y)}\right),
 \quad d_*(x)=U_*(x,x),\quad q_*(x)=\ell/\sqrt x .
$$
On a fixed enlargement of $[1,2]$, by [(Pow8)](rates.md) and [(Pow11)](site-rate.md),
$$
       \|u-U_*\|_\infty+\|d'-d_*'\|_2+\|\lambda-q_*\|_2
              \le K s^\gamma                                   \tag{SL4}
$$
with fixed $\gamma>0$. Set $v=(s^\gamma+\delta)^{1/128}$, so $m=O(v^{85})$. We can take $v$ sufficiently small throughout by the two fixed cutoffs. The scaled counting measure is $\rho=\delta\sum_j\delta_{y_j}$ for $y_j=x_j/s$. The coarse estimate [(R2)](reservoir.md) gives
$$
                   \rho([1,3])\le K(1+\delta\log n).
$$

We first show that we may assume
$$
       \rho(\{y\in U_0:\operatorname{dist}(y,\partial U_0)>2v\})\le K_1
                                                                    \tag{SL5}
$$
for a fixed large $K_1$. This already holds for $\delta\le(\log n)^{-2}$. Otherwise $s\le ((\log n)^2/n)^{2/3}$, so $s^\gamma\rho([1,3])/v=o(1)$ uniformly, since $v\ge\delta^{1/128}$. Suppose the set in (SL5) is nonempty. Use a ramp $P$ rising linearly from zero to one over the first $v$ of $U_0$, constant on either side, and $Q$ falling over the last $v$. Consider
$$
        g(x,y)=P(\min(x,y))Q(\max(x,y)).
$$
The correction will be $-c v g$ in scaled units, $c>0$ small and fixed. Denote by $D(w,g)$ the bilinear version of (L7) in these units, i.e. the sum of products of horizontal differences divided by the scaled lengths, over all nonincident gaps of each spectator. Let $T$ be the sum of the absolute horizontal differences of $g$ in the same list. Since the slopes are bounded by $1/v$, $D(g,g)\le T/v$.

For $x<y$ the slope of $U_*$ in $x$ is bounded below by a positive constant on the enlarged compact. For $x>y$ it is bounded above by a strictly negative one, since $A(t)/2-tA'(t)$ starts from zero and has derivative $H_0<0$ by [the profile calculation](profile.md). Thus $D(U_*,g)\ge c_0T$ by the signs of the ramp slopes. Every spectator in (SL5) contributes two to $T$, since the two omitted incident gaps remain on its plateau. All nonzero differences of $g$ have their endpoints in $U$, since the left end is a site and the right overshoot is at most $m$. In particular no gap arriving from outside $U$ is used. For each such spectator
$$
       |D(u-U_*,g)|\quad\text{restricted to that spectator}
                      \ \le K s^\gamma/v .
$$
Indeed summation by parts uses the total variation of the sampled slopes, set to zero on the two omitted gaps, at most $K/v$. The slopes are interval averages of a piecewise constant function with boundedly many pieces. The trace loss of the correction is at most $Kcv/\delta$, since the total assigned length is bounded. Its net gain is therefore at least
$$
    cv\left((2c_0-c)T-K/\delta
             -K s^\gamma \rho([1,3])/(v\delta)\right).
$$
If (SL5) fails for large $K_1$, this is at least a positive constant times $v/\delta$. It exceeds the bounded loss in (SL3) by choosing $\delta_0$ small. In this case (SL2) follows with this correction alone. Hence assume (SL5).

## 3. Baseline on an arbitrary occupied interval

Equations (L10)–(L11) in [matching §2](matching.md), before replacing the domain of integration by the whole shell, give the following baseline on $U$,
$$
 \sum_{I}\left(\frac{\delta z_I^3}{3}-z_I\int_I\lambda\right)
       +\frac12\int_U\left(d_*'^2+q_*^2\right)dx+O(v).           \tag{SL6}
$$
In detail, the trapezoidal error in (L10) is $O(m^2/\delta)$ and the mixed term costs $O(\sqrt{K_0}\max_I(\int_I\lambda)^{1/2})$. The latter is $O(\sqrt{m}\log(2/m))$ by (L2). In (L11) the $L^2$ cost of replacing derivatives on the gaps by the corresponding traces is also $O(\sqrt{m}\log(2/m))$. Their norms are bounded, so the error after squaring has the same order. Finally use (SL4). These estimates use disjointness with no condition on count.

Choose a smooth nonnegative $q\le q_*$ supported at distance at least $5v$ inside $U_0$ and equal to $q_*$ at distance at least $7v$, with $|q^{(j)}|\le K_j v^{-j}$ for $j=1,2$. Use zero when $U_0$ is too short to have a point at distance $7v$. Put $q_I=q((l+r)/2)$. In (SL6) we can replace $\int_I\lambda$ by $h q_I$ with total cost $O(\sqrt v)$. Indeed $\sum z_I^2 h=J_s\le K_0$ and the $L^2(U)$ error of the piecewise constants is $O(s^\gamma+\sqrt v+m/v)$ by (SL4), the edge strips and the overshoot bound.

## 4. Recovering a supporting line for every gap length

Use the short correction of (L12),
$$
      w(x,y)=-\beta\delta
         \left(q((x+y)/2)-|x-y|/\delta\right)_+^2 ,
          \qquad\beta=3/8,\qquad D_I=(q_I-z_I)_+ .
$$
Here and below the corrections are in scaled units, adding $\sqrt{s}\,w$ to the physical test before dividing by $n$. All active spectators are at distance at least $3v$ inside $U_0$. We claim the gain including the change in (L7) is at least
$$
                          \frac38\delta\sum_I D_I^3-O(\sqrt v).
                                                              \tag{SL7}
$$

The trace change is exactly $-2\beta\delta\sum z_I D_I^2$. By the square estimate of (L13),
$$
                D(w,w)\le\frac83\beta^2\delta\sum_I D_I^3+O(\delta/v).
$$
Indeed on the support of the derivative $|x-y|\le K\delta$ the derivative magnitude is $2\beta(q(y)-|x-y|/\delta)_++O(\delta/v)$. The substitution of $q_I$ for $q(y)$ at an adjacent gap costs $O(\delta/v)$ in the argument whenever a term is nonzero. The integrated error per spectator is $O(\delta^2/v)$ and (SL5) bounds their number by $K_1/\delta$.

In the cross cost $2D(u,w)$ we can replace the slopes of $u$ on either side of $y_j$ by the fixed one-sided slopes of $U_*$ at that spectator, at total cost $O(\sqrt v)$. Here are details in two ranges.

* For $\delta>(\log n)^{-2}$ replace $u$ by $U_*$ by summation by parts as in §2. The horizontal slopes of $w$ have bounded variation uniformly in the spectator, since they are bounded with a possible jump at $y_j$ and piecewise derivative bounded by $K/\delta$ on support of length $O(\delta)$. Equivalently differentiate the positive part once and use its Lipschitz bound on each side. The total error is $O(s^\gamma/\delta)=O(v)$, using $s\le ((\log n)^2/n)^{2/3}$ and $v\ge\delta^{1/128}$. Replace the slopes of $U_*$ by their traces with error $O(m+\delta)$ in total, since they are Lipschitz up to the diagonal on each side, all sampled intervals lie within $m+K\delta$ of the site and the total variation of $w$ per spectator is $O(\delta)$.
* For $\delta\le(\log n)^{-2}$, (L1) gives $\rho(I)\le K(\sqrt{|I|}+\delta^{1/16})$ on the enlarged compact. Use the proof of (L4) in [sampling §2](sampling.md) with dyadic terminal averaging radius $L\in[v^3,2v^3]$ and test $P$ the corresponding fixed trace of $U_*$. The resulting error for the weighted mean in (L4) is at most
$$
 K\left(v^{3/4}\log(2/v)
           +\delta^{1/32}\log^2(2/\delta)+s^\gamma/v^{3/2}+v^3\right).
$$
Indeed the dyadic sum and first vertical replacement in (L4) give the first two terms. At the final radius, (SL4) and (K5) give $L^2$ error $O(s^\gamma)$ for the trace, hence error $O(s^\gamma/v^{3/2})$ for each mean. The reference trace varies by $O(v^3)$ on the averaging interval. This choice of final scale is valid since $m=O(v^{85})$, and the displayed bound is $O(\sqrt v)$. Apply this bound to the two mean errors in the proof of (L14). The multiplier is bounded, and the one possible last interval of length $b$ overhanging a width $K\delta$ has multiplier at most $K'\min(1,\delta/b)$, so the weighted mean estimates suffice as there.

After this replacement the slope sum telescopes. A gap contributes
$2\beta\delta D_I^2(a^*_{+}(l)-a^*_{-}(r))$ to the cross cost before subtraction, where the stars denote the fixed reference traces. By their smoothness the difference is $-q_*((l+r)/2)+O(h)\le-q_I+O(h)$. Thus the gain is bounded below by
$$
    \delta\sum_I \left(2\beta(q_I-z_I)D_I^2-\frac83\beta^2 D_I^3\right)
                      -O(\sqrt v),
$$
as claimed.

## 5. Canceling the empirical term

Using (SL7) and (L15) in (SL6) now gives the lower contribution
$$
     \frac12\int_U(d_*'^2+q_*^2)\,dx
       -\int_U q^2\,dx+\frac{\delta}3\sum_I q_I^3-O(\sqrt v).  \tag{SL8}
$$
The midpoint quadrature of $q^2$ costs $O(m/v)$. The last sum in (SL8) cannot simply be replaced by its limit on the smallest scales.

Fix an even smooth function $\eta$ supported in $(-1,1)$ with $\eta(0)=1$. Add the broader correction
$$
      g(x,y)=\frac{\delta}{6} q(x)q(y)
       \frac{\theta(x)+\theta(y)}2\eta((x-y)/v),
       \qquad \theta=q/q_* .
$$
The trace gain is $\frac13\int_U q^2+O(v+m/v)$ by the Lipschitz estimate and the fact that $\theta=1$ wherever $q$ is nonzero outside the two taper strips. The square cost is $O(\delta/v)$ because each row derivative has size $O(\delta/v)$ on length $O(v)$, with at most $K_1/\delta$ active spectators. The cross cost with $w$ is $O(\sqrt{\delta/v})$ by Cauchy–Schwarz and the bounded square cost in §4.

For the cross cost with $u$ we have
$$
           2D(u,g)=\frac{\delta}3\sum_I q_I^3+O(v).             \tag{SL9}
$$
Indeed each row derivative of $g$ has total variation at most $K\delta/v$ by differentiating twice, so the replacement by $U_*$ costs $O(s^\gamma/v)$ in total by summation by parts. The omitted gaps add at most $O(m/v)$ in total when reinstated for $U_*$ by the derivative bounds on the two functions. Over the whole row the sum of products of slopes times gap lengths differs from $\int (U_*)_x g_x$ by $O(m\delta)$, using the uniformly Lipschitz reference slopes separately on each side of the site and the $O(\delta)$ variation of $g$. Integration by parts gives
$$
       \int (U_*)_x(x,y_j)g_x(x,y_j)\,dx
           =q_*(y_j)g(y_j,y_j)+O(\delta v),
$$
because the jump is $q_*$ and the two regular second derivatives are bounded. The contribution after doubling is $\delta q(y_j)^3/3$ per node by the choice of $\theta$. Replacing node by midpoint cubes costs $O(m/v)$ in total by (SL5), since only nodes and adjacent midpoints in its interior can occur.

Combining (SL8) and (SL9) with the trace gain leaves at least
$$
    \frac12\int_U(d_*'^2+q_*^2)\,dx
         -\frac23\int_U q^2\,dx-O(\sqrt v)
        \ge k_*\int_U\frac{dx}{x}-O(\sqrt v).
$$
The inequality uses $0\le q\le q_*$. Since $U\subset[1,2+m]$ and $k_*<0$, the right side is at least $k_*\log 2-O(\sqrt v)$. This proves (SL2) with $\alpha=1/256$ and finishes the proof of (SL1).

## 6. A local form with selected shells left unchanged

Continue with distinct occupations and $F-F_n\le n^{-2}\log n$, or any fixed multiple of this accuracy. For each retained shell of §1 let $B_s$ denote its assigned baseline (L6), $I_s=k_*\log 2$ and $J_s$ the scaled sum of cubes in §1. Group all remaining gaps, including those starting at either reservoir in the reflected convention, into a single exterior group with baseline $B_{\rm out}$ and $J_{\rm out}=n^2\sum |I|^3$ over that group.

For any collection $\mathcal X$ of exceptional retained shells the preceding construction gives gains $G_s$ from symmetric array corrections supported at pairs strictly inside the respective open shells, with $G_s=0$ on $\mathcal X$. We have
$$
 \begin{aligned}
 P_n-\sum_s I_s
 &\ge B_{\rm out}+\sum_s(B_s+G_s-I_s)\\
 &\ge c\left(J_{\rm out}+\sum_{s\in\mathcal X}J_s\right)
                                 -K(1+|\mathcal X|).
 \end{aligned}                                                 \tag{SL10}
$$
Sums run over both ends. In fact (SL3) is at least $J_s/6-K$ and applies on every exception. On the other retained shells use (SL2) with the summable errors. We may choose zero gain whenever the constructed gain is negative. The exterior bound is $B_{\rm out}\ge J_{\rm out}/6-K$, since in §1 we can reserve half the cubic even on a gap crossing the smallest scale before completing the square with the other half. For the gaps entirely at smaller distances only the trace term was charged there. No correction is used on the exterior. In addition every nonzero horizontal difference of a correction uses both endpoints within its assigned gap union, by construction in §§2–5. This union starts at or above the shell's smaller radius in the oriented coordinates.

The sum of targets is $(4/3)k_*\log n+O(1)$. By (SL1) the left side in (SL10) is therefore at most $K+n^2(F-F_n)/2$. Taking at most one exception to include any chosen gap in the right side yields
$$
          \max_i h_i\le K n^{-2/3}(1+n^2(F-F_n))^{1/3}.         \tag{SL11}
$$
Here $h_i$ denotes the original unscaled gap. For higher excess noise (SL11) follows directly from [(F21)](networks.md) and its consequence $\sum_i h_i^3\le K(F-F_n+n^{-2}\log(2n))$. Both the noise and each sorted gap pass to the perturbation limit of Zhang and Cui §3, and the comparing chain has no higher noise. Hence (SL11) holds for all admissible networks.
