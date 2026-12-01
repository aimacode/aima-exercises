The full joint distribution of Figure 13.3 is

| | $toothache, catch$ | $toothache, \lnot catch$ | $\lnot toothache, catch$ | $\lnot toothache, \lnot catch$ |
|---|---|---|---|---|
| $cavity$ | 0.108 | 0.012 | 0.072 | 0.008 |
| $\lnot cavity$ | 0.016 | 0.064 | 0.144 | 0.576 |

and each probability is obtained by summing the entries in which the event holds.

**a.** $P(toothache) = 0.108 + 0.012 + 0.016 + 0.064 = 0.2$.

**b.** $P(catch) = 0.108 + 0.072 + 0.016 + 0.144 = 0.34$, hence $\textbf{P}(Catch) = \langle 0.34, 0.66 \rangle$.

**c.** $P(cavity \mid catch) = P(cavity \land catch)/P(catch) = (0.108 + 0.072)/0.34 = 0.18/0.34 \approx 0.5294$, hence $\textbf{P}(Cavity \mid catch) \approx \langle 0.5294, 0.4706 \rangle$.

**d.** The event $toothache \lor catch$ holds in the first three columns, which give $P(cavity \land (toothache \lor catch)) = 0.192$ and $P(\lnot cavity \land (toothache \lor catch)) = 0.224$; normalizing by their sum $0.416$,

$$\textbf{P}(Cavity \mid toothache \lor catch) \approx \langle 0.4615, 0.5385 \rangle.$$
