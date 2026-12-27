# A power rate at the reservoirs

In the original continuum design there are constants $\gamma>0$ and $K<\infty$ such that
$$
 \int_0^1\left|r^{-1/2}p(rt)-\frac{\sqrt t}{\ell}\right|dt
                  \le K r^\gamma ,\qquad \ell=\sqrt{C/E}.       \tag{Pow1}
$$
In particular $\mu([0,r])=2r^{3/2}/(3\ell)+O(r^{3/2+\gamma})$. The same holds by reflection at the other reservoir. We obtain existence of an exponent, without optimizing it.

The argument uses the squared errors of [rigidity §§1–3](rigidity.md) directly on the original solution. Weighting individual scales produces terms linear in the deviations from the power profile. We cancel them with a perturbation of [the profile identity](profile.md) at small Fourier frequencies in the logarithmic variable. The row energies in [transport (1)](transport.md) fix the one remaining amplitude. A Gaussian test gives exponentially small errors on the log scale.

## 1. Errors and a weight

Use the notation of [rigidity](rigidity.md) with $y=e^s$, $x=ty$ and the original $u=f$. Work at $s<a$ for fixed $a\le -3$ sufficiently negative that all the small-scale bounds below hold on the indicated enlarged strips. The strip bounds there, including (21), hold uniformly on this half-line. In fact (9), (10) and (13) give the same unit-strip estimates for $L^{-2}$ and every finite positive power of $L$, by dilation, and the proof of (21) uses only a fixed enlargement away from the far endpoint. We will also use
$$
 V=F_t,\qquad W=F/2+F_s-tF_t=\sqrt y\,u_y(ty,y),\qquad
 W_0=A/2-tA'.
$$
In this file $V$ always denotes this first derivative. Write $\delta$ for subtraction of the power profile, thus $\delta F=F-\ell A$, $\delta L=L-\ell$, $\delta V=V-\ell A'$ and $\delta W=W-\ell W_0$. Likewise subtract $\ell$ times the profile derivatives $B_0,G_0,H_0$. Extend all differences by zero for $s\ge a$.

With $J_*$ the four squares of [rigidity §3](rigidity.md), put
$$
 \tau(s)=\int_0^1 t^{1/16}J_*(s,t)\,dt,\qquad
 Z=B+\sqrt t G-\sqrt t G_0(L_x-L_y).
$$
For $s<a$ the square completion there gives
$$
   2 t^{1/4} h |Z|\le J_*,\qquad
          |R Z|\le \rho\,t^{1/16}J_*,\qquad \rho=1/\sqrt3<1,   \tag{Pow2}
$$
with $R=(t-1)G_0$, $h=-H_0$. Indeed in the proof of (P2), after division by $t^{1/16}$ the remaining power of $t$ is still at least $1/2$.

Let $N\to\infty$ and set $z=s+N$, $g_N(s)=\exp(-z^2/(2N))$. Take a fixed small $\eta>0$, at most $1/100$. Define $\omega_N=g_N$ on $|z|\le\eta N$ and continue its logarithm linearly with the tangent slopes beyond. Thus $|(\log\omega_N)'|\le\eta$ and $\omega_N\ge g_N$. Write
$$
                 M_N=\int_{s<a}\omega_N(s)\tau(s)\,ds.
$$
Errors $O_\eta(e^{-c_\eta N})$ below may have different positive constants at different occurrences. Constants multiplying $\eta M_N$ will always be independent of $\eta$.

For a real test $\chi$ put $\chi_y=\chi(s)$, $\chi_x=\chi(s+\log t)$. Define a linear functional of the deviations by
$$
\begin{aligned}
 \mathcal L(\chi)={}&\int_{\mathbb R}
                         (\chi/4-\chi'')\delta D\,ds\\
 &-2\iint \left\{\sqrt t(\chi_x B_0\delta B+\chi_y G_0\delta G)
                  +(\chi_y+t\chi_x)H_0\delta H\right\}\\
 &+\iint\left\{(\sqrt t\chi_x B_0^2+\chi_y H_0^2)\delta L_y
                 +(\sqrt t\chi_y G_0^2+t\chi_x H_0^2)\delta L_x\right\}.
\end{aligned}                                                    \tag{Pow3}
$$
Double integrals in this display are over $\mathbb R\times(0,1)$, in $ds\,dt$. Then
$$
                 M_N\le\mathcal L(g_N)+O_\eta(e^{-c_\eta N}).  \tag{Pow4}
$$
Indeed use (20) for the finite solution with test $g_N$ cut smoothly to zero on $[a-1,a]$, discarding the nonnegative terms at $s\ge a$ on the first line of its right hand side. A cutoff at $-\infty$ is removed by strip bounds. Expand the four squares, keeping the weights $\chi_x$ on the $B$ square and the last $H$ square. With $\omega_N$ the weighted sum is at least $M_N$ since $\omega_N(s+\log t)\ge t^\eta\omega_N(s)$. Replacing these weights by the cut Gaussian costs only the stated error. On the other side the terms of the reference profile alone cancel in the full-line integral by (P4) and translation. Extending those terms to the full line, removing the cutoff and adding the missing $\delta L_x$ terms for $s\ge a$ also cost only the stated error.

Here and below the tail estimates used in such replacements follow from a simple summation. On each unit strip in $s<a$ and $2^{-j-1}<t<2^{-j}$ the absolute integrals of the unweighted squares and terms in (Pow3), with the test omitted, are $O(2^{-j})$ by (21), Cauchy–Schwarz and the profile bounds. The same holds for the terms using only the profile or $\delta L_x$ also on the rest of the line by the uniform unit-interval bounds. A strip in $s+\log t$ meets only a bounded number of strips in $s$ for fixed $j$. Thus the cost of a changed weight is bounded by a constant times the sum of its local suprema. For the tails beyond $\eta N$ these sums are exponentially small. For a term at $s\ge a-1$ with a weight centered at $s+\log t=-N$, either $j$ is of order $N$ or larger, or the weight is already in its exponential tail. This also handles the fixed cutoff derivatives.

## 2. Analytic perturbation of the profile identity

In the next calculation the formal test is $e^{\nu s}$ for complex $\nu$ near zero. We give its use on actual integrals in §3. After integration by parts in $s$ the derivative becomes $-\nu$. For a function $w$ of $t$ vanishing at zero write
$$
 \begin{aligned}
 G_\nu[w]&=G[w]+\nu^2 w+2\nu t w',&
 H_\nu[w]&=H[w]-\nu w',\\
 W_\nu[w]&=(1/2-\nu)w-tw',&
 l_\nu[w]&=2w'(1)-(1/2-\nu)w(1).
 \end{aligned}
$$
The last expression uses (19). Define
$$
 \begin{aligned}
 Z_\nu[w]&=w''+\sqrt t G_\nu[w]
                       -\sqrt t G_0(t^{-\nu}-1)l_\nu[w],\\
 S_\nu[w]&=\int_0^1 \left\{A'w'+t^\nu W_0 W_\nu[w]/t\right\}dt,\\
 P_\nu[w]&=(1/4-\nu^2)w(1)\\
 &\quad-2\int_0^1\left\{\sqrt t(t^\nu B_0 w''+G_0G_\nu[w])
                               +(1+t^{1+\nu})H_0 H_\nu[w]\right\}dt\\
 &\quad+l_\nu[w]\int_0^1
             \left\{\sqrt t(t^\nu B_0^2+t^{-\nu}G_0^2)
                                      +(1+t)H_0^2\right\}dt.
 \end{aligned}
$$
In particular $P_\nu$ is the expression in (Pow3) with the shifts in $L_x$ included. We claim an analytic identity
$$
 P_\nu[w]=\int_0^1 K_\nu(t)Z_\nu[w]\!(t)\,dt+b_\nu S_\nu[w],\qquad
         K_0=R,\quad b_0=0 ,                                    \tag{Pow5}
$$
where $K_\nu$ is analytic in the norm $\|K_\nu/\sqrt t\|_\infty$ and $b_\nu$ is analytic.

For a proof take the completion of the $W^{2,1}(0,1)$ functions with $w(0)=0$ in the norm
$$
         \|w\|_\infty+\|w'\|_1+\|\sqrt t\,w''\|_1 .
$$
The trace of $w'$ at one is bounded in this norm by the ordinary estimate on the last half. The maps $(Z_\nu,S_\nu)$ to $L^1(\sqrt t\,dt)\oplus\mathbb C$ and $P_\nu$ to $\mathbb C$ are analytic bounded operators on a disk about zero. This follows directly by the power bounds (P1), with $W_0=O(t)$ and at most logarithmic factors per differentiation. For instance $t^{1+\nu}w''$ is integrable with room in the exponent, and the factor $t^\nu W_0 w/t$ is bounded in integral by a constant times $\|w\|_\infty$.

At zero the pair $(Z_0,S_0)$ is invertible. To solve $Z_0[w]=f$ with zero values at both ends, divide by the leading coefficient $1+t^{5/2}$ and use the ordinary two-point Green kernel. Its modulus at $(t,r)$ is $\le K r$ and the integral of the modulus of its $t$-derivative is $\le K r$. In fact it is a bounded continuous factor in $r$ times the product of the solution vanishing at zero evaluated at $\min(t,r)$ and the solution vanishing at one evaluated at $\max(t,r)$. Their Wronskian does not vanish since $A(1)>0$. For $t<r$ the derivative is bounded on an interval of length $r$, and for $t>r$ it is $O(r)$. Hence the first two norm terms are controlled by $\|\sqrt t f\|_1$, and the equation controls the third. Add a multiple of $A$ to prescribe $S_0$, since $S_0[A]=E>0$. This bounded inverse on ordinary $L^1$ data extends by density in the weighted space, with the two inverse identities preserved. Inversion remains analytic near zero by the Neumann series. Composing $P_\nu$ with the inverse gives (Pow5) by $L^1$ duality. Equations (P3)–(P4) identify its coefficients at zero.

## 3. Testing on a long log interval

We explain the Fourier step, including the control of cutoff errors. Take a smooth real even cutoff $\beta(\xi)$ equal to one near zero and supported inside the analytic disk of §2 on the imaginary axis. For any of the analytic scalar or Banach-space coefficients $T_\nu$ used below write
$$
     [T]_N(s)=\sqrt{\frac{N}{2\pi}}\int_{\mathbb R}
         e^{-N\xi^2/2+i\xi(s+N)}\beta(\xi)T_{i\xi}\,d\xi .
$$
For a constant coefficient one this is the Gaussian $g_N$ up to an error $O(e^{-c N}(1+z^2)^{-1})$, also after up to two derivatives. Indeed the omitted frequencies are bounded away from zero and two integrations by parts give the indicated tail.

We will use
$$
 \begin{aligned}
 \|[T]_N(s)-g_N(s)T_0\|
 &\le K(\eta+N^{-1/2})\omega_N(s)
            +K_\eta e^{-c_\eta N}(1+z^2)^{-1}.                  \tag{Pow6}
 \end{aligned}
$$
Inside $|z|\le\eta N$, deform the integral on a fixed symmetric interval about zero where $\beta=1$ by the imaginary shift $iz/N$ in $\xi$. Take the interval and the upper bound on $\eta$ small enough to stay strictly inside the disk. The two vertical segments and the remaining real frequencies cost exponentially little, since the real parts on the segments are bounded away from zero and the shift is in the direction of decay. The shifted Gaussian has modulus $g_N(s)e^{-N\xi^2/2}$ in terms of the real coordinate $\xi$. Now use $\|T_\nu-T_0\|\le K|\nu|$. For $|z|\ge\eta N$ use a shift of size $\eta$ toward decay on the same interval. The shifted Gaussian factor is at most $\exp(-\eta |z|+N\eta^2/2)$. This gives exponential decay in $N$ there. For the polynomial tail as well, apply the same estimates after two integrations by parts in the real integral, at a loss polynomial in $N$ absorbed by decreasing $c_\eta$. These arguments apply to analytic coefficients in the stated norms by the norm-convergent power series or scalar duality. In particular we use (Pow6) for $K_\nu$ with the norm of §2. Measurable representatives if needed follow by taking the norm-converging power series on a smaller disk outside a single null set.

Define
$$
 \begin{aligned}
 \mathcal Z(s,t)&=\delta B+\sqrt t\,\delta G
                         -\sqrt t\,G_0(\delta L_x-\delta L_y),\\
 \mathcal A(s)&=\int_0^1\left\{ A'\delta V(s,t)
                       +W_0(t)\delta W(s-\log t,t)/t\right\}dt .
 \end{aligned}
$$
On $s<a$ we have $\mathcal Z=Z$. The shifted $\delta L_x$ may contribute for $s\ge a$. We claim
$$
  \mathcal L(g_N)=
       \iint [K]_N(s,t)\mathcal Z(s,t)\,dt\,ds
            +\int [b]_N(s)\mathcal A(s)\,ds
            +O_\eta(e^{-c_\eta N}).                            \tag{Pow7}
$$

To justify the formal substitution, first multiply each **individual unshifted** deviation by a smooth cutoff $\zeta$ supported on $[-m,a]$ and equal to one on $[-m+1,a-1]$, with fixed transition shapes. Apply (Pow5) to
$$
                 w(t)=\int e^{\nu s}\zeta(s)\delta F(s,t)\,ds,
                         \qquad \nu=i\xi .
$$
All $t$ derivatives and endpoint traces are legitimate by §1. Denote the same transform of a deviation by an overline. In (18)–(19), integration by parts gives
$$
 \begin{aligned}
 G_\nu[w]&=\overline{\delta G}-
  \int e^{\nu s}\big((2\nu\zeta'+\zeta'')\delta F+2t\zeta'\delta V\big)\,ds,\\
 H_\nu[w]&=\overline{\delta H}+\int e^{\nu s}\zeta'\delta V\,ds,\qquad
 W_\nu[w]=\overline{\delta W}+\int e^{\nu s}\zeta'\delta F\,ds,\\
 l_\nu[w]&=\overline{\delta L}-\int e^{\nu s}\zeta'\delta D\,ds .
 \end{aligned}
$$
Every shift $s+\log t$ before transformation multiplies the transform by $t^{-\nu}$, and $s-\log t$ gives $t^\nu$. This explains the powers in (Pow5), in particular the cancellation of the powers on the term containing $\chi_x\delta L_x$.

Integrate the identity with the Gaussian frequency weight including $\beta$ and $e^{i\xi N}$. The terms with $\zeta',\zeta''$ vanish at the left transition as $m\to\infty$ for fixed $N$, and cost exponentially little at the right transition by (Pow6). More explicitly their coefficients are analytic functions of $\nu$, bounded in the norms needed to pair with $\delta D,\delta F,\delta V$. This uses the sup norm on $t$ for the coefficient of $\delta V$, and at most $O(t^{-1/4})$ for that of $\delta F$ by decreasing the disk. These estimates follow from the displayed formulas, $W_0=O(t)$ and $\|K_\nu/\sqrt t\|_\infty\le K$. Thus (Pow6) applies to these products as well. Fubini with finite cutoffs follows from the same bounds and strip integrability. What remains on the left is (Pow3) with the cut deviations and test $[1]_N$, and the right consists of the two indicated integrals with those deviations.

At fixed $N$ the transformed weights decay faster than any power by integration by parts. The left transition can thus be removed by dominated convergence. Replacing the right cutoff by the convention of §1 costs exponentially little. For the terms involving $\delta L_x$ use the same summation as after (Pow4). For the shifted $\delta W$ note that $W_0/t$ is bounded, $|W|\le Kt$ for $t<1/2$ by (K3), and its unit-strip integral at larger $t$ is bounded by the row energy after shifting, or by [the section estimates](moments-rate.md). Thus the identical dyadic tail argument applies. Replacing $[1]_N$ by $g_N$ uses the estimate preceding (Pow6). This proves (Pow7).

## 4. Absorption

The row energy equality (1) at $y=e^s$ reads
$$
 \int_0^1\left(V(s,t)^2+\frac{W(s-\log t,t)^2}{t}\right)dt=C
$$
for almost every $s<a$, using the actual $W$ at $s-\log t<0$ and zero beyond the original domain. The corresponding equality for the profile holds by the choice of $\ell$. Thus
$$
 2\ell\mathcal A(s)=
   -\int_0^1\left(\delta V(s,t)^2+
                   \frac{\delta W(s-\log t,t)^2}{t}\right)dt
     +O(e^{2(s-a)})\qquad (s<a).
$$
Indeed the replacement on $s-\log t\ge a$ in the squared norm costs this much by (K3) for $s\le a-1$ and the row bounds for the remaining unit interval. The function $\mathcal A$ vanishes for $s\ge a$. By [the quadratic section estimate (M1)](moments-rate.md) with weight $\omega_N$ we have
$$
          \int \omega_N|\mathcal A|\,ds\le K(M_N+\omega_N(a)).
$$
The section bounds also give a uniform bound on $|\mathcal A|$ by Cauchy–Schwarz. Since $b_0=0$, (Pow6) now bounds the second term on the right of (Pow7) by
$K(\eta+N^{-1/2}) M_N+O_\eta(e^{-c_\eta N})$ in modulus.

The part at $s\ge a$ of the first integral there is exponentially small by (Pow6) and the uniform strip bounds for $\delta L$. On $s<a$, (Pow2) gives
$$
     \iint_{s<a}\omega_N(s)\sqrt t\,|Z(s,t)|\,dt\,ds\le K M_N ,
$$
since $h$ has a strictly positive minimum. Thus replacing $[K]_N$ by $g_N R$ costs at most $K(\eta+N^{-1/2})M_N+O_\eta(e^{-c_\eta N})$. The resulting integral is bounded by $\rho M_N$ in modulus by (Pow2). Consequently (Pow4) implies
$$
          M_N\le(\rho+K\eta+K N^{-1/2})M_N
                          +O_\eta(e^{-c_\eta N}).
$$
Choose $\eta>0$ small and then $N$ large to absorb. This proves $M_N=O(e^{-cN})$ for a fixed positive $c$.

In particular (M1) bounds the integral of $(L-\ell)^2/(1+L)$ over $[-N-1,-N]$ by $K e^{-cN}$. The uniform unit-interval bounds on $L^{-2},L^{-1}$ and Cauchy–Schwarz imply
$$
              \int_{-N-1}^{-N}|1/L-1/\ell|\,ds\le K e^{-cN/2}.
$$
Summing and using $s=\log(rt)$ proves (Pow1), with a possibly decreased exponent. Reflection of the design gives the estimate at the other reservoir.

## 5. Integrability of the shell errors

With $\gamma>0$ possibly decreased, one also has
$$
 \left\|\sqrt r\,\lambda(rt)-\frac{\ell}{\sqrt t}\right\|_{L^2([1,2])}
 +\left\|\sqrt r\,d'(rt)-\frac{\ell A_1}{2\sqrt t}\right\|_{L^2([1,2])}
       \le K r^\gamma .                                       \tag{Pow8}
$$
Indeed on each unit interval as in §4, Cauchy–Schwarz bounds the integral of $|L-\ell|^2$ by the geometric mean of the integrals of $|L-\ell|^2/(1+L)$ and $|L-\ell|^2(1+L)$. The latter is bounded by the strip moments. Also $\delta D=\int_0^1\delta V\,dt$, so (M1) bounds its squared integral there by $K e^{-cN}$. Thus $d(rt)/\sqrt r$ approaches $\ell A_1\sqrt t$ in $L^2([1/2,4])$ at a power rate. On $[1,2]$ sandwich the derivative between forward and backward secants of length $h$. If the last norm error is $\varepsilon$, the derivative error in $L^2$ is at most $K(h+\varepsilon/h)$ by smoothness of the comparison and concavity. Take $h=\sqrt\varepsilon$ for small positive errors. This proves (Pow8).

In particular the difference between $\frac12 d'(y)^2-\frac16\lambda(y)^2$ and $\ell^2(A_1^2/8-1/6)/y$ is absolutely integrable near zero, since the $L^1$ errors on dyadic shells are summable by (Pow8). The analogous conclusion holds at one. This concerns the continuum integral and gives no bound by itself on the separate discrete remainder in the noise expansion.
