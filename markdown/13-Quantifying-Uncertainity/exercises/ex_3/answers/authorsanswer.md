**a.** True, provided $P(a,b,c) > 0$ (otherwise both conditionals are 0 and nothing follows). By the product rule we know $P(b,c) P(a|b,c) = P(a,c) P(b|a,c)$, which by assumption reduces to $P(b,c) = P(a,c)$. Dividing through by $P(c)$ gives the result.

**b.** False. The statement $P(a|b,c) = P(a)$ merely states that $a$ is independent of $b$ and $c$, it makes no claim regarding the dependence of $b$ and $c$. A counter-example: $a$ and $b$ record the results of two independent coin flips, and $c=b$.

**c.** False. While the statement $P(a|b) = P(a)$ implies that $a$ is independent of $b$, it does not imply that $a$ is conditionally independent of $b$ given $c$. A counter-example: $a$ and $b$ record the results of two independent coin flips, and $c$ equals the xor of $a$ and $b$.
