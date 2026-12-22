**a.**

(i) $h_1 = 5$: $(-10) \cdot 3 + 7 \cdot 5 = 5$.

(ii) $s_1 = 39$: $3 + \mathit{ReLU}((-10) \cdot 3 + 7 \cdot 5) + \mathit{ReLU}(2 \cdot 3 + 5 \cdot 5) = 3 + 5 + 31 = 39$.

(iii) $y_2 = \frac{1}{1 + \exp(3)}$: $s_2 = 5 + \mathit{ReLU}(2 \cdot 3 + 5 \cdot 5) + \mathit{ReLU}(4 \cdot 3 - 4 \cdot 5) = 5 + 31 + 0 = 36$, and

$$y_2 = \frac{\exp(36)}{\exp(36) + \exp(39)} = \frac{1}{1 + \exp(3)}\ .$$

**b.**

(i) $w_{21}$.

(ii) $0$: $h_1$ is independent of weight $w_{21}$.

(iii) $0$ or $x_1$ (two possibilities): if the ReLU is active, the gradient is $x_1$; if the ReLU is inactive, the gradient is 0.

(iv) $1$.

(v) $1 + w_{11} + w_{21}$, $1 + w_{21}$, $1 + w_{11}$, or $1$: the ReLU with output $r_1$ and the ReLU with output $r_2$ can be active or inactive independently.

(vi) $y_1 y_2$, or equivalently $y_2 (1-y_2)$. Indeed,

$$y_2 = \frac{\exp(s_2)}{\exp(s_1) + \exp(s_2)} = \frac{1}{1 +\exp(s_1 - s_2)}\ ,$$

$$\frac{\partial y_2}{\partial s_2} = y_2(1-y_2) = y_1 y_2 = \frac{\exp(s_1 - s_2)}{(1 +\exp(s_1 - s_2))^2} = \frac{\exp(s_1 + s_2)}{(\exp(s_1) +\exp(s_2))^2}\ .$$

Please note that, due to the symmetry between $y_1$ and $y_2$, $\frac{\exp(s_2 - s_1)}{(1 +\exp(s_2 - s_1))^2}$ is also equivalent to the correct answer. If you don't believe it, try simplifying it!

(vii) $y_1 y_2 (1 + w_{11} - w_{31})$, $y_1 y_2 (1 + w_{11})$, $y_1 y_2 (1 - w_{31})$, or $y_1 y_2$ (four possibilities).

Explanation: we have

$$y_1 = \frac{\exp(s_1)}{\exp(s_1) + \exp(s_2)} = \frac{1}{1 + \exp(s_2 - s_1)}\ .$$

When calculating $\frac{\partial y_1}{\partial s_1}$, this is the correct format for $g(x) = \frac{1}{1+\exp(a-x)}$, because there is a negative sign in front of $s_1$. We can apply the rule to simply get $\frac{\partial y_1}{\partial s_1} = y_1(1-y_1) = y_1 y_2$.

But when calculating $\frac{\partial y_1}{\partial s_2}$, this is NOT in the correct format, because now there is no negative sign in front of $s_2$. One way to resolve this is to create a fake variable $t_2 = -s_2$, with $\frac{\partial t_2}{\partial s_2} = -1$. Now $y_1 = \frac{1}{1 + \exp(- s_1 - t_2)}$, which is the correct format again, and $\frac{\partial y_1}{\partial s_2} = \frac{\partial y_1}{\partial t_2} \frac{\partial t_2}{\partial s_2} = [y_1(1-y_1)] (-1) = - y_1 y_2$.

As seen in (v), $\frac{\partial s_1}{\partial x_1}$ is one of $1 + w_{11} + w_{21}$, $1 + w_{21}$, $1 + w_{11}$, $1$. Similarly, $\frac{\partial s_2}{\partial x_1}$ is one of $w_{21} + w_{31}$, $w_{21}$, $w_{31}$, $0$. In the end,

$$\frac{\partial y_1}{\partial x_1} = \frac{\partial y_1}{\partial s_1} \frac{\partial s_1}{\partial x_1} + \frac{\partial y_1}{\partial s_2} \frac{\partial s_2}{\partial x_1} = y_1 y_2 \left(\frac{\partial s_1}{\partial x_1} - \frac{\partial s_2}{\partial x_1}\right)\ .$$

But note that the activity of $r_2$ affects both $\frac{\partial s_1}{\partial x_1}$ and $\frac{\partial s_2}{\partial x_1}$, so the combinations in which $r_2$ is active in one and inactive in the other are contradictory and must be removed. A simpler explanation: if $r_2$ is active, then its term $w_{21}$ cancels out between the two sides; if $r_2$ is inactive, it does not appear at all. What remains depends only on $r_1$ (active or not, contributing $w_{11}$) and $r_3$ (active or not, contributing $-w_{31}$), which gives the final 4 terms:

$$y_1 y_2 (1 + w_{11} - w_{31}),\quad y_1 y_2 (1 + w_{11}),\quad y_1 y_2 (1 - w_{31}),\quad y_1 y_2\ .$$

**c.** None: $r_2$ is added to both $s_1$ and $s_2$, and therefore it cancels out in the softmax, $s_1 - s_2 = x_1 - x_2 + r_1 - r_3$; whatever its value, it has no effect on $y_1$ and $y_2$ (as seen in (vii), where $w_{21}$ disappears from the gradient).
