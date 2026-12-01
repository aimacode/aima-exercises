**a.** A node at depth $k$ corresponds to a sequence of $k$ distinct squares (the moves made so far, in order), and there are $N!/(N-k)!$ such sequences; hence the complete game tree has at most

$$\sum_{k=0}^{N} \frac{N!}{(N-k)!} = N! \sum_{j=0}^{N} \frac{1}{j!} < e \cdot N!$$

nodes. Winning positions can only make the tree smaller, since a game ends as soon as a player wins.

**b.** With $\mathcal W = \{\,\}$ no game ends before the board is full, and therefore the tree contains all the sequences above: its size is exactly $\sum_{k=0}^{N} N!/(N-k)!$, which is at least $N!$ (the number of leaves). For $N = 1, \ldots, 6$ this gives 2, 5, 16, 65, 326 and 1957 nodes; with $N = 5$ and the two winning positions $\{0, 1\}$ and $\{2, 3\}$ the tree shrinks to 262 nodes.

**c.** A natural generalization of the evaluation function for tic-tac-toe counts the winning positions that are still open for each player, weighted by how close they are to completion. For a state $s$, let $X_w(s)$ and $O_w(s)$ be the number of squares of the winning position $w$ marked by each player; then one can take

$$\mathrm{Eval}(s) = \sum_{w \in \mathcal W,\ O_w(s) = 0} f\!\left(\frac{X_w(s)}{|w|}\right) - \sum_{w \in \mathcal W,\ X_w(s) = 0} f\!\left(\frac{O_w(s)}{|w|}\right),$$

where $f$ is increasing and convex (e.g., $f(x) = 10^{|w| x}$), so that a position close to completion counts much more than several positions barely started. Positions that contain marks of both players are dead and count zero. The weights could also take into account the squares that belong to many winning positions (as the center in tic-tac-toe), which are implicitly favored, since they contribute to many sums.

**d.** At 2 GHz and $100N$ instructions per node, one can generate $2 \cdot 10^7 / N$ nodes per second. If alpha-beta had to visit the whole tree of (a), about $e \cdot N!$ nodes, it could solve in a second the games with $N \le 9$, in a minute those with $N \le 11$ and in an hour those with $N \le 12$, since $N!$ grows by a factor $N$ for each extra square. With perfect move ordering alpha-beta visits roughly the square root of the tree, and the limits become $N = 14$, $17$ and $20$; in practice the result lies in between, closer to the second when the evaluation function of (c) is used to order the moves.
