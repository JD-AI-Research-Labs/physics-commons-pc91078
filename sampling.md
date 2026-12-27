# Slopes sampled at the sites of a network

This lemma deals with many sites at nearly coincident occupation levels. All coordinates in this file are measured in units of a scale $s\to0$. Use the notation of [transport](transport.md) at $r=s$, denoting the scaled functions also by $u,a,b,d,\lambda,p$. Use $c=u_{xy}$ off the diagonal and $a_\pm$ as in [the split at the diagonal](sharp.md). The arguments for (Q8) and the two traces apply in these coordinates.

Consider chains whose noise is within $O(n^{-2}\log n)$ of the infimum. Take distinct interior site levels and write
$$
      y_j=x_j/s,\qquad \delta=(ns^{3/2})^{-1},\qquad
                  \rho=\delta\sum_{j=1}^n\delta_{y_j}.
$$
Suppose $\delta\le(\log n)^{-2}$. Extract a tangent at scale $s$ and denote limiting functions by a superscript $*$. On every fixed compact subinterval of $(0,\infty)$,
$$
 \rho\ \longrightarrow\ p^*(y)\,dy,\qquad
 \rho(I)\le K\big(\sqrt{|I|}+\delta^{1/16}\big)
  \tag{L1}
$$
for subintervals $I$, by (R1), (R5) of [the counting estimates](reservoir.md), since $\epsilon/s^{3/2}=O(\delta\log n)=O(\sqrt\delta)$. The arrow denotes weak convergence on these intervals. Both $a_-=(d'+\lambda)/2$, $a_+=(d'-\lambda)/2$, converge strongly in every finite $L^q$ there. Indeed the reciprocal densities have this convergence by [density §4](density.md), and concavity and local uniform convergence give convergence of $d'$ at almost every point by the two secant bounds, with uniformly bounded slopes.

On slightly enlarged compact intervals the estimates (6), (Q8), (13) and (10) in the preceding files give
$$
 \int\!\!\int (b^2+c^2)p(y)\,dx\,dy\le K,\qquad
 \int_I\lambda\le K l\log^2(2/l),\qquad \|p\|_2\le K,
  \tag{L2}
$$
where $l=|I|\le1$. The middle inequality follows by splitting the integral of $\lambda$ at $K_1\log^2(2/l)$ in the exponential bound (13), with $K_1$ sufficiently large. Integrals of derivatives here and below exclude the diagonal.

## 1. Oscillation of the two traces

For brevity put $A=a_+$ or $a_-$. For small subintervals $I$ define
$$
   \mathcal E(I)=\int_{(3I)^2}(b^2+c^2)p(y)\,dx\,dy,\qquad
   A_I=\frac1l\int_I A ,
$$
where $3I$ is the concentric triple. Then
$$
               \frac1l\int_I |A-A_I|
                    \le K\log(2/l)\sqrt{\mathcal E(I)}.        \tag{L3}
$$
For $a_+$ take the consecutive interval $I'$ of length $l$ immediately to the left. For $x\in I,\ y\in I'$ the vertical derivative and its trace give
$$
       |A(x)-a(x,y)|
         \le \left(\int_{3I}\lambda\right)^{1/2}
                \left(\int_{3I} c(x,t)^2p(t)\,dt\right)^{1/2}.
$$
Averaging costs at most the right side of (L3) up to constants. For fixed $y$ compare $a(x,y)$ to its average over $x\in I$. The absolute difference is at most $\sqrt l\,\|b(\cdot,y)\|_{L^2(I)}$. Average in $y\in I'$ using Cauchy–Schwarz with $p$ and $\lambda$ to get the same bound. Thus $A$ differs from a constant in mean by that amount, sufficient for (L3). Use the right neighbor for $a_-$.

We will also use the vertical estimate starting at a prescribed $y_j$ rather than almost every $y$. Off the diagonal the vertical representatives give the true section $a(\cdot,y_j)$ for a.e. horizontal coordinate. Indeed on a rectangle separated from the diagonal the vertical derivative $c$ is integrable. The associated representative is continuous in the spectator coordinate with values in horizontal $L^1$, by the fundamental theorem and Fubini, and agrees for almost every spectator. The true section is continuous in distributions there by continuity of $u$ and integration by parts. Cover the two sides by countably many rectangles.

## 2. A sampling lemma

Fix a compact interval $D\subset(0,\infty)$ and a side, right or left. At each $y_j\in D$ let $J_j$ start at $y_j$ and extend to that side by a length between $\delta$ and $K_0\delta^{2/3}$, where $K_0$ is fixed. For the right side take $A=a_+$, for the left take $A=a_-$. For every fixed continuous test $P$ on $D$ we have
$$
 \limsup\ \delta\sum_{y_j\in D}
        \frac1{|J_j|}\int_{J_j}|a(x,y_j)-P(y_j)|\,dx
               \le \int_D |A^*-P|p^*\,dy .                     \tag{L4}
$$
All limsups here are along the extraction. In particular the allowed small intervals require no lower bound on spacing between distinct sites.

First replace $a(x,y_j)$ by $A(x)$ using the vertical estimate of §1 on $J_j$ itself. The average error costs at most $K\log(2/\delta)\sqrt{\mathcal E(J_j)}$. The sum of $\delta\mathcal E(J_j)$ is bounded by $K\sup_z\rho([z-K_2\delta^{2/3},z+K_2\delta^{2/3}])$ by (L2) and overlap counting, with $K_2=4(K_0+1)$. By (L1) the total error tends to zero after Cauchy–Schwarz.

Now let $I_j(l)=[y_j-l,y_j+l]$ for dyadic $l$. Fix a small dyadic $L$ and take the first dyadic size $l_j\ge |J_j|$, so $l_j<2|J_j|$ and eventually $l_j\le L$. Compare $A$ on $J_j$ with its average on $I_j(l_j)$ and then successive averages up through $I_j(L)$. The length ratios are at most four, so (L3) bounds the mean cost by
$$
         K\sum_{l_j\le l\le L} \log(2/l)\sqrt{\mathcal E(I_j(l))}
$$
over dyadic sizes. For any one size,
$\delta\sum_{y_j\in D}\mathcal E(I_j(l))\le K(\sqrt l+\delta^{1/16})$
by the same overlap count. Thus the total weighted cost is at most
$$
     K\sum_{l\le L} l^{1/4}\log(2/l)
                 +K\delta^{1/32}\log^2(2/\delta).
$$
The second term tends to zero and the first tends to zero with $L$.

At fixed $L$ the averages converge uniformly in the center to the averages of $A^*$ by the strong $L^1$ convergence. The latter are continuous, so (L1) applies to their absolute difference from $P$. As $L$ decreases these averages tend to $A^*$ in $L^2(D)$, hence also in $L^1(p^*dy)$ by (L2). This proves (L4).
