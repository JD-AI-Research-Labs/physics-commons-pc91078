# Summing the gap estimates down to the last site

Take $n\ge2$ and use $\Lambda=1+n^2(F-F_n)$ and the sorted mean occupations $x_i$, including $x_0=0$ and $x_{n+1}=1$, as in [the local estimates](local.md). Set
$$
 h_i=x_i-x_{i-1},\quad a_i=n h_i,\quad
 d_i=\min(x_{i-1},1-x_i),\quad b_i=\frac{\ell}{\sqrt{d_i\vee t_n}},
 \quad t_n=(n+1)^{-2/3},\quad \ell=\sqrt{C/E}.
$$
Here $d_i$ is the distance of the gap to the nearer end. In this file $a_i,b_i$ are gap data. Write $H_n(x)=a_i$ on each open gap. We prove
$$
 \int_{t_n}^{1-t_n}(H_n-\lambda)^2\,dx
 +\int_{[0,1]\setminus[t_n,1-t_n]}H_n^2\,dx\le K\Lambda ,
 \qquad \lambda=1/p .                                         \tag{G8}
$$
In addition, including repeated occupations,
$$
 \frac1n\sum_{i=1}^{n+1}(a_i+b_i)(a_i-b_i)^2\le K\Lambda ,
 \qquad
 n^2\sum_{i=1}^{n+1}h_i^3=\frac43\ell^2\log n+O(\Lambda).
                                                                  \tag{G9}
$$
The first sum in (G9) also bounds $n^{-1}\sum |a_i-b_i|^3$. Its $b_i$ term detects sites with very short or zero gaps.

It suffices first to work on chains with distinct interior levels. We treat $\Lambda\le\log(2n)$ in §§1–3, then remove both restrictions. All constants are uniform in the network.

## 1. The error integrated over the occupation interval

Use the assignment, fixed cutoffs and notation of [the sharp lower bound](sharp-lower.md). For each shell on either side distances are measured from that side in the orientation with small coordinate on the left. Write
$$
             d_0(x)=\min(x,1-x),\qquad
             Q_n(x)=\ell/\sqrt{d_0(x)\vee t_n}.
$$
For each retained shell with $J_s\le K_0$ use scaled coordinates $y=x/s$ after orientation, $U$ its assigned union, $\delta=1/(ns^{3/2})$, $z_I=|I|/\delta$ for a scaled gap $I$, and $q_*(y)=\ell/\sqrt y$. Its unscaled union lies in $[t_n,1/2]$ in this orientation since $s\ge(n\delta_0)^{-2/3}$, $s\le s_0$ and $U\subset[1,2+m]$ with $m=K_0^{1/3}\delta^{2/3}$. Thus the squared error against $Q_n$ on this union equals
$$
                   D_s=\sum_I\int_I(z_I-q_*(y))^2\,dy .
$$
No part of a gap needs to be clipped at a shell boundary. In particular a gap overhanging a boundary is charged only where assigned.

The [strengthened shell bound (G4)](gap-test.md) and [(SL3)](sharp-lower.md) imply
$$
 J_{\rm out}+\sum_{\rm large}J_s
      +\sum_{\rm small}\left(D_s+\delta\sum_I |z_I-q_I|^3\right)
          \le K\Lambda .                                      \tag{G10}
$$
Here large and small denote retained shells above and at or below $K_0$ respectively, $q_I$ is the value of the tapered $q$ at the midpoint as in [sharp-lower §3](sharp-lower.md), with $q_I=0$ on excessive-count shells as in (G4), and $J_{\rm out}$ counts all unassigned gaps with the factor $n^2$ on the cubes. Indeed the errors on the small shells are summable. On the large shells (SL3) exceeds the target by at least $c J_s$ on increasing $K_0$ if needed. The exterior costs retain $J_{\rm out}/6-O(1)$ as in (SL10). The target sum differs from $P_n$ by $O(\Lambda)$ by (SL1). Empty small shells have zero sums.

On a large shell $d_0(x)\ge s$ throughout every assigned gap by the nearer-end rule, even if it crosses the center. The union length is at most $s+\max_{i\text{ assigned}} h_i$. The integral of $Q_n^2$ there is consequently at most
$K(1+J_s^{1/3}\delta^{2/3})\le K' J_s$.
For unassigned gaps near the center, $d_0$ stays bounded below by a fixed positive number. Near each endpoint their combined length is at most $O(n^{-2/3})+\max_{i\text{ unassigned}} h_i$ because only a single gap can cross the first retained scale on each side. Using $Q_n^2\le K n^{2/3}$ gives $O(1+J_{\rm out}^{1/3})$ for this integral there. On any collection of gaps the integral of $H_n^2$ is exactly $n^2$ times the sum of their cubes. Hence
$$
                  \int_0^1 (H_n-Q_n)^2\,dx\le K\Lambda .
$$
By [(Pow8)](rates.md) the integral of $(\lambda-Q_n)^2$ over $[t_n,1-t_n]$ is bounded independently of $n$ by summing dyadic powers and using reflection. Also the squared norm of $Q_n$ on the remaining two intervals is bounded. This proves (G8).

## 2. Paying for all sites, including the taper strips

Let $r$ be small and write $\delta_r=1/(nr^{3/2})$. From (N1) the proof of [(Pow12)](site-rate.md) applies with $\tau_r=\Lambda\delta_r$ and $\epsilon_0=\Lambda/n$, as in [local §4](local.md). This substitution uses only the maximum gap, the local residual on the fixed enlargement and the endpoint mass bound. In particular on either side and on any fixed compact interval inside $(0,\infty)$, the scaled counting measure $\rho_r=\delta_r\sum_{j=1}^n\delta_{x_j/r}$ in oriented coordinates obeys
$$
 \begin{split}
 \rho_r([0,3])&\le K(1+\Lambda\delta_r),\\
 \left|\rho_r(I)-\int_I\sqrt y\,dy/\ell\right|
   &\le K\left(r^\gamma+
       \sqrt{\Lambda\delta_r\log(e/(\Lambda\delta_r))}\right)
                 \qquad(\Lambda\delta_r\le c_0).
 \end{split}                                                    \tag{G11}
$$
Use intervals $I\subset[1,3]$ here and any endpoint convention, including singletons. Constants $c_0,\gamma$ are positive and can be decreased. For a side reflected at one replace $x_j$ by $1-x_j$ before rescaling.

On retained scales with $\Lambda\delta>c_0$ the first bound of (G11) sums to $O(\Lambda)$ since the $\delta$ decrease geometrically away from the endpoint and are bounded above. On the other retained scales the errors in the second bound sum to $O(1)$ by geometric summation in the two directions. For clarity, the second bound is only needed for $s\le s_1$ with $s_1>0$ arbitrarily small and fixed. Any larger retained shells are bounded in number, and the first line suffices at total cost $O(\Lambda)$. Take $K_1$ in (SL5) larger than $1+\int_1^3\sqrt y\,dy/\ell$ at the outset. By the second line of (G11), after fixing all constants of the lower bound we may take $s_1,c_0$ sufficiently small that (SL5) automatically holds for $s\le s_1$, $\Lambda\delta\le c_0$.

For small shells, write $l$ for the scaled left endpoint of each gap. In the orientation of that shell $b_i=q_*(l)/\sqrt s$. We claim
$$
                \sum_{\rm small}\delta\sum_I
                       |q_I-q_*(l)|^3 \le K\Lambda.             \tag{G12}
$$
For small shells satisfying (SL5), outside the two strips of width $8v$ at the ends of $U_0=U\cap[1,2]$, the difference is at most $K m$ since $m=o(v)$ as the cutoffs decrease, and $q=q_*$ there at each midpoint. Inside the strips use the boundedness of both functions. All assigned starts belong to $[1,2)$, even for an overhanging last gap. For shells with $s\le s_1$, $\Lambda\delta\le c_0$ use (G11) to bound the combined cost by a constant times $m^3+v$ plus the error in that formula. This works also when a whole short $U_0$ fits inside the strips and when their locations depend on the sites. The sum is bounded since $v=(s^\gamma+\delta)^{1/128}$ from [sharp-lower §2](sharp-lower.md) is summable. The remaining shells cost $O(\Lambda)$ as just noted. This proves (G12).

Together with (G10) this gives
$$
             \frac1n\sum_{\rm small\ gaps}|a_i-b_i|^3\le K\Lambda ,
$$
where small gaps here means all gaps assigned to small shells. Also the sum of $\delta\sum_I z_I(z_I-q_*(l))^2$ is at most twice the sum of $D_s$ plus $O(1)$, by the Lipschitz bound on $q_*$ and $\sum_I\delta z_I=|U|$ on each shell, with error $O(m^2)$ per shell. This controls the sum with weight $a_i/n$. Since $b_i\le a_i+|a_i-b_i|$, both weights in (G9) are covered.

For the other gaps it is enough to sum $(a_i^3+b_i^3)/n$. The first part is bounded by (G10). On large shells the second costs $O(1+\Lambda\delta)$ per shell by (G11). There are $O(\Lambda)$ such shells by (G10), so this suffices. For unassigned gaps at the center $b_i=O(1)$. For the rest, (N1) gives at most $O(\Lambda)$ site levels within a fixed multiple of $n^{-2/3}$ from either end. Their individual $b_i^3/n$ are bounded, as are the two reservoir contributions. This proves the first assertion of (G9).

## 3. The cubic sum

We evaluate two mixed moments by different arguments. First
$$
 \frac1n\sum_i b_i^3=\frac43\ell^2\log n+O(\Lambda).
$$
Indeed, apart from a bounded number of terms one can count one contribution per site at its distance from the nearer endpoint. Each site strictly left of the center supplies its right gap and each site strictly right of the center supplies its left gap, except possibly at the single crossing of the center. A site at the center and the two reservoir endpoints affect only boundedly many terms. Each such term costs $O(1)$ because of the cutoff. On every retained shell at either end, after this endpoint adjustment, the site contribution is
$\ell^3\int_{[1,2)}y^{-3/2}\rho_s(dy)$.
Replacing this by $\ell^2\log 2$ costs $O(\Lambda)$ in total by (G11), using integration by parts on the ranges where the second inequality applies and the first on the others. The exterior terms cost $O(\Lambda)$ by the endpoint and center bounds in §2. Use the shell count from [sharp-lower §1](sharp-lower.md).

Second,
$$
  \frac1n\sum_i a_i b_i^2
       =\int_0^1 Q_n(x)^2\,dx+O(\Lambda)
       =\frac43\ell^2\log n+O(\Lambda).
$$
On a small shell the quadrature using $q_*^2(l)$ costs $O(m)$ by its Lipschitz bound and bounded scaled union length, and these errors are summable. On the other gaps the desired integral was bounded in §1, and $a_i b_i^2\le a_i^3+ b_i^3$. Thus the second estimate follows, including the two cutoffs in the integral. The identity
$$
     a_i^3=3a_i b_i^2-2b_i^3+(a_i+2b_i)(a_i-b_i)^2
$$
and the first assertion of (G9) now give its second assertion.

## 4. Generality

For $\Lambda\ge\log(2n)$ we have $n^2\sum h_i^3\le K\Lambda$ by [networks §2](networks.md). The bound on $b_i^3/n$ summed over sites is also $O(\Lambda)$ by the first inequality of (G11) summed over all retained scales and the same exterior bounds. The squared integral of $\lambda$ on $[t_n,1-t_n]$ is $O(\log(2n))$ by (Q1). Thus all conclusions hold in this range as well, increasing constants for bounded $n$.

Finally use the comparison and perturbation in [spacing §2](spacing.md). At fixed $n$, $H_n$ is continuous in the sorted means in $L^2$, and the positive cutoff $t_n$ makes each $b_i$ continuous. All estimates therefore apply to arbitrary networks including ties and reservoir-level sites.
