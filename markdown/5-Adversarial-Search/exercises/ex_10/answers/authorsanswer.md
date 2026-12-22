**a.** An upper bound on the number of terminal nodes is $N!$, one for each ordering of squares, so an upper bound on the total number of nodes is $\sum_{k=0}^{N} N!/(N-k)! = N!\sum_{j=0}^{N} 1/j! \lt e\cdot N!$ (there are $N!/(N-k)!$ sequences of $k$ moves). This is not much bigger than $N!$ itself as the factorial function grows superexponentially. This is an overestimate because some games will end early when a winning position is filled.

This count doesn't take into account transpositions. An upper bound on the number of distinct game states is $3^N$, as each square is either empty or filled by one of the two players. Note that we can determine who is to play just from looking at the board.

**b.** In this case no games terminate early, and there are $N!$ different games ending in a draw. So ignoring repeated states, we have exactly $\sum_{k=0}^{N} N!/(N-k)!$ nodes.

At the end of the game the squares are divided between the two players: $\lceil N/2\rceil$ to the first player and $\lfloor N/2\rfloor$ to the second. Thus, a good lower bound on the number of distinct states is ${N \choose \lceil N/2 \rceil}$, the number of distinct terminal states.

**c.** For a state $s$, let $X(s)$ be the number of winning positions containing no $O$'s and $O(s)$ the number of winning positions containing no $X$'s. One evaluation function is then $\mathit{Eval}(s) = X(s) - O(s)$. Notice that empty winning positions cancel out in the evaluation function.

Alternatively, we might weight potential winning positions by how close they are to completion.

**d.** Using the upper bound of $N!$ from (a), it takes $100 N N!$ instructions. At 2GHz we have 2 billion instructions per second (roughly speaking), so solve for the largest $N$ using at most this many instructions. For one second we get $N=9$, for one minute $N=11$, and for one hour $N=12$.
