The full joint distribution of Figure 13.3 is

| | $toothache, catch$ | $toothache, \lnot catch$ | $\lnot toothache, catch$ | $\lnot toothache, \lnot catch$ |
|---|---|---|---|---|
| $cavity$ | 0.108 | 0.012 | 0.072 | 0.008 |
| $\lnot cavity$ | 0.016 | 0.064 | 0.144 | 0.576 |

and each probability is obtained by summing the entries in which the event holds.

**a.** $P(toothache) = 0.108 + 0.012 + 0.016 + 0.064 = 0.2$.

**b.** $P(cavity) = 0.108 + 0.012 + 0.072 + 0.008 = 0.2$, hence $\textbf{P}(Cavity) = \langle 0.2, 0.8 \rangle$.

**c.** $P(toothache \mid cavity) = P(toothache \land cavity) / P(cavity) = (0.108 + 0.012)/0.2 = 0.6$, hence $\textbf{P}(Toothache \mid cavity) = \langle 0.6, 0.4 \rangle$.

**d.** The event $toothache \lor catch$ holds in the first three columns. Summing them gives $P(cavity \land (toothache \lor catch)) = 0.108 + 0.012 + 0.072 = 0.192$ and $P(\lnot cavity \land (toothache \lor catch)) = 0.016 + 0.064 + 0.144 = 0.224$, whose sum is $P(toothache \lor catch) = 0.416$; normalizing,

$$\textbf{P}(Cavity \mid toothache \lor catch) = \langle 0.192, 0.224 \rangle / 0.416 \approx \langle 0.4615, 0.5385 \rangle.$$
