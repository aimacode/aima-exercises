

Consider an $(N+1) \times (N+1) \times (N+1)$ cubic gridworld. Luckily, all the cells are empty &ndash; there are no walls within the cube. For each cell, there is an action for each adjacent facing open cell (no corner movement), as well as an action <i>stay</i>. The actions all move into the corresponding cell with probability $p$ but stay with probability $1-p$. <i>Stay</i> always stays. The reward is always zero except when you enter the goal cell at $(N, N, N)$, in which case it is 1 and the game then ends. The discount is $0 \lt \gamma \lt 1$.<br>

1.  How many iterations $k$ of value iteration will there be before $V_k(0,0,0)$ becomes non-zero? If this will never happen, write <i>never</i>.<br>

2.  If and when $V_k(0,0,0)$ first becomes non-zero, what will it become? If this will never happen, write <i>never</i>.<br>

3.  What is $V^*(0,0,0)$? If it is undefined, write <i>undefined</i>.
