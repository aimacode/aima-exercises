Given $x$, yes: knowing the bias, the outcomes of the flips are independent, i.e., $P(H_1, H_2 \mid x) = P(H_1 \mid x) P(H_2 \mid x) = x^{2}$, which is the usual model of repeated coin flips (each flip is a separate physical event, and once $x$ is known an earlier flip carries no information about a later one).

If $x$ is not known, no (unless the agent is certain of its value). Let the uncertainty on $x$ be described by a distribution with mean $\mu = E[x]$. Then $P(H_1) = P(H_2) = E[x] = \mu$, while

$$
P(H_1 \land H_2) = E[x^{2}] = \mu^{2} + \mathrm{Var}(x) \ge P(H_1) P(H_2),
$$

with equality only if $\mathrm{Var}(x) = 0$; hence $P(H_2 \mid H_1) = E[x^{2}]/E[x] > P(H_2)$ whenever $x$ is uncertain. The reason is that a head on the first flip is evidence for a larger $x$, which in turn makes a head on the second flip more likely: the flips are conditionally independent given $x$, but not independent. For example, if $x$ is 0.9 or 0.1 with probability $1/2$ each, $P(H_2) = 0.5$ but $P(H_2 \mid H_1) = \frac{0.5 \cdot 0.81 + 0.5 \cdot 0.01}{0.5} = 0.82$.
