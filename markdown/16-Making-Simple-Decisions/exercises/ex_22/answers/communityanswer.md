**a.** All costs are in millions of dollars over the life of the airport (say 20 years). The variables and their domains are:
- $AirportSite \in \{S_1, S_2, S_3\}$: $S_1$ close to the city (cheap to build and to reach, many residents around), $S_2$ suburban, $S_3$ remote (few residents, difficult terrain).
- $AirTraffic \in \{100, 200, 300\}$ thousand flights per year, with probabilities $0.3, 0.5, 0.2$.
- $Litigation \in \{none, major\}$, with probabilities $0.7, 0.3$.
- $Construction \in \{normal, difficult\}$, with probabilities $0.8, 0.2$.
- $Deaths \in \{0, 150\}$ (no crash, or one crash with 150 deaths): $P(Deaths=150 \mid site, traffic) = r_{site}\times traffic/100$, with $r = 0.04, 0.05, 0.06$ for $S_1, S_2, S_3$ (the remote site has worse weather and approaches).
- $Noise$, the number of residents (in thousands) seriously affected, a deterministic function $Noise = n_{site}\times traffic/100$, with $n = 30, 8, 1$.
- $Cost = base_{site} + l_{site}[Litigation=major] + c_{site}[Construction=difficult]$, with

| site | $base$ | $l$ (litigation) | $c$ (construction) |
|:-:|:-:|:-:|:-:|
| $S_1$ | 1800 | 600 | 200 |
| $S_2$ | 2300 | 300 | 300 |
| $S_3$ | 2600 | 100 | 1000 |

The utility is additive and linear in money:

$$U = -(Cost + 10\cdot Deaths + 10\cdot Noise),$$

i.e., a value of a statistical life of 10 million dollars and 10,000 dollars of compensation for each seriously affected resident. (A risk-averse utility could be used instead; linearity keeps the computation simple, since then only expected values matter.)

**b.** With $E[traffic]=190$, the expected cost, deaths and noise of each site give

| site | $E[Cost]$ | $10\,E[Deaths]$ | $10\,E[Noise]$ | $EU$ |
|:-:|:-:|:-:|:-:|:-:|
| $S_1$ | 2020 | 114 | 570 | $-2704$ |
| $S_2$ | 2450 | 142.5 | 152 | $-2744.5$ |
| $S_3$ | 2830 | 171 | 19 | $-3020$ |

e.g., for $S_1$: $E[Cost] = 1800 + 0.3\times600 + 0.2\times200 = 2020$, $E[Deaths] = 0.04\times1.9\times150 = 11.4$, $E[Noise] = 30\times1.9 = 57$. The best decision is $S_1$, narrowly ahead of $S_2$.

**c.** Halving the noise per aircraft halves the noise term: the expected utilities become $-2419$, $-2668.5$, $-3010.5$, so $S_1$ remains the choice, now by a wide margin. Quieter aircraft favor the site near the city, which was penalized only by its noise.

**d.** Tripling the weight of noise (30 instead of 10 per thousand residents) gives $-3844$, $-3048.5$, $-3058$: the best site becomes $S_2$, and $S_3$ is now almost as good; the site near the city is the worst.

**e.** The value of perfect information about a variable $V$ is $VPI(V) = \sum_v P(v)\,\max_{site} EU(site \mid v) - \max_{site} EU(site)$. In the base model:
- $AirTraffic$: with 100 or 200 thousand flights the best site is still $S_1$ (EU $-2380$ and $-2740$), but with 300 it is $S_2$ ($-2915$ against $-3100$ for $S_1$). So $VPI = 0.3(-2380)+0.5(-2740)+0.2(-2915) - (-2704) = 37$.
- $Litigation$: with no litigation $S_1$ is best ($-2524$), with major litigation $S_2$ is best ($-2954.5$ against $-3124$). So $VPI = 0.7(-2524)+0.3(-2954.5)+2704 = 50.85$.
- $Construction$: $S_1$ is best in both cases ($-2664$ and $-2864$), so $VPI = 0$: knowing the construction conditions would not change the decision.

So a study of future traffic would be worth up to 37 million and an assessment of the litigation risk up to about 51 million, while a geological survey is worth nothing at this point. The VPIs depend on the model: with the tripled weight of noise of part (d), where the three sites are closer, they become 46, 39.15 and 104.4 respectively, and the survey becomes the most valuable, because a difficult construction would rule out the remote site $S_3$. With halved noise all three VPIs are 0, since $S_1$ is best whatever happens.
