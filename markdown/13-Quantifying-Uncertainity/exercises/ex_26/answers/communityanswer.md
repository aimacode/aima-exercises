Let $B$ be "the taxi is blue" and $LB$ "the taxi looks blue to the witness", with $P(lb \mid b) = P(\lnot lb \mid \lnot b) = 0.75$.

**a.** No. The testimony says that the taxi appeared blue, and Bayes' rule gives

$$P(b \mid lb) = \frac{0.75\, P(b)}{0.75\, P(b) + 0.25\,(1 - P(b))},$$

which depends on the prior probability $P(b)$ of a blue taxi; without it the most likely color cannot be computed. If (and only if) one assumes that the two colors are equally likely, then $P(b \mid lb) = 0.75$ and blue is more likely.

**b.** With $P(b) = 0.1$,

$$P(b \mid lb) = \frac{0.75 \cdot 0.1}{0.75 \cdot 0.1 + 0.25 \cdot 0.9} = \frac{0.075}{0.3} = 0.25,$$

so, although the witness swears that the taxi was blue, the taxi is green with probability 0.75: there are so many green taxis that a green taxi mistaken for blue is three times more likely than a blue taxi seen correctly.
