From the description, $P(strawberry)=0.75$, $P(round \mid strawberry)=0.7$, $P(red \mid strawberry)=0.7$, $P(round \mid anchovy)=0.1$, $P(red \mid anchovy)=0.1$, and since shape and wrapper are chosen by independent random processes once the flavor is fixed, $Wrapper$ and $Shape$ are conditionally independent given $Flavor$.

**a.** Networks (ii) and (iii). Network (iii) encodes exactly the true independence ($Wrapper$ and $Shape$ independent given $Flavor$). Network (ii) is fully connected, so it asserts no independence and can represent any joint distribution over the three variables. Network (i) asserts that $Wrapper$ and $Shape$ are independent when $Flavor$ is not observed, which is false: both are correlated with the flavor and hence with each other (e.g., $P(red \mid round) = 0.37/0.55 \approx 0.67$, while $P(red)=0.55$).

**b.** Network (iii): it is causal (the flavor determines the probabilities of the shape and of the wrapper), it is the smallest (5 numbers, against 7 for (ii)), and its numbers are exactly the ones given in the problem.

**c.** Yes. In (i) $Wrapper$ and $Shape$ are both roots, with no path between them except through their common child $Flavor$, which is unobserved; so the network asserts $\mathbf{P}(Wrapper \mid Shape)=\mathbf{P}(Wrapper)$ (and this is why it is wrong).

**d.**

$$P(red) = P(red \mid strawberry)P(strawberry) + P(red \mid anchovy)P(anchovy) = 0.7\times0.75 + 0.1\times0.25 = 0.55.$$

**e.**

$$P(strawberry \mid round, red) = \frac{0.75\times0.7\times0.7}{0.75\times0.7\times0.7 + 0.25\times0.1\times0.1} = \frac{0.3675}{0.3675+0.0025} = \frac{0.3675}{0.37} \approx 0.993.$$

**f.** For a risk-neutral buyer the value of an unopened box is its expected value,

$$0.75\,s + 0.25\,a,$$

and in general the box is worth the certainty equivalent of the lottery $[0.75, s;\ 0.25, a]$, i.e., the amount $x$ such that $U(x) = 0.75\,U(s) + 0.25\,U(a)$.

**g.** The same (for a risk-neutral market). A wrapped candy is worth its expected value given its wrapper: a red one is strawberry with probability $0.525/0.55$ and a brown one with probability $0.225/0.45 = 0.5$, so

$$V(red) = \tfrac{0.525}{0.55}s + \tfrac{0.025}{0.55}a, \qquad V(brown) = 0.5\,s + 0.5\,a,$$

and the value of the unopened box is

$$0.55\,V(red) + 0.45\,V(brown) = 0.525s + 0.025a + 0.225s + 0.225a = 0.75\,s + 0.25\,a,$$

as before. Opening the box gives information (the wrapper), but in expectation information does not change the value of a lottery; it only matters when it allows a better decision, and here no decision depends on it. (This assumes risk neutrality; with risk-averse traders the answer depends on who bears the remaining uncertainty about the flavor, since a wrapped candy is still a lottery.)
