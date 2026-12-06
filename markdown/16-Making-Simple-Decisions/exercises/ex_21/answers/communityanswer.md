**a.** The decision node $B$ is a parent of both chance nodes, since the book makes mastery more likely and, the final being open-book, also helps to pass for a given level of mastery; $M$ is a parent of $P$, and the utility node $U$ has parents $B$ (the price of the book) and $P$ (the reward for passing):

```
   B -----> M
   | \      |
   |  \     v
   |   `--> P
   |        |
   v        v
   U <------'
```

i.e., the arcs are $B\rightarrow M$, $B\rightarrow P$, $M\rightarrow P$, $B\rightarrow U$ and $P\rightarrow U$, with $U(B,P) = -100\,[B] + 2000\,[P]$.

**b.** Summing out $M$ gives the probability of passing for each decision,

$$P(p \mid b) = 0.9\times0.9 + 0.1\times0.5 = 0.86, \qquad P(p \mid \lnot b) = 0.7\times0.8 + 0.3\times0.3 = 0.65,$$

and therefore

$$EU(b) = -100 + 2000\times0.86 = 1620, \qquad EU(\lnot b) = 2000\times0.65 = 1300.$$

**c.** Sam should buy the book, since its expected utility is higher by 320; in fact, buying it would still pay at any price below 420, which is the gain $2000\times(0.86-0.65)$ in the expected reward for passing.
