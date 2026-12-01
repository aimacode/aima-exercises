Each of the 64 combinations of symbols has probability $1/64$.

**a.** The winning combinations, with their probabilities, are: BAR/BAR/BAR, BELL/BELL/BELL, LEMON/LEMON/LEMON and CHERRY/CHERRY/CHERRY, $1/64$ each; CHERRY/CHERRY/(not CHERRY), $\frac{1}{4} \cdot \frac{1}{4} \cdot \frac{3}{4} = 3/64$; CHERRY/(not CHERRY)/?, $\frac{1}{4} \cdot \frac{3}{4} = 12/64$ (the payout rules are read so that each combination gets the largest payout that applies). The expected return per coin is

$$
\frac{21 + 16 + 5 + 3}{64} + 2 \cdot \frac{3}{64} + 1 \cdot \frac{12}{64} = \frac{45 + 6 + 12}{64} = \frac{63}{64} \approx 0.984,
$$

i.e., a payback of about 98.4%.

**b.** The probability that a play returns some coins is $(4 + 3 + 12)/64 = 19/64 \approx 0.297$. If "win" means a net gain, the 12 combinations that return exactly the coin played are excluded, and the probability is $7/64 \approx 0.109$.

**c.** Let $T$ be the number of plays until the 8 coins are gone. Since each play changes the number of coins by the payout minus 1, i.e., by $-1/64$ on average, and the number of coins can decrease only one at a time (so that it reaches exactly 0), Wald's identity gives $0 = 8 - E[T]/64$, i.e., the mean is exactly $E[T] = 512$ plays. The median is much smaller: computing the probability distribution of the number of coins after each play shows that the player is broke within 15 plays with probability about 0.514 (and within 14 plays with probability about 0.480), so the median is 15 plays. A simulation agrees with both values (with 20,000 runs, the median is 15, while the sample mean fluctuates around 500, because the distribution of $T$ has a long tail: the few runs in which the player hits big wins early can last hundreds of thousands of plays).
