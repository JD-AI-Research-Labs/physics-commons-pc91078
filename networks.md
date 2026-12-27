# Finite networks and a shrinking reservoir window

Write $F_n$ for the infimum of the zero-frequency Fano factor $F$ among the $n$-site networks of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/9553). For any such network let $\nu$ be the empirical probability of the mean occupations. Use the original continuum design $\mu$, kernel $f$ and constant $C$ of [transport](transport.md). Put
$$
             \epsilon=n(F-F_n)+\frac{\log(2n)}n.
$$

We prove
$$
              F_n=\frac13+\frac{2C}{n}+O(n^{-2}\log(2n))               \tag{F18}
$$
and the residual estimate (F22) used in [the reservoir counting theorem](reservoir.md). We use the finite network reduction and the continuum saddle and positivity statements of [Zhang and Cui, §§2–7](https://github.com/DelicateNorman/quiet-exclusion-networks/blob/2417cf1770c0fa02d21f7d456daeda1d171de849/proof.tex), hereafter ZC.

## 1. Local increments of the saddle

The upper side of (F18) follows from [the quantile construction](upper.md). For the converse use the original unscaled $a,b,d,\kappa,p,\lambda$ from [transport](transport.md) and the positive semidefinite kernel conclusion of ZC §7. Write $f(x,y)=\langle V(x),V(y)\rangle$ with continuous Hilbert space vectors, zero at both endpoints. On a shell $[s,4s]$ for $0<s\le1/8$ we have
$$
      |d'|\le K/\sqrt s,\qquad \kappa([s,4s])\le K/\sqrt s,
           \qquad \int_s^{4s}\lambda^2\le K .
$$
The first two bounds follow from concavity and $0\le d(x)\le\sqrt{Cx}$, using a fixed relative buffer. The last follows from (9) by scaling since the reciprocal density on the rescaled interval is $\sqrt s\,\lambda(sy)$, and (9) there is uniform on $[1,4]$. Use fixed interior bounds in the middle and the reflected estimates at one. Indeed the reflected saddle also works and it agrees with $f$ by the midpoint argument at $\mu$, using uniqueness of the design and full support as in ZC §7.

The two traces in (7) satisfy
$$
                  a(y-,y)+a(y+,y)=d'(y)\quad\text{a.e.}                       \tag{F19}
$$
This is exactly (K5) of [the joint curvature estimate](curvature.md).

Consider $I=[l,r]$ in this shell, of length $h$. Put $B_I(y)=\|b(\cdot,y)\|_{L^2(I\setminus\{y\})}$. For a.e. $y\in I$ and either endpoint $x$,
$$
 \begin{split}
 \|V(x)-V(y)\|^2
   &=d(x)-d(y)+2(f(y,y)-f(x,y))\\
   &\le K h/\sqrt s + h\lambda(y)+2h^{3/2} B_I(y).
 \end{split}
$$
Indeed $|a(y\pm,y)|\le (|d'(y)|+\lambda(y))/2$ by (8), and integrating the variation from the trace gives the stated remainder. Use the squared triangle inequality through $V(y)$ and average in $dy/h$ on $I$. By (6), $\int_I B_I^2 p\le\kappa(I)$, using open intervals or a decreasing outer approximation. Hence
$$
      \|V(l)-V(r)\|^2\le K\left(
        \frac{h}{\sqrt s}+\int_I\lambda+
          \sqrt{h\kappa(I)\int_I\lambda}\right).
$$

For a partition $0=x_0<\cdots<x_{n+1}=1$ write $h_i=x_i-x_{i-1}$, $M=\sum h_i^3$,
$T_h(v)=\sum_i h_i v(x_{i-1},x_i)$. We obtain
$$
         |T_h(f)-C|\le K\sqrt{M\log(2n)} .                     \tag{F20}
$$
On each interval the discrepancy consists of the trapezoidal error for $d$ plus half its length times the squared increment of $V$. In each shell sum over the partition intervals assigned to it, and denote their sum of cubes by $M_s$. The first two contributions (trapezoidal error and the $h/\sqrt s$ term) cost at most $K\sum h_i^2/\sqrt s\le K\sqrt{M_s}$. For the next contribution Cauchy–Schwarz gives
$$
        \sum h_i\int_{I_i}\lambda
            \le \sqrt{M_s}\left(\int_s^{4s}\lambda^2\right)^{1/2}.
$$
For the last contribution the bound is
$$
        \sum h_i^{3/2}\sqrt{\kappa(I_i)\int_{I_i}\lambda}
             \le\sqrt{M_s}\left(\kappa([s,4s])\int_s^{4s}\lambda\right)^{1/2}
             \le K\sqrt{M_s}.
$$
Here each $I_i$ is contained in the shell, so one may simply bound each curvature cost by the whole shell cost.

For clarity, intervals shorter than $n^{-2}$ together contribute $O(n^{-2})$ by the global $1/2$-Hölder bound for $f$ from (1), which suffices since $M\ge(n+1)^{-2}$. Among the others, if the length exceeds the distance of the interval to the nearer boundary, at most a bounded number occur in each dyadic length class by disjointness. Their costs are $O(h_i^{3/2})$ each by the same Hölder bound, with sum at most $K\sqrt{M\log(2n)}$. Every remaining interval fits a dyadic shell as above on one of the two sides or a fixed central compact interval. Choose $s$ dyadic at most the nearer boundary distance and greater than half that distance when it is below $1/8$. The middle costs the same with a fixed constant. Assign each interval once. There are $O(\log(2n))$ shells, so Cauchy–Schwarz over shells proves (F20).

## 2. A residual for arbitrary networks

By ZC §3 we may compare any network to a chain with the same ordered potentials and no larger noise. First use distinct interior potentials. For coincidences or endpoint values take the perturbation limit as there. Let $A=n(F-1/3)/2$. For any symmetric continuous zero-boundary test $v$ with bounded section energies, ZC (2) and the one-dimensional interval estimate of ZC §4 give
$$
 A\ge \frac n3\sum_i h_i^3+
             2T_h(v)-D_\nu(v,v),\qquad
 T_h(v)=\sum_i h_i v(x_{i-1},x_i),\quad
 D_\nu(v,v)=\int E_y(v)\nu(dy).
 \tag{F21}
$$
For distinct potentials the chain rates are $1/h_i$. For ties one can keep the test array $v(x_i,x_j)/n$ at the **limiting** levels when using perturbed chains. On intervals of limiting length zero each difference is identically zero, and every other term passes to the limit at fixed $n$. Then use the one-dimensional estimate on positive intervals. This proves (F21) without passing row energies through a limit. For the saddle kernel, by (1) and (F20),
$$
       A\ge C+\frac n3 M-K\sqrt{M\log(2n)}
              \ge C+\frac n6 M-K'\frac{\log(2n)}{n}.
$$
This proves the remaining bound in (F18). The upper bound in (F18) now implies both $M\le K\epsilon/n$ and that the slack of (F21) at $v=f$ is at most $K\epsilon$. For every test $g$ as above, insert $f+t g$ and optimize in signed $t$. It follows that
$$
       |D_\nu(f,g)-T_h(g)|\le K\sqrt{\epsilon}\,D_\nu(g,g)^{1/2}.
 \tag{F22}
$$
