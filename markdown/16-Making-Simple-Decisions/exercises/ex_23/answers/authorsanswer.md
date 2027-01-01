This question is a simple exercise in sequential decision making, and helps in making the transition to Chapter 17. It also emphasizes the point that the value of information is computed by examining the *conditional* plan formed by determining the best action for each possible outcome of the test. It may be useful to introduce "decision trees" (as the term is used in the decision analysis literature) to organize the information in this question. (See Pearl (1988), Chapter 6.) Each part of the question analyzes some aspect of the tree. Incidentally, the question assumes that utility and monetary value coincide, and ignores the transaction costs involved in buying and selling.

1.  The decision network is shown in the figure below.

    ![A decision network for the car-buying problem.](https://aimacode.github.io/aima-exercises/figures/car-vpi.svg)

2.  The expected net gain in dollars is

    $$P(q^+)(2000-1500) + P(q^-)(2000-2200) = 0.7\times 500 + 0.3 \times (-200) = 290$$

3.  The question could probably have been stated better: Bayes' theorem is used to compute $P(q^+|Pass)$, etc., whereas conditionalization is sufficient to compute $P(Pass)$.

    $$\begin{array}{lll} P(Pass) = P(Pass|q^+)P(q^+) + P(Pass|q^-)P(q^-)\\ \qquad = 0.8\times 0.7 + 0.35 \times 0.3 = 0.665 \end{array}$$

    Using Bayes' theorem:

    $$\begin{aligned} P(q^+ | Pass) & = \frac{P(Pass|q^+)P(q^+)}{P(Pass)} = \frac{0.8 \times 0.7}{0.665} \approx 0.8421\\ P(q^- | Pass) & \approx 1-0.8421 = 0.1579\\ P(q^+ | \lnot Pass) & = \frac{P(\lnot Pass|q^+)P(q^+)}{P(\lnot Pass)} = \frac{0.2 \times 0.7}{0.335} \approx 0.4179\\ P(q^- | \lnot Pass) &\approx 1-0.4179 = 0.5821 \end{aligned}$$

4.  If the car passes the test, the expected value of buying is

    $$\begin{aligned} & P(q^+|Pass)(2000-1500) + P(q^-|Pass)(2000-2200) \\ & \quad = 0.8421\times 500 + 0.1579 \times (-200) = 389.47 \end{aligned}$$

    Thus buying is the best decision given a pass. If the car fails the test, the expected value of buying is

    $$\begin{aligned} & P(q^+|\lnot Pass)(2000-1500) + P(q^-|\lnot Pass)(2000-2200) \\ & \quad = 0.4179\times 500 + 0.5821 \times (-200) = 92.53 \end{aligned}$$

    Buying is again the best decision.

5.  Since the action is the same for both outcomes of the test, the test itself is worthless (if it is the only possible test) and the optimal plan is simply to buy the car without the test. (This is a trivial conditional plan.) For the test to be worthwhile, it would need to be more discriminating in order to reduce the probability $P(q^+|\lnot Pass)$. The test would also be worthwhile if the market value of the car were less, or if the cost of repairs were more.

    An interesting additional exercise is to prove the general proposition that if $\alpha$ is the best action for all the outcomes of a test then it must be the best action in the absence of the test outcome.
