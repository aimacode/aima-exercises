Let $d$ be "you have the disease" and $t$ "the test is positive", with $P(d) = 10^{-4}$, $P(t \mid d) = 0.99$ and $P(t \mid \lnot d) = 0.01$. By Bayes' rule,

$$P(d \mid t) = \frac{P(t \mid d) P(d)}{P(t \mid d) P(d) + P(t \mid \lnot d) P(\lnot d)} = \frac{0.99 \cdot 0.0001}{0.99 \cdot 0.0001 + 0.01 \cdot 0.9999} = \frac{0.000099}{0.010098} \approx 0.0098.$$

The chance that you have the disease is about 1%. It is good news that the disease is rare, since for a small prior the posterior is roughly proportional to it: among $10^6$ people of your age, about 100 have the disease and 99 of them test positive, while about 9999 of the healthy ones test positive as well, so that only about one positive test in a hundred comes from a sick person. (The posterior is still about 100 times the prior, so a second, independent test would be advisable.)
