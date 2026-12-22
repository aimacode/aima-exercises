**a.** $P(-a, -t, +b, +s) = P(-t\,|\, -a)P(-a) P(+s\,|\, +b,-a)P(+b) = (0.8) (0.9) (1) (0.5) = 0.36$.

**b.** The network asserts absolute independence of $A$ and $B$, so $P(+a\,|\, +b) = P(+a) = 0.1$.

**c.** $$\begin{aligned} P(+a\,|\, +t, +s, +b) &= \frac{\mathbf{P}(+a,+t,+s,+b)}{\mathbf{P}(+t,+s,+b)} = \frac{\mathbf{P}(+a)\mathbf{P}(+t\,|\, +a)\mathbf{P}(+s\,|\, +a,+b)\mathbf{P}(+b)}{\sum_{a\in\{+a,-a\}}\mathbf{P}(a,+t,+s,+b)}\\ &= \frac{(0.1)(1)(1)(0.5)}{(0.1)(1)(1)(0.5) + (0.9) (0.2) (1)(0.5)} = \frac{.05}{.05 + .09} = \frac{5}{14} \approx 0.357\ . \end{aligned}$$

**d.** $\mathbf{P}(+a\,|\, +t, +s) = \frac{\mathbf{P}(+a,+t,+s)}{\mathbf{P}(+t,+s)} = \frac{\sum_{b}\mathbf{P}(+a)\mathbf{P}(+t\,|\, +a)\mathbf{P}(+s\,|\, +a,b)\mathbf{P}(b)}{ \sum_{a}\sum_{b}\mathbf{P}(a)\mathbf{P}(+t\,|\, a)\mathbf{P}(+s\,|\, a,b)\mathbf{P}(b)} = 0.5$.

**e.** **New variable(s) (and brief definition)**: G: Age in years, or as a Boolean for old or not, etc.

**Removed conditional independence assertion**: There are a few. The simplest is $A \perp\!\!\!\perp B$ is no longer guaranteed. Another is $B \perp\!\!\!\perp T$.

![fa10_midterm_bayesnet_2_sol](https://aimacode.github.io/aima-exercises/figures/fa10_midterm_bayesnet_2_sol.svg)

**f.** &emsp;(i) $V \perp\!\!\!\perp W$ Cannot be determined.

&emsp;(ii) $V \perp\!\!\!\perp W \mid U$ Guaranteed true.

&emsp;(iii) $V \perp\!\!\!\perp W \mid U,Y$ Cannot be determined.

&emsp;(iv) $V \perp\!\!\!\perp Z \mid U, X$ Cannot be determined.

&emsp;(v) $X \perp\!\!\!\perp Z \mid W$ Cannot be determined.
