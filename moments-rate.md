# Quadratic control of the section errors

Work on the original finite interval, with the variables of [rigidity §§1–3](rigidity.md) on $s<a$, where $a\le-3$ is fixed sufficiently negative for the uniform strip estimates. Use
$$
 V=F_t,\qquad W(s,t)=\sqrt y\,u_y(ty,y),\qquad
 V_0=A',\qquad W_0=A/2-tA',\qquad
 \tau(s)=\int_0^1 t^{1/16}J_*(s,t)\,dt .
$$
Here $V$ denotes a section derivative. Write $\delta V=V-\ell V_0$, $\delta W=W-\ell W_0$ and set these two errors to zero at $s\ge a$. For $\chi>0$ with $\log\chi$ Lipschitz of constant at most $1/100$ put
$$
       \mathcal B=\chi(a)+\int_{-\infty}^a\chi(s)\tau(s)\,ds .
$$
We prove, with an absolute constant for the design,
$$
 \int_{-\infty}^a\chi(s)\left[
    \frac{(L(s)-\ell)^2}{1+L(s)}
    +\int_0^1\left\{|\delta V(s,t)|^2+
                \frac{|\delta W(s-\log t,t)|^2}{t}\right\}dt\right]ds
                  \le K\mathcal B.                             \tag{M1}
$$
This uses only (1), the estimates for the finite design and the expression for $J_*$. It does not use a convergence rate.

## 1. Truncating the local amplitude

Let $q(s)=\min(L(s),M)$ for $s<a$, with a large fixed $M>\ell$. Extend $q=\ell$ on $[a,\infty)$. We claim
$$
 \int_0^1\left\{ |V-q V_0|^2+
                 \frac{|W-qW_0|^2}{t^{5/4}}\right\}dt
       +L(s)\mathbf1_{\{L(s)>M\}}\le K\tau(s)
                 \quad\text{for a.e. }s<a.                    \tag{M2}
$$

For $L(s)\le M$ use
$$
 W(s,t)=\int_0^t H(s,v)\,dv,\qquad
 V(s,t)=L(s)+W(s,1-)-\int_t^1 B(s,v)\,dv .
$$
Indeed $W_t=H$ with zero value at zero by (K3), and (K5) gives the jump $V(s,1-)-W(s,1-)=L(s)$. These formulas hold on almost every section by (K2) and the integrability in [rigidity §2](rigidity.md), whose proof applies on strips below $a$. The profile satisfies the same relations with amplitude one. Weighted Cauchy–Schwarz gives
$$
 |W-L(s)W_0|^2\le K t^{15/16} L(s)\tau(s),\qquad
 |V-L(s)V_0|^2\le K L(s)\tau(s)
$$
using respectively $\int_0^t v^{-1/16}dv$ and $\int_0^1 v^{-9/16}dv$. This suffices for (M2).

For $L(s)>M$ the third term of $J_*$ on $1/4<t<1/2$ gives $\tau(s)\ge cL(s)$ by (K3) and $\min|H_0|>0$, taking $M$ large. Also $\int V^2dt\le C$ and $|W|\le Kt$ for $t<1/2$ by (K3). To control $\int_{1/2}^1 W^2dt$, dilate the design by $y=e^s$ as in [transport §1](transport.md). In these variables $W(s,t)$ is the horizontal derivative at $(1,t)$ by symmetry. With tildes denoting the dilated quantities, the estimate for a trace on the right-hand interval $[1,2]$ gives
$$
 |W(s,t)|^2\le C+2\sqrt C\,\|\widetilde b(\cdot,t)\|_{L^2([1,2])}
             \qquad(1/2<t<1\text{ a.e.}).
$$
Use the fundamental theorem for the squared derivative and average its starting value, as for (7). The integral of the right side is bounded uniformly by (6), (9) and Cauchy–Schwarz with $\widetilde p$ and $1/\widetilde p$. This proves (M2).

## 2. Comparing different arguments

Minimization in $H$ as in [rigidity §3](rigidity.md) gives
$$
 \int_0^{\log 2}|q(s)-q(s-v)|^2\,dv\le K\tau(s)\qquad(s<a\text{ a.e.}).
$$
Indeed on $1/2<t<1$ we control $(L_x-L_y)^2/(L_x+L_y)$, which bounds the squared difference after truncation up to a constant depending on $M$. If the larger argument is at most $2M$ this is direct, and otherwise a nonzero truncated difference requires the smaller argument below $M$.

Extend $\chi$ constantly beyond $a$ if needed. Integrating the last estimate against $\chi$ over the whole line costs at most $K\mathcal B$, since the additional differences occur only on $[a,a+\log 2]$. It follows that for each real $v$
$$
 \int_{\mathbb R}\chi(s)|q(s+v)-q(s)|^2\,ds
      \le K(1+v^2)e^{|v|/100}\mathcal B .                     \tag{M3}
$$
For $0\le v\le(\log 2)/2$ compare both values with $q(s-h)$, averaging over $0<h<(\log 2)/2$. The displacements are $h$ and $v+h$, and the shifted weight changes by a bounded factor. The negative case follows by translation. Subdivide a longer displacement into at most $1+2|v|/\log 2$ equal parts and use Cauchy–Schwarz in the sum of their differences, translating each weight by at most $|v|$.

## 3. Fixing the amplitude by saturation

To take the full row norm use the actual $W$ for $s<0$, setting $W=0$ for $s\ge0$. This convention concerns $W$ itself, with $\delta W$ still defined as above. Then
$$
 \int_0^1\left\{ |V(s,t)|^2+\frac{|W(s-\log t,t)|^2}{t}\right\}dt
        =C\qquad(s<a\text{ a.e.}).
$$
Use (1), (9) and $t=y/x$ on $x>y$. The error from replacing $W(s-\log t,t)$ by $\ell W_0(t)$ on $s-\log t\ge a$ in this squared-norm comparison, measured by the integral of the squared difference with weight $\chi(s)/t$, is $O(\chi(a))$. For $s\le a-1$ use $t\le e^{s-a}$ and $|W|+|W_0|\le Kt$ there by (K3), and for $a-1<s<a$ use the row and profile bounds.

On $s-\log t<a$ first compare $W(s-\log t,t)$ with $q(s-\log t)W_0(t)$. The squared difference integrated against $\chi(s)/t$ costs at most $K\mathcal B$ by (M2) after shifting $s$, since the weight loss is at most $t^{-1/100}$. Then replace $q(s-\log t)$ by $q(s)$ on the whole range, using (M3) and $W_0(t)=O(t)$. Along with the $V$ estimate from (M2) this gives
$$
 \int_{-\infty}^a\chi(s)\int_0^1
 \left\{ |V(s,t)-q(s)V_0(t)|^2+
    \frac{|W(s-\log t,t)-q(s)W_0(t)|^2}{t}\right\}dt\,ds
        \le K\mathcal B.
$$
The two row norms being compared are $\sqrt C=\ell\sqrt E$ and $q(s)\sqrt E$. Thus $\int_{-\infty}^a\chi(s)|q(s)-\ell|^2ds\le K\mathcal B$ by the reverse triangle inequality. Replacing $q$ by $\ell$ in the last display and using the large-amplitude term of (M2) proves (M1).
