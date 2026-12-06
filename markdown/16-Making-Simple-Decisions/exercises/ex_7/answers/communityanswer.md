**1.** Networks (ii) and (iii). In this problem $Wrapper$ and $Shape$ are not independent of each other (a red wrapper makes strawberry more likely, hence a round shape more likely), while network (i) asserts that they are marginally independent, since they are two parents with no common ancestor. Network (ii) is fully connected, and therefore it can represent any joint distribution over the three variables. Network (iii) asserts that $Wrapper$ and $Shape$ are conditionally independent given $Flavor$, which holds here because the trimming machine and the wrapping machine make their random choices separately, each depending only on the flavor.

**2.** Network (iii), which follows the causal order of the production line (the flavor is decided first, and shape and wrapper are then chosen given the flavor). It also needs only 5 numbers ($P(strawberry)$ and two entries for each of $Shape$ and $Wrapper$) against the 7 of network (ii), and these are the numbers given in the text.

**3.** Yes. In network (i) $Wrapper$ and $Shape$ have no parents and $Flavor$ is not observed, so the network asserts that they are independent, i.e., ${\textbf{P}}(Wrapper|Shape) = {\textbf{P}}(Wrapper)$; this is why network (i) cannot represent this problem.

**4.** Summing over the flavor in network (iii):

$$P(red) = P(red|strawberry)P(strawberry) + P(red|anchovy)P(anchovy) = 0.8\times 0.7 + 0.1\times 0.3 = 0.59\ .$$

**5.** With $Shape$ and $Wrapper$ independent given $Flavor$,

$$P(strawberry|round,red) = \frac{0.7\times 0.8\times 0.8}{0.7\times 0.8\times 0.8 + 0.3\times 0.1\times 0.1} = \frac{0.448}{0.451} \approx 0.9933\ .$$

**6.** For a risk-neutral buyer the value of the box is the expected value of its content, $0.7s + 0.3a$.

**7.** The same, at least for risk-neutral traders. A wrapped candy with a red wrapper has value $(0.56s + 0.03a)/0.59$ and one with a brown wrapper $(0.14s + 0.27a)/0.41$; before opening, the box contains a red candy with probability 0.59 and a brown one with probability 0.41, so its value is

$$0.59\cdot\frac{0.56s + 0.03a}{0.59} + 0.41\cdot\frac{0.14s + 0.27a}{0.41} = 0.7s + 0.3a\ ,$$

as before. Whatever the market can observe of the candy (wrapper, and shape if it shows through the wrapper), the expected value of the posterior expected value is the prior expected value. A risk-averse buyer, however, may value the unopened box differently from the wrapped candy, since the wrapper reduces the uncertainty before the trade.
