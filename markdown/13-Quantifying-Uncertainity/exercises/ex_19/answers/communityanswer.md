Let $d$ be "you have the disease" and $t$ "the test is positive", with $P(d) = 10^{-5}$, $P(t \mid d) = 0.99$ and $P(t \mid \lnot d) = 0.01$. By Bayes' rule,

$$P(d \mid t) = \frac{P(t \mid d) P(d)}{P(t \mid d) P(d) + P(t \mid \lnot d) P(\lnot d)} = \frac{0.99 \cdot 0.00001}{0.99 \cdot 0.00001 + 0.01 \cdot 0.99999} \approx 0.00099.$$

The chance that you have the disease is about 1 in 1000. It is good news that the disease is rare, since the posterior is roughly proportional to the prior when the prior is small: among $10^7$ people of your age, about 100 have the disease and 99 of them test positive, while about 100000 healthy people also test positive, so that a positive test comes from a sick person only about once in a thousand. With the disease ten times rarer than in Exercise 13.18 (where the posterior is about 0.0098), the posterior is ten times smaller.
