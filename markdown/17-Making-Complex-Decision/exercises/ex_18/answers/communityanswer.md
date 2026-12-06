Let $u_i(s_i, s_{-i})$ be the payoff of player $i$ when it plays $s_i$ and the others play the profile $s_{-i}$. A strategy $s_i^*$ is dominant for $i$ if it (weakly or strongly) dominates every other strategy of $i$, which implies in both cases that

$$u_i(s_i^*, s_{-i}) \ge u_i(s_i, s_{-i}) \quad \text{for all } s_i \text{ and all } s_{-i} ,$$

and a dominant strategy equilibrium is a profile $s^* = (s_1^*, \ldots, s_n^*)$ in which each $s_i^*$ is dominant.

**Dominant strategy equilibrium implies Nash equilibrium.** A profile $s^*$ is a Nash equilibrium if no player can gain by deviating unilaterally, i.e., if $u_i(s_i^*, s_{-i}^*) \ge u_i(s_i, s_{-i}^*)$ for all $i$ and $s_i$. This is the inequality above restricted to the single profile $s_{-i} = s_{-i}^*$ of the other players, and therefore it holds in a dominant strategy equilibrium: a dominant strategy is a best response to whatever the others do, and in particular to their equilibrium strategies. For instance, in the prisoner's dilemma $testify$ is strongly dominant for both players, and ($testify$, $testify$) is also the only Nash equilibrium of the game.

**A Nash equilibrium need not be a dominant strategy equilibrium.** In the coordination game

$$
\begin{array}{c|cc}
 & a & b \\ \hline
a & 2, 2 & 0, 0 \\
b & 0, 0 & 1, 1
\end{array}
$$

both $(a, a)$ and $(b, b)$ are Nash equilibria, since a player who deviates unilaterally goes from 2 (or 1) to 0. However, neither player has a dominant strategy, since $a$ is the best response to $a$ and $b$ is the best response to $b$, and therefore the game has no dominant strategy equilibrium at all. In general, a Nash equilibrium requires only that each strategy be a best response to the strategies actually played by the others, while a dominant strategy must be a best response to every possible choice of theirs, which is a much stronger requirement and is met in rather few games.
