Both proofs apply the definition of conditional probability, $P(\alpha \mid \beta) = P(\alpha \land \beta)/P(\beta)$ for $P(\beta) > 0$, to each combination of values of the variables; I write them for given values $x$, $y$ and assume that the probabilities conditioned on are positive.

**a.**

$$
P(x, y \mid \textbf{e}) = \frac{P(x, y, \textbf{e})}{P(\textbf{e})} = \frac{P(x \mid y, \textbf{e})\, P(y, \textbf{e})}{P(\textbf{e})} = P(x \mid y, \textbf{e})\, P(y \mid \textbf{e}),
$$

where the second equality is the definition of $P(x \mid y, \textbf{e})$ and the third that of $P(y \mid \textbf{e})$. Since this holds for all values $x$, $y$, it holds for the distributions: $\textbf{P}(X, Y \mid \textbf{e}) = \textbf{P}(X \mid Y, \textbf{e})\, \textbf{P}(Y \mid \textbf{e})$.

**b.** Applying (a) with the roles of $X$ and $Y$ exchanged gives $P(x, y \mid \textbf{e}) = P(y \mid x, \textbf{e})\, P(x \mid \textbf{e})$, and equating the two expressions,

$$
P(y \mid x, \textbf{e})\, P(x \mid \textbf{e}) = P(x \mid y, \textbf{e})\, P(y \mid \textbf{e}).
$$

Dividing by $P(x \mid \textbf{e}) > 0$ gives the conditionalized Bayes' rule

$$
P(y \mid x, \textbf{e}) = \frac{P(x \mid y, \textbf{e})\, P(y \mid \textbf{e})}{P(x \mid \textbf{e})},
$$

which, holding for all values, is $\textbf{P}(Y \mid X, \textbf{e}) = \textbf{P}(X \mid Y, \textbf{e})\, \textbf{P}(Y \mid \textbf{e}) / \textbf{P}(X \mid \textbf{e})$.
