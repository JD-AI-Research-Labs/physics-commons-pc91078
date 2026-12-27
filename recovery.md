# Uniform recovery by finite chains

This gives a quantitative version of the smoothing and interpolation steps of [Zhang and Cui §§5–6](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex), for designs that may depend on the size. Their variational functional is denoted by $C(\nu)$, with $C=C(\mu)$ at the optimum.

For every probability $\nu$ on $[0,1]$ with $C(\nu)\le K_0$ and each $n\ge1$ there is an $n$-site chain with
$$
          \frac{n(F-1/3)}2\le C(\nu)+K n^{-1/4}.              \tag{Rec1}
$$
In addition, suppose $\nu\le K_0\mu$ on fixed neighborhoods of both endpoints. For its empirical law $\nu_n$ of mean occupations the same chain satisfies
$$
      \sup_{x\in [0,b]\cup[1-b,1]}
          |\nu_n([0,x])-\nu([0,x])|\le K_b n^{-1/4}           \tag{Rec2}
$$
for a fixed sufficiently small $b>0$. This includes either endpoint convention for the count at $x$. Constants may depend on $K_0$ and on the fixed neighborhoods, uniformly over the designs. For the second conclusion it suffices to have a common bound on the $L^2$ norms of the densities in those neighborhoods, which follows from the stated assumption and [(15)](density.md) with reflection. If the bound holds on the whole interval then so does the conclusion. One can equivalently specify a tolerance $0<\epsilon<1$ and take any $n\ge\epsilon^{-4}$ for errors $O(\epsilon)$.

## 1. Smoothing with controlled relative derivatives

Write $\epsilon=n^{-1/4}$, $d=\epsilon^2$. Fold the real line onto $[0,1]$ by successive reflections at integers. Let $P$ act on a function by convolution of its even reflected extension with $k_d(t)=e^{-|t|/d}/(2d)$ and restriction. The odd extension (odd at both ends) gives another operator $S$. On the sine basis the latter has multipliers $(1+\pi^2 j^2 d^2)^{-1}$ for $j\ge1$. Thus it contracts the derivative norm on $H^1_0$. Write $\widetilde\nu$ for the probability with density
$$
           p=\frac{P^*\nu+\epsilon}{1+\epsilon},
$$
where $P^*\nu$ denotes the density after adding an independent displacement with law $k_d$ to a sample of $\nu$ and folding. It is the sum integrated against $\nu(dy)$ of $k_d(x-y+2j)+k_d(x+y+2j)$ over integer $j$. Each term varies by factors at most $e^{|x-x'|/d}$ when $x$ is replaced by $x'$. Hence
$$
                p\ge\epsilon/2,\qquad
                |\log p(x)-\log p(x')|\le |x-x'|/d.           \tag{Rec3}
$$

For a smooth symmetric test $g$ vanishing on the perimeter, let $g_d=(S\otimes S)g$. Contraction in the first coordinate and Jensen in the second, where reflection changes only a sign, give
$$
       E_y(g_d)\le (P E_\bullet(g))(y),\qquad
       E_y(g)=\int_0^1 |g_x(x,y)|^2\,dx .
$$
For $T(g)=\int_0^1g(x,x)\,dx$, the diagonal trace estimate of Zhang and Cui §5 with these multipliers becomes
$$
             |T(g)-T(g_d)|
             \le K\sqrt d\left(\int_0^1 E_y(g)\,dy\right)^{1/2}.
$$
Indeed in the orthonormal sine basis retain the diagonal coefficients and apply Cauchy–Schwarz. The sum of squared multipliers of the difference divided by $\pi^2 j^2$ is $O(d)$, since $|1-(1+\pi^2 j^2 d^2)^{-2}|\le K\min(1,j^2d^2)$. The trace passage by approximation follows from $|T(g)|\le(\int E_y(g)\,dy)^{1/2}$ by the horizontal fundamental theorem. To apply the design bound to $g_d$ one may first take finite sine sums for $g$ and then pass to the limit. The weighted error for the smoothed tests is bounded by the unweighted derivative error times $\|P^*\nu\|_\infty^{1/2}$, finite at each fixed $d$.

By scaling in the variational problem, $|T(g_d)|^2\le C(\nu)\int E_y(g_d)\,\nu(dy)$. Put $B_0=\int E_y(g)(P^*\nu)(y)\,dy$ and $B_1=\epsilon\int E_y(g)\,dy$. Cauchy–Schwarz gives
$$
 |T(g)|^2\le \left(\sqrt{C(\nu)B_0}+K\sqrt{d B_1/\epsilon}\right)^2
            \le (C(\nu)+K^2 d/\epsilon)(B_0+B_1).
$$
Hence
$$
   C(\widetilde\nu)\le (1+\epsilon)(C(\nu)+K^2d/\epsilon)
                             \le C(\nu)+K'\epsilon .             \tag{Rec4}
$$
Under the local $L^2$ assumption near either end, the displacement changes the cumulative function there by $O(\sqrt d)$. Indeed the folding map is $1$-Lipschitz and fixes $[0,1]$. Conditional on a displacement $z$ smaller in absolute value than the neighborhood buffer, the affected initial points lie within $|z|$ of $x$ and have mass $O(\sqrt{|z|})$. Larger displacements have exponentially small probability. Averaging and adding the uniform floor in $p$ gives $O(\epsilon)$ at the stated points.

## 2. Interpolating on a shifted mesh

Let $N=n+1$, $X$ the quantile of $\widetilde\nu$ and $w=X'$. Use the chain with means $X(i/N)$ and rates $1/h_i$, where $h_i=X(i/N)-X((i-1)/N)$. Then (Rec2) is immediate by rounding the counts at cost $O(1/n)$. By (Rec3),
$$
      w\le 2/\epsilon,\qquad
      \operatorname{Lip}(\log w)\le 2/(\epsilon d),\qquad
      \operatorname{Lip}(w)\le 4/(\epsilon^2d).               \tag{Rec5}
$$
For the compressed symmetric array $g_{ij}$ of [the quantile flow §2](upper.md), $0\le i,j\le n$, let
$$
  T_n=\sum_{i=0}^n h_{i+1}g_{ii},\qquad
  D_n=\frac1n\sum_{j=1}^{n-1}\sum_{i=1}^{n}
             \frac{(g_{ij}-g_{i-1,j})^2}{h_{i+\mathbf1_{i>j}}}.
$$
Use the grid $t_i=(i+1/2)/N$. Interpolate the array affinely on the two triangles of each square separated by the increasing diagonal and set the interpolant $G$ equal to zero outside $[t_0,t_n]^2$. This gives a continuous symmetric function since the boundary entries are zero.

Use $B(x,y)=G(X^{-1}(x),X^{-1}(y))$ as a continuum test. The trace bound at $\widetilde\nu$ extends to this Lipschitz zero-boundary function by symmetric approximation in $H^1_0$ since $p$ is bounded at each $n$. As in Zhang and Cui §6,
$$
  \int E_y(B)p(y)\,dy=\iint G_t(t,u)^2/w(t)\,dt\,du
                          \le (1+K\epsilon)D_n .
$$
In fact every nonzero horizontal difference appears on two triangles of total area $1/N^2$ with derivative $N$ times the difference. Their $t$ coordinates are within $2/N$ of every point of the integration interval for $h_{i+\mathbf1_{i>j}}$. Therefore $n h_{i+\mathbf1_{i>j}}/w(t)\le \exp(4/(N\epsilon d))\le1+K\epsilon$ by (Rec5).

The shift gives a more precise comparison of trace weights. The exact $T_n$ integrates the piecewise constant nearest-node values $g_{ii}$ against $w$. The integral $T(B)$ uses the linear interpolation of the same values. On $[t_{i-1},t_i]$ the integrands agree in unweighted mean by symmetry about the midpoint, so subtracting the constant $w(t_i)$ gives
$$
        |T_n-T(B)|
           \le K \frac{\operatorname{Lip}(w)}{N^2}
                      \sum_{i=1}^n |g_{ii}-g_{i-1,i-1}|.
$$
The two outer half cells have zero values. Split each diagonal increment at $g_{i-1,i}=g_{i,i-1}$. These horizontal differences in rows $i$ and $i-1$ are distinct entries of the energy sum, or zero boundary terms. Their corresponding $h$ weights are $h_i,h_{i+1}$, with sum at most two over the list. Hence Cauchy–Schwarz bounds the sum of absolute increments by $\sqrt{2nD_n}$. The trace error is thus at most $K\epsilon\sqrt{D_n}$ since $n^{-3/2}/(\epsilon^2d)=\epsilon^2$.

We obtain $|T_n|\le(\sqrt{C(\nu)}+K\epsilon)\sqrt{D_n}$ by (Rec4). Also $n\sum h_i^3\le n\max h_i^2\le K/(n\epsilon^2)$. Insert both estimates in the chain identity $n(F-1/3)/2=(n/3)\sum h_i^3+\max(2T_n-D_n)$ to prove (Rec1).

## 3. A faster construction for two-sided comparisons

Suppose now $c_0\mu\le\nu\le K_0\mu$ for fixed $c_0>0$ and $K_0<\infty$. The lower bound gives $C(\nu)\le C/c_0$ by scaling. With $\epsilon=n^{-1/3}$ there is an $n$-site chain with
$$
     \frac{n(F-1/3)}2\le C(\nu)+K\epsilon,\qquad
     |\nu_n([0,r])-\nu([0,r])|
         \le K(\epsilon+r\sqrt\epsilon)\qquad(0\le r\le b) .   \tag{Rec6}
$$
This holds also by reflection or with open upper endpoint. As before $b>0$ is fixed sufficiently small.

Use §1 with this new $\epsilon$ and $d=\epsilon^2$. The new ingredient is
$$
             \operatorname{Var}_{[0,1]} w
                    \le \frac1d\int_0^1\frac{dx}{p(x)}
                    \le K/d,                                  \tag{Rec7}
$$
where $\operatorname{Var}$ denotes total variation. Indeed $w=1/p\circ X$ in the sense $w(t)=1/p(X(t))$. Use the Lipschitz bound on $\log p$ from (Rec3). The original density $p_\mu$ satisfies $\int_0^1 1/p_\mu<\infty$ by (9) in [transport](transport.md) and summing (Q1) of [upper](upper.md) near the endpoints. Since $p\ge(c_0/2)P p_\mu$ by symmetry of the reflected convolution kernel, Jensen gives $\int 1/p\le (2/c_0)\int P(1/p_\mu)=(2/c_0)\int 1/p_\mu$.

Choose shorter tentative steps and normalize,
$$
 m_i=\frac1N\min_{\substack{0\le t\le1\\(i-2)/N\le t\le(i+1)/N}}w(t),
 \quad 1\le i\le N,\qquad J=\sum_{i=1}^N m_i,\qquad h_i=m_i/J .
$$
Each tentative step is at most the corresponding quantile increment. By bounded overlap of the minimum windows and (Rec7) we have $0\le1-J\le K/(Nd)\le K\epsilon$. It suffices to take large $n$ so that $J\ge1/2$. Again use rates $1/h_i$. The maximum normalized step is $O(1/(N\epsilon))$, so $n\sum h_i^3=O(\epsilon)$.

Keep the interpolation $G$ on the shifted grid from §2 and the same continuum test $B$ built with $X$ of $\widetilde\nu$. Define $T_n,D_n$ now using the new normalized steps. Since $n h_i,n h_{i+1}\le w(t)/J$ for $t\in[t_{i-1},t_i]$,
$$
        \int E_y(B)p(y)\,dy\le D_n/J .
$$
For the maximization one may take nonnegative entries of the array, by replacing them by their absolute values. In $T(B)$ the weight of $g_{ii}$ for $1\le i<n$ is the integral against $w$ of the piecewise linear hat at $t_i$. The hat has area $1/N$ and support $[t_{i-1},t_{i+1}]$, inside the minimum window defining $m_{i+1}$. Thus $T_n\le T(B)/J$ and
$$
           T_n^2\le J^{-3} C(\widetilde\nu)D_n
                        \le (C(\nu)+K\epsilon)D_n .
$$
This proves the noise estimate just as in §2.

Before normalization all cumulative levels differ from the unmodified quantiles by at most $1-J$. After normalization they differ by at most $2(1-J)$. Thus the counts at $r$ are bounded by the quantile counts at levels $r\pm K\epsilon$, clipped to $[0,1]$. At these shifted points §1 and rounding bound the difference from the original cumulative law by $O(\epsilon)$. Between the shifted points the mass of $\nu$ is at most $K(r+\epsilon)\sqrt\epsilon$ by Cauchy–Schwarz and (15) of [density](density.md), taking $b$ small. This proves (Rec6) for large $n$, hence for all $n$ by increasing the constant and using §2 on the remaining finite set.
