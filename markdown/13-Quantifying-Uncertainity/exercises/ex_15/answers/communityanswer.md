The three forms are $P(a \mid b) = P(a)$, $P(b \mid a) = P(b)$ and $P(a \land b) = P(a) P(b)$, where the first requires $P(b) > 0$ and the second $P(a) > 0$ for the conditional probabilities to be defined; we assume both (for distributions, the equations are required for every pair of values, and the argument below applies to each pair). The proofs use only the product rule, $P(a \land b) = P(a \mid b) P(b) = P(b \mid a) P(a)$.

- From $P(a \mid b) = P(a)$: $P(a \land b) = P(a \mid b) P(b) = P(a) P(b)$.
- From $P(a \land b) = P(a) P(b)$: $P(b \mid a) = P(a \land b)/P(a) = P(a) P(b)/P(a) = P(b)$.
- From $P(b \mid a) = P(b)$: $P(a \mid b) = P(a \land b)/P(b) = P(b \mid a) P(a)/P(b) = P(b) P(a)/P(b) = P(a)$.

The three implications form a cycle, and therefore the three forms are equivalent.
