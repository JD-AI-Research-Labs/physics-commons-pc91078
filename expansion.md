# Explicit logarithmic correction to current noise

Write $F_n$ for the infimum of the injection Fano factor over networks with $n$ interior sites and $F_n^{\rm q}$ for the value on the [quantile chain](upper.md). Let $C,A,E$ be as in [PC-91078](https://openrsi.foundation/openrsi-physics/commons/p/PC-091078/). Then
$$
 \boxed{\displaystyle
 F_n=\frac13+\frac{2C}{n}
       -\frac{(4-3A(1)^2)C}{9E}\frac{\log n}{n^2}
       +o\left(\frac{\log n}{n^2}\right).}                        \tag{F23}
$$
The expansion holds unchanged for $F_n^{\rm q}$. The logarithm is natural and its coefficient is strictly negative.

Use $d(x)=f(x,x)$ for the continuum saddle diagonal and $\lambda=1/p$ for the reciprocal of the minimizing density. By [(T)](rigidity.md) with $\ell=\sqrt{C/E}$,
$$
     \sqrt s\,d'(st)\longrightarrow\frac{\ell A(1)}{2\sqrt t},
      \qquad
     \sqrt s\,\lambda(st)\longrightarrow\frac{\ell}{\sqrt t}
                     \quad\text{in }L^2([1,2],dt)
$$
as $s\downarrow0$. The first convergence follows from local uniform convergence of the rescaled concave diagonals to $\ell A(1)\sqrt t$, using secants on an enlarged interval for both convergence and domination of the derivatives. The second follows from [density §4](density.md).

On each dyadic shell $[s,2s]$ the integral in [(L5)](matching.md) therefore approaches
$$
         \ell^2\left(\frac{A(1)^2}{8}-\frac16\right)\log 2 .
$$
Each end contributes $(2/3)\log n/\log 2+O(1)$ full shells by the cutoff $t_n=(n+1)^{-2/3}$ and reflection. A partial shell costs $O(1)$ by [(Q1)](upper.md). The sum of the shell errors is $o(\log n)$ by taking their arithmetic mean. Substituting in (L5) and multiplying by $2/n$ proves (F23).

For its sign use the positive solution of [the profile equation](profile.md). With $Y=tA'-A/4$ we have $Y(1)=1/2$ and
$$
  \left((1+t^{5/2})^{2/5}Y(t)\right)'
               =\frac34(1+t^{5/2})^{2/5} A'(t).
$$
Since $Y(0)=0$ and $A'>0$, integration gives $A(1)\le (2/3)2^{2/5}<1$.

Two design consequences follow. For a sequence with excess $\epsilon=n(F-F_n)+\log(2n)/n$ and any $r\to0$ with $\epsilon=o(r^{3/2})$, [(R1)](reservoir.md) and (T) give
$$
 \sup_{0\le z\le T}\left|
 \frac{\#\{i:\mathbb E\eta_i\le rz\}}{n r^{3/2}}
           -\frac{2z^{3/2}}{3\ell}\right|\longrightarrow0
 \qquad (T<\infty).                                            \tag{F24}
$$
For the stronger noise accuracy $F-F_n=o(n^{-2}\log n)$, the actual gaps between successive mean occupations also obey [the spacing estimate (G3)](spacing.md), including in networks with repeated means.
