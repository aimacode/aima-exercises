**1.** The network has
- a decision node $Test$, whether to run $t_1$;
- a chance node $Quality(c_1)$, with values $q^+$ and $q^-$;
- a chance node $Pass(c_1,t_1)$ with parents $Quality(c_1)$ and $Test$ (if the test is not run, its outcome carries no information);
- a decision node $Buy(c_1)$ with informational arcs from $Test$ and $Pass(c_1,t_1)$, since the buyer decides after seeing the outcome of the test;
- a utility node $U$ with parents $Quality(c_1)$, $Buy(c_1)$ and $Test$ (the price of the test).

**2.** If the car is in good shape the buyer pays 1500 for a car whose value is 2000, a gain of 500; if it is in bad shape its value is $2000 - 700 = 1300$, a loss of 200. Not buying gains 0. So

$$EU(buy) = 0.7\times 500 + 0.3\times(-200) = 290\ ,$$

and without a test the buyer should buy, with an expected net gain of 290 dollars.

**3.** The probability that the car passes is

$$P(pass) = 0.8\times 0.7 + 0.35\times 0.3 = 0.665\ ,\qquad P(fail) = 0.335\ ,$$

and by Bayes' theorem

$$P(q^+|pass) = \frac{0.8\times 0.7}{0.665} \approx 0.8421\ ,\qquad P(q^-|pass) \approx 0.1579\ ,$$

$$P(q^+|fail) = \frac{0.2\times 0.7}{0.335} \approx 0.4179\ ,\qquad P(q^-|fail) \approx 0.5821\ .$$

**4.** After a pass, $EU(buy|pass) = (0.56\times 500 - 0.105\times 200)/0.665 = 259/0.665 \approx 389.47$, against 0 for not buying, so the buyer buys. After a fail, $EU(buy|fail) = (0.14\times 500 - 0.195\times 200)/0.335 = 31/0.335 \approx 92.54$, still positive, so the buyer buys in this case too. (These utilities do not include the 50 dollars of the test, which have been spent either way.)

**5.** Since the decision is to buy whatever the outcome of the test, the test cannot change it:

$$VPI(Pass) = 0.665\times 389.47 + 0.335\times 92.54 - 290 = 259 + 31 - 290 = 0\ .$$

The value of the information is 0, less than its cost of 50 dollars, and therefore the optimal conditional plan is not to test and to buy $c_1$, for an expected net gain of 290 (testing and then buying in both cases would give $290 - 50 = 240$). The test would have a positive value only if a failure made the expected gain of buying negative, i.e., if $P(q^+|fail)$ dropped below $200/700 \approx 0.286$.
