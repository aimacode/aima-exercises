The game environment of Chapter 5 gives a reward only when the game ends: the utility of the final state for the first player ($+1$ for a win of X, $-1$ for a win of O, 0 for a draw) and 0 after every other move. The two agents share one linear evaluation function $\hat U_\theta(s) = \sum_i \theta_i f_i(s)$, which estimates the utility of $s$ for X (and which O minimizes). Each agent moves greedily on $\hat U_\theta$ of the successor states, or at random with probability $\epsilon = 0.1$, which keeps the self-play from repeating the same game. After each move from $s$ to $s'$ the shared weights take the generalized TD step (with $\gamma = 1$)

$$\theta_i \leftarrow \theta_i + \alpha\,\big(R(s) + \hat U_\theta(s') - \hat U_\theta(s)\big)\,f_i(s)\ ,$$

where $\hat U_\theta(s')$ is replaced by the true utility when $s'$ is terminal; this is `td_self_play` in aima-python. For tic-tac-toe I used 8 features, computed from the 8 lines of the board. The first two, $f_1$ and $f_2$, count the lines holding one X and no O, and one O and no X; $f_3$ and $f_4$ indicate whether X or O holds the center. The last four, $f_5, \dots, f_8$, count the lines holding two X and no O, and two O and no X, separately when X and when O is to move, since a pair of the player to move wins at once while a pair of the other player only forces a block.

After 1500 games of self-play with $\alpha = 0.02$ (seed 9 of Python's `random`) the weights are about

$$\theta = (0.023,\ 0.053,\ 0.478,\ -0.255,\ 0.389,\ -0.099,\ 0.053,\ -1.212)\ ,$$

which agree with the elementary knowledge of the game. The center weighs about $+0.48$ for X and $-0.26$ for O, and a pair of the player to move $+0.39$ for X and $-1.21$ for O; a pair of the player who is not to move weighs little ($-0.10$ and $+0.05$), since it is blocked at once. In this run the single marks $f_1$ and $f_2$ get small weights of the same sign, which is arguably noise. I tested the learned function inside an alpha-beta search cut off after 2 plies, in 100 games as X and 100 games as O against a player that moves at random. As a comparison I used the same search on the untrained function $\theta = 0$, which sees only the terminal states within the horizon:

| player | as X: won / drawn / lost | as O: won / drawn / lost |
|---|---|---|
| learned $\theta$ | 98 / 2 / 0 | 93 / 7 / 0 |
| $\theta = 0$ | 88 / 8 / 4 | 74 / 19 / 7 |

The learned evaluation never loses, while the untrained one loses 11 of the 200 games; hence, the TD updates of self-play have taught the agents the value of the center and of the open pairs. Tic-tac-toe is of course small enough to be solved exactly, and in richer games the choice of the features (and of their number) becomes the hard part of the method, as for backgammon in the chapter.
