Let $U$ be the utility of Alex for money, with amounts in dollars. Game 1 is the lottery $L_1 = [0.5, 100; 0.5, 0]$, and Game 2, whose two flips give 100 with probability 1/4, 50 with probability 1/2 and 0 with probability 1/4, is the lottery $L_2 = [0.25, 100; 0.5, 50; 0.25, 0]$. Preferring Game 2 means $EU(L_2) > EU(L_1)$, i.e.,

$$0.25U(100) + 0.5U(50) + 0.25U(0) > 0.5U(100) + 0.5U(0)\ ,$$

which, after subtracting $0.25U(100)+0.25U(0)$ from both sides and multiplying by 2, is equivalent to

$$U(50) > \tfrac{1}{2}U(100) + \tfrac{1}{2}U(0) = EU(L_1)\ .$$

The expected monetary value of Game 1 is exactly 50. Hence, the inequality means that Alex prefers the sure amount $EMV(L_1)$ to the lottery $L_1$ itself, $U(EMV(L_1)) > EU(L_1)$, which is the definition of risk aversion; equivalently, the certainty equivalent of Game 1 is below 50, since $U$ is increasing. In terms of the shape of $U$, the point $(50, U(50))$ lies strictly above the chord joining $(0,U(0))$ and $(100,U(100))$, as for a strictly concave function. Since the two games have the same expected value, 50, and Game 2 only has a smaller spread (variance 1250 against 2500), a risk-neutral Alex would be indifferent and a risk-seeking one would prefer Game 1. Hence, the preference for Game 2 shows risk aversion, at least for the lotteries over $[0, 100]$ that the two games involve.
