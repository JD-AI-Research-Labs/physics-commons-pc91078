# Local noise error without a logarithmic loss

Use the notation of [networks](networks.md). Define
$$
      \Lambda=1+n^2(F-F_n),\qquad \epsilon_0=\Lambda/n .
$$
For any admissible network let $h_i$ be the gaps of the sorted occupation levels including both reservoirs. Let $\nu$ be the empirical probability of the $n$ site levels, including multiplicities. We show
$$
 \begin{aligned}
 \max h_i&\le K n^{-2/3}\Lambda^{1/3},\\
 \nu([0,t])&\le K(t^{3/2}+\epsilon_0)\qquad(0\le t\le1),\\
 |D_\nu(f,g)-T_h(g)|&\le K_{b,B}\sqrt{\epsilon_0}\,D_\nu(g,g)^{1/2}
 \end{aligned}                                                    \tag{N1}
$$
where the last line is for every smooth symmetric $g$ supported in $[br,Br]^2$, $0<b<B$ fixed and $0<Br\le1/8$. The estimates hold upon reflection. Here $D_\nu(f,g)=\iint f_x g_x\,dx\,d\nu$ and $T_h(g)=\sum_i h_i g(x_{i-1},x_i)$. Thus the local bounds depend on the excess above the infimum and the contribution of **one** site, $1/n$.

For $\Lambda\ge\log(2n)$ these estimates already follow from (F18)–(F22), $M\le K\epsilon/n$ and [(R2)](reservoir.md), since $\epsilon\le2\epsilon_0$. We work first with a chain with distinct interior levels in the remaining range. All constants may be enlarged for bounded $n$ by the original bounds.

## 1. Spending the error on a fixed set of shells

Use the gap baselines $B_I$ of [(L6)](matching.md) and the near-end dyadic shells retained in [the sharp lower bound](sharp-lower.md). Write $P_n=n(n(F-1/3)/2-C)$ and $k_*=\ell^2(A(1)^2/8-1/6)$. The sharp expansion for the infimum gives
$$
           P_n=\frac43 k_*\log n+O(\Lambda).
$$
For any chosen set of $m$ retained shells, omit the corrections in these shells and keep all the other shell improvements. Denote by $J_{\rm omit}$ the sum of $n^2 h_i^3$ over the gaps assigned to the chosen shells **and** over gaps outside all retained assignments. Then
$$
 P_n\ \ge\ \sum_I B_I+\sum_{\rm kept}\mathrm{gain}
          \ \ge\ \frac43 k_*\log n+c J_{\rm omit}-K(1+m).         \tag{N2}
$$
Indeed on every kept shell the summable error bound applies. On an omitted one use $J_s/3-K\sqrt{J_s}\ge J_s/6-K'$ from the baseline estimate. The boundedly many central groups allow the same bound. Within distance $O(n^{-2/3})$ of an end the total negative trace error for gaps entirely there is $O(1)$ by the half-Hölder bound. The one crossing gap can retain half its cubic after paying its own trace error by completing a square. Thus the same inequality holds for the sum outside retained assignments. The number of retained shells is $(4/3)\log n/\log 2+O(1)$ across both sides. These estimates also work with the gains taken within any fixed total error of the local suprema.

Taking a single omitted shell, or none, bounds each $n^2 h_i^3$ by $K\Lambda$, proving the first assertion. In addition, after omitting any bounded number of shells there is at most $O(\Lambda)$ difference between $P_n$ and the middle lower bound in (N2).

## 2. A local perturbation

Omit the bounded number of shells meeting $[br,Br]$, including any shells touching it at an endpoint. Start with $f+\theta g$ for real $\theta$ in place of $f$ in the unscaled array of [matching §1](matching.md), still dividing by $n$. Keep the other improvements. Their gains are unchanged, since the nonzero spectator columns of these corrections and of $g$ are disjoint. Also omit the assigned shells of any crossing gaps that have one endpoint in the interval but are assigned outside. There are at most two such gaps, so still $m=O_{b,B}(1)$.

When using (L7) to bound the subtracted energy from above we can discard all the positive incident integrals from (L6) in omitted or unassigned groups. Indeed their lower estimate in (N2) used only the cubic and trace terms. This loses none of that estimate. In particular every column with $y\in[br,Br]$ may use its entire row energy for $f+\theta g$, as both incident gaps are in these groups. In every kept group the incident terms remain unchanged.

Hence (N2) and the expansion of the unrestricted row energies in the affected columns give
$$
    2n\theta(T_h(g)-D_\nu(f,g))-n\theta^2D_\nu(g,g)
                                          \le K_{b,B}\Lambda .
$$
Indeed at $\theta=0$ we used the upper bound $C$ on each row, and for general $\theta$ we add its exact linear and quadratic changes before applying the same row bound. Optimizing over $\theta$ proves the last assertion of (N1), including zero test energy.

## 3. The mass next to the reservoir

Let $0<2t<1$ and put $a=2t$. Take $v$ given by linearly interpolating $f$ in each variable on $[0,a]$ as in [reservoir §1](reservoir.md). Thus its energy in a row at $y\le t$ is at most $C/4$, while the other rows cost at most $C$. Write $H=\max h_i$ and put $b_0=4(a+H+n^{-2/3})$. If $b_0$ is bounded below by a fixed small positive constant, then the claim follows from $\nu([0,t])\le1$ and the bound on $H$. We may take $b_0$ small.

Omit the corrections in all retained left shells starting below $b_0$. Their number is
$$
      O(1+\log_+(b_0 n^{2/3}))=O(1+n b_0^{3/2}).
$$
Every remaining correction has both indices at levels greater than or equal to $b_0$. An adjacent gap involving a nonzero corrected entry has both its horizontal endpoints above $a$, by the bound on $H$. Thus the differences of $v$ used in calculating these gains agree with those of $f$. In the kept baselines both endpoints of each assigned gap are also above $a$, so their incident integrals are unchanged. As in §2, the other groups need no incident terms.

The trace change concerns only gaps starting below $a$. Their combined length is at most $a+H$, and both kernel values have magnitude at most $\sqrt{Ca}$ by the row bounds and symmetry. Thus the loss in $2n T_h$ is at most $K n b_0^{3/2}$. The row improvement, on the other hand, is at least $(3C/4)n\nu([0,t])$. With the same baseline estimates as in (N2) this gives
$$
     P_n\ge \frac43 k_*\log n+\frac{3C}{4}n\nu([0,t])
                                    -K(1+n b_0^{3/2}).
$$
Since $n b_0^{3/2}\le K(1+n t^{3/2}+\sqrt\Lambda)$, this proves the second estimate of (N1), also at zero by a decreasing limit.

## 4. General networks and sharp scale

For distinct levels use the chain of the same means with no larger $F$, as in [networks §2](networks.md). For coincident or terminal values take the perturbation limit at fixed $n$. The maximum gap is continuous in the sorted means, and for the counts first use $t+\eta$ and then let $\eta$ decrease to zero. The test trace and squared test energy are continuous. So is $D_\nu(f,g)$, by integration by parts onto $g_{xx}$ and continuity of $f$. Thus the estimates hold as stated.

By (N1) the proof of [the quantitative counting bound](site-rate.md) works with $\epsilon_0$ throughout. In particular
$$
 \sup_{0\le z\le T}\left|
 \frac{\nu([0,rz])}{r^{3/2}}-\frac{2z^{3/2}}{3\ell}\right|
     \longrightarrow0
 \quad\text{if}\quad r\to0,\quad
          \frac{n(F-F_n)+1/n}{r^{3/2}}\to0 .                    \tag{N3}
$$
This allows every $r\gg n^{-2/3}$ when $F-F_n=O(n^{-2})$. The scale cannot in general include $r=c n^{-2/3}$ even at arbitrarily small positive excess, since the predicted number at $z=1$ is $2c^{3/2}/(3\ell)$, which can be chosen nonintegral. Such networks exist at every $n$ by the definition of the infimum. For divergent excess in units of $n^{-2}$, the construction in [reservoir §3](reservoir.md) shows why the other term is needed. With the sharp expansion it works for **every** $k\to\infty$ with $k=o(n)$. Indeed the change of the logarithmic correction between $n$ and $n-k$ is $O(k\log n/n^3)$, while both remainders and the quantile suboptimality are $O(n^{-2})$. Hence $F-F_n\sim 2Ck/n^2$ for the augmented networks and the discrepancy persists at a suitably small constant times $(k/n)^{2/3}$.
