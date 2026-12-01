Let $v$ be "the person carries the virus", with $P(v) = 0.01$. By Bayes' rule, a positive result of test A gives

$$P(v \mid a) = \frac{P(a \mid v) P(v)}{P(a \mid v) P(v) + P(a \mid \lnot v) P(\lnot v)} = \frac{0.95 \cdot 0.01}{0.95 \cdot 0.01 + 0.10 \cdot 0.99} = \frac{0.0095}{0.1085} \approx 0.0876,$$

and a positive result of test B gives

$$P(v \mid b) = \frac{0.90 \cdot 0.01}{0.90 \cdot 0.01 + 0.05 \cdot 0.99} = \frac{0.009}{0.0585} \approx 0.1538.$$

Hence a positive result of test B is more indicative of the virus, although test A detects it more often. Since the virus is rare, most positive results come from the 99% of people who do not carry it, and the posterior depends mostly on the false positive rate: the ratio of the posterior odds to the prior odds is the likelihood ratio $P(+ \mid v)/P(+ \mid \lnot v)$, which is $0.95/0.10 = 9.5$ for A and $0.90/0.05 = 18$ for B.
