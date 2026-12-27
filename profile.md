# The profile and a one-dimensional identity

Let $A$ solve the boundary value problem in PC-91078,
$$
 (1+t^{5/2})A''+t^{3/2}A'-\sqrt t\,A/4=0,\qquad
 A(0)=0,\qquad 2A'(1)-A(1)/2=1 .
$$
Write $A_1=A(1)$. For a function $w$ of $t$ put
$$
 B[w]=w'',\qquad G[w]=t^2w''+t w'-w/4,\qquad H[w]=-w'/2-t w'' .
$$
Use subscripts $0$ for evaluation at $A$. With $h=-H_0$ we have
$$
 G_0=\frac{t A'-A/4}{1+t^{5/2}},\qquad B_0=-\sqrt t\,G_0,\qquad
 h=A'/2-t^{3/2}G_0 .                                            \tag{P1}
$$
In particular $G_0=O(t)$ and $B_0=O(t^{3/2})$.

To check positivity start with $A(0)=0$, $A'(0)=1$ before rescaling. The coefficients are continuous at zero. At a first zero of $A'$ one would have $A>0$ and $A''>0$, impossible. The function $Y=tA'-A/4$ starts at zero with
$Y'+t^{3/2}Y/(1+t^{5/2})=3A'/4>0$.
Hence $Y>0$ on $(0,1]$ and rescaling by $1/(2Y(1))$ gives the unique desired solution. It has $A',G_0>0$ there. Since $A$ is strictly concave, $tA'\le A$ so
$$
 G_0\le\frac{3t A'}{4(1+t^{5/2})},\qquad
 2h\ge\frac{(1-t^{5/2}/2) A'}{1+t^{5/2}}>0 .
$$
Thus the multiplier
$$
 R(t)=(t-1)G_0(t)
$$
satisfies
$$
 \frac{|R(t)|}{2t^{1/4}h(t)}
 \le \frac32 (1-t)t^{3/4}
 \le \frac1{\sqrt 3}=:\rho<1 .                                \tag{P2}
$$
For the last bound maximize $(1-t)\sqrt t$.

For any $w\in W^{2,1}(0,1)$ with $w(0)=0$,
$$
 \begin{aligned}
 &\frac{w(1)+A_1(2w'(1)-w(1)/2)}4\\
 &\quad-2\int_0^1\left\{
   \sqrt t\big(B_0B[w]+G_0G[w]\big)+(1+t)H_0H[w]\right\}dt\\
 &=\int_0^1 R(t)\left(B[w]+\sqrt t\,G[w]\right)dt .
 \end{aligned}                                                \tag{P3}
$$
Indeed, transfer the right integral to the left. By (P1) the coefficients of $w'',w',w$ under the combined integral reduce respectively to
$$
 P=-\frac{(1+t)A}4,\qquad Q=-\frac{(1+t)A'}2,\qquad
 S=-\frac{(1+t)A''}4 .
$$
Set $Z=P'-Q=((1+t)A'-A)/4$. Since $Z'=-S$, the integrand is $(P w'-Z w)'$. At zero the primitive vanishes. At one use $P(1)=-A_1/2$ and $Z(1)=1/4-A_1/8$ to cancel the boundary term. In particular $w=A$ gives
$$
 \int_0^1\left\{\sqrt t(B_0^2+G_0^2)+(1+t)H_0^2\right\}dt=A_1/4. \tag{P4}
$$
This identity will handle a term linear in the reciprocal density. The strict gap in (P2) controls the remaining term despite the two different values of the density at the arguments of the kernel.
