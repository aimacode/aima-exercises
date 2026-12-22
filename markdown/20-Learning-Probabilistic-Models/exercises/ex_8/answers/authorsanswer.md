1.  We will solve this for positive integer $a$ and $b$ by induction over $a$. Let $\alpha(a,b)$ be the normalization constant. For the base cases, we have

    $$\alpha(1,b) = 1/\int_0^1 \theta^0(1-\theta)^{b-1}d\theta = -1/[\frac{1}{b} (1-\theta)^b]_0^1 = b$$

    and

    $$\frac{\Gamma(1+b)}{\Gamma(1)\Gamma(b)} = \frac{b\cdot\Gamma(b)}{1\cdot\Gamma(b)} = b\ .$$

    For the inductive step, we assume for all $b$ that

    $$\alpha(a-1,b+1) = \frac{\Gamma(a+b)}{\Gamma(a-1)\Gamma(b+1)} = \frac{a-1}{b}\cdot\frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}$$

    Now we evaluate $\alpha(a,b)$ using integration by parts. We have

    $$\begin{aligned} 1/\alpha(a,b) &= \int_0^1 \theta^{a-1}(1-\theta)^{b-1}d\theta \\ &= [\theta^{a-1}\cdot\frac{1}{b}(1-\theta)^{b}]_1^0 + \frac{a-1}{b}\int_0^1 \theta^{a-2}(1-\theta)^{b}d\theta \\ &= 0 + \frac{a-1}{b}\frac{1}{\alpha(a-1,b+1)} \end{aligned}$$

    Hence

    $$\alpha(a,b) = \frac{b}{a-1}\alpha(a-1,b+1) = \frac{b}{a-1}\frac{a-1}{b}\cdot\frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)} = \frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}$$

    as required.

2.  The mean is given by the following integral:

    $$\begin{aligned} \mu(a,b) &= \alpha(a,b)\int_0^1 \theta \cdot \theta^{a-1}(1-\theta)^{b-1}d\theta \\ &= \alpha(a,b)\int_0^1 \theta^{a}(1-\theta)^{b-1}d\theta \\ &= \alpha(a,b)/\alpha(a+1,b) = \frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}\cdot \frac{\Gamma(a+1)\Gamma(b)}{\Gamma(a+b+1)} \\ &= \frac{\Gamma(a+b)}{\Gamma(a)\Gamma(b)}\cdot \frac{a\Gamma(a)\Gamma(b)}{(a+b)\Gamma(a+b)} = \frac{a}{a+b}\ . \end{aligned}$$

3.  For $a, b \gt 1$, the mode is found by solving for $d\mathit{Beta}(\theta ; a,b)/d\theta = 0$:

    $$\begin{aligned} \frac{d}{d\theta}(\alpha(a,b)\theta^{a-1}(1-\theta)^{b-1})\\ &= \alpha(a,b)[(a-1)\theta^{a-2}(1-\theta)^{b-1} - (b-1)\theta^{a-1}(1-\theta)^{b-2}] = 0\\ &\implies (a-1)(1-\theta) = (b-1)\theta \\ &\implies \theta = \frac{a-1}{a+b-2} \end{aligned}$$

4.  $\mathit{Beta}(\theta ; \epsilon,\epsilon)= \alpha(\epsilon,\epsilon)\theta^{\epsilon-1}(1-\theta)^{\epsilon-1}$ tends to very large values close to $\theta= 0$ and $\theta= 1$, i.e., it expresses the prior belief that the distribution characterized by $\theta$ is nearly deterministic (either positively or negatively). After updating with a positive example we obtain the distribution $\mathit{Beta}(\theta ; 1+\epsilon,\epsilon)$, which has nearly all its mass near $\theta= 1$ (and the converse for a negative example), i.e., we have learned that the distribution characterized by $\theta$ is deterministic in the positive sense. If we see a "counterexample", e.g., a positive and a negative example, we obtain $\mathit{Beta}(\theta ; 1+\epsilon,1+\epsilon)$, which is close to uniform, i.e., the hypothesis of near-determinism is abandoned.
