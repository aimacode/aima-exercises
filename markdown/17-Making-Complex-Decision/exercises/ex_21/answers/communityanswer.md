With the payoffs of the book (each player gets $-1$ if both refuse, $-5$ if both testify, and 0 or $-10$ if one testifies and the other refuses), and with both players committed to perpetual punishment, the two choices in the current round give the following streams of payoffs, where the round $t$ steps ahead is played with probability $X^t$.

- Refusing keeps both players refusing in all future rounds, which gives $\sum_{t\ge 0}X^t\cdot(-1) = -\dfrac{1}{1-X}$.
- Testifying gives 0 in the current round, after which both players testify forever, which gives $0 + \sum_{t\ge 1}X^t\cdot(-5) = -\dfrac{5X}{1-X}$.

For $X = 0.2$ refusing gives $-1/0.8 = -1.25$ and testifying gives $-5\cdot 0.2/0.8 = -1.25$: the two choices have the same expected payoff. For $X = 0.05$ refusing gives $-1/0.95 \approx -1.053$ and testifying gives $-0.25/0.95 \approx -0.263$; hence, testifying is better: the punishment is too unlikely to be suffered to deter the deviation.

In general testifying is at least as good as refusing when $-5X/(1-X) \ge -1/(1-X)$, i.e., when $5X \le 1$; the two choices give the same expected payoff exactly at $X = 0.2$, perpetual punishment deters a deviation (and is thus an equilibrium) for $X > 0.2$, and does not for $X < 0.2$. This threshold is the ratio between the gain of deviating once (1 year, from $-1$ to 0) and the loss in each later round (4 years, from $-1$ to $-5$), weighed by the probability of meeting again: the deviation pays when $1 > 4X/(1-X)$, which is again $X < 0.2$.
