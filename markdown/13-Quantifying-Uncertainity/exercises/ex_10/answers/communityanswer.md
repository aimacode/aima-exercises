A fair split gives each player the fraction of the pot equal to its probability of winning if the game were continued. With $E$ leading 4–2 and 7 points needed, $E$ needs 3 more points and $O$ needs 5; each roll gives a point to $E$ or to $O$ with probability $1/2$. The game would certainly be decided within $3 + 5 - 1 = 7$ further rolls, and $E$ wins if and only if it gets at least 3 of these 7 points (one may imagine that all 7 rolls are made even if the game is decided earlier, which does not change the winner). Hence

$$
P(E \text{ wins}) = \sum_{k=3}^{7} \binom{7}{k} \frac{1}{2^{7}} = \frac{35 + 35 + 21 + 7 + 1}{128} = \frac{99}{128} \approx 0.773,
$$

and $E$ should receive $99/128$ of the pot and $O$ the remaining $29/128$.

In general, if $E$ needs $a$ more points and $O$ needs $b$, and $E$ wins each roll with probability $p$ (here $p = 1/2$), then

$$
P(E \text{ wins}) = \sum_{k=a}^{a+b-1} \binom{a+b-1}{k} p^{k} (1-p)^{a+b-1-k},
$$

which for $p = 1/2$ is $2^{-(a+b-1)} \sum_{k=a}^{a+b-1} \binom{a+b-1}{k}$, and the pot is split in the ratio $P(E \text{ wins}) : 1 - P(E \text{ wins})$.
