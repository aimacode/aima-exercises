**a.** Before the rule change every game distributed 2 points in total (2 and 0 for a win and a loss, 1 and 1 for a tie). Thus, hockey was a constant-sum game, which is strategically equivalent to a zero-sum game (subtracting 1 from each payoff makes it zero-sum without changing any preference). After the change a game decided in overtime distributes 3 points (2 to the winner and 1 to the loser), while the other games still distribute 2. This total depends on how the game ends, and hence hockey is no longer constant-sum, and the two teams have a common interest in reaching overtime.

**b.** For the home team, regulation gives 2 points with probability $p$ and 0 with probability $0.78-p$, while overtime (probability 0.22) gives 2 points with probability $q$, 1 point for an overtime loss with probability $0.9-q$, and 1 point for a tie with probability 0.1; hence

$$E_H = 2p + 0.22\left(2q + (0.9-q) + 0.1\right) = 2p + 0.22(1+q)\ .$$

For the visiting team, regulation gives 2 points with probability $0.78-p$, and overtime gives 2 points with probability $0.9-q$, 1 point for an overtime loss with probability $q$ and 1 point for a tie with probability 0.1; hence

$$E_V = 2(0.78-p) + 0.22\left(2(0.9-q) + q + 0.1\right) = 1.56 - 2p + 0.22(1.9-q)\ .$$

As a check, $E_H + E_V = 2 + 0.22\cdot 0.9 = 2.198$: each game gives 2 points, plus 1 for each game decided in overtime.

**c.** Under the pact the game reaches overtime with probability 1, and the expected points become $1+q$ for the home team and $1.9-q$ for the visiting team. The pact is rational for both teams if each expects more points with it than without it:

$$1 + q > 2p + 0.22(1+q) \iff p < 0.39(1+q)\ ,$$

$$1.9 - q > 1.56 - 2p + 0.22(1.9-q) \iff p > 0.039 + 0.39q\ .$$

Both conditions hold when $0.039 + 0.39q < p < 0.39 + 0.39q$, an interval of width 0.351 that contains the cases of evenly matched teams (e.g., $p = 0.39$ and $q = 0.45$, for which the bounds are 0.21 and 0.57); the pact is rejected only when one team is much stronger in regulation than its overtime chances suggest. This is the effect of part (a): the pact raises the total expected points from $2.198$ to $2.9$ (all games give 3 points, the overtime ties aside), and for most values of $p$ and $q$ both teams get a share of the gain.

**d.** If the teams had simply played more aggressively in overtime, as the league intended, the fraction of overtime games decided by a goal would have risen with no reason for the number of games reaching overtime to change. In fact, the increase in the number of overtime games suggests instead that, late in regulation, tied teams played more conservatively to secure the point that overtime now guarantees, which is the behavior of part (c) adopted tacitly, without an explicit pact. Such evidence is only suggestive, since the change of 3.6% may also be due to other causes (other rule changes, the variance between seasons), but it is in the direction that the analysis of the new rule predicts.
