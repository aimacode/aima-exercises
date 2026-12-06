As in two-finger Morra, the two players $E$ and $O$ show at the same time one, two or three fingers; if the total $f$ is even $E$ collects $f$ dollars from $O$, and if it is odd $O$ collects $f$ dollars from $E$. The payoff matrix for $E$ (rows: fingers of $E$, columns: fingers of $O$) is

$$
\begin{array}{c|ccc}
 & 1 & 2 & 3 \\ \hline
1 & +2 & -3 & +4 \\
2 & -3 & +4 & -5 \\
3 & +4 & -5 & +6
\end{array}
$$

which has no saddle point (the best payoff that $E$ can guarantee with a pure strategy is $-3$, the smallest loss that $O$ can guarantee is 4), and therefore the solution is in mixed strategies.

Let $E$ play $[p_1 : one;\ p_2 : two;\ p_3 : three]$. If the expected payoff of $E$ is the same against the three pure strategies of $O$, one has

$$2p_1 - 3p_2 + 4p_3 = -3p_1 + 4p_2 - 5p_3 = 4p_1 - 5p_2 + 6p_3 , \qquad p_1 + p_2 + p_3 = 1 ,$$

whose solution is $p = (1/4, 1/2, 1/4)$, with common value $2/4 - 3/2 + 4/4 = 0$. Since the matrix is symmetric, the same reasoning gives the strategy $(1/4, 1/2, 1/4)$ for $O$, which holds $E$ to 0 against each of its rows; hence, by the minimax theorem, both strategies are optimal and the value of the game is 0, i.e., three-finger Morra is fair. Solving the linear program of the row player (and that of the column player) by `solve_zero_sum_game` gives the same value and strategies.

Furthermore, these optimal strategies are unique. In fact, the first and third columns sum to $-2$ times the second one ($(2,-3,4) + (4,-5,6) = -2\,(-3,4,-5)$), and therefore for any mixed strategy $p$ of $E$ the three expected payoffs $v_1, v_2, v_3$ satisfy $v_1 + v_3 = -2 v_2$. If all of them were nonnegative they would all be 0, and the two equations $v_1 = v_2 = 0$ together with $\sum_i p_i = 1$ have the single solution above. By symmetry, this also holds for $O$.
