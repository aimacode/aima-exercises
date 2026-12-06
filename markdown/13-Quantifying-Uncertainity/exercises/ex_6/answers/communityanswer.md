The equation to prove is

$$P(a \lor b) = P(a) + P(b) - P(a \land b),$$

and the starting points are the axioms $0 \leq P(\omega) \leq 1$, $\sum_{\omega \in \Omega} P(\omega) = 1$, and the definition $P(\phi) = \sum_{\omega \in \phi} P(\omega)$ of the probability of a proposition as the sum over the worlds in which it holds.

The worlds in which $a \lor b$ holds split into three disjoint sets: those where $a \land b$ holds, those where $a \land \lnot b$ holds, and those where $\lnot a \land b$ holds. Hence

$$P(a \lor b) = \sum_{\omega \in a \land b} P(\omega) + \sum_{\omega \in a \land \lnot b} P(\omega) + \sum_{\omega \in \lnot a \land b} P(\omega).$$

In the same way the worlds of $a$ split into those of $a \land b$ and of $a \land \lnot b$, and those of $b$ into those of $a \land b$ and of $\lnot a \land b$, so

$$P(a) + P(b) = 2\sum_{\omega \in a \land b} P(\omega) + \sum_{\omega \in a \land \lnot b} P(\omega) + \sum_{\omega \in \lnot a \land b} P(\omega) = P(a \lor b) + P(a \land b),$$

which is the claim.
