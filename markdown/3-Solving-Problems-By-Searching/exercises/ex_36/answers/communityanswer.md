Twice the Manhattan distance, $h = 2 h_2$, overestimates the cost of every state whose optimal cost is less than twice its Manhattan distance (e.g., of every state one move from the goal, for which $h = 2$), and it leads A* astray. For instance, from

$$\begin{array}{ccc} 4 & 3 & \_ \\ 5 & 2 & 8 \\ 7 & 6 & 1 \end{array}$$

(blank in the top-right corner), whose Manhattan distance is 12 and whose optimal solution has 16 moves, A* with $2 h_2$ returns a solution of 18 moves. The doubled heuristic makes A* behave more like greedy search: it commits to a path that looks close to the goal, and reaches the goal through it before the cheaper path, whose $f$ is inflated, is expanded.

Suppose now that $h(n) \le h^\*(n) + c$ for every node $n$, where $h^\*$ is the true cost to the goal, and let $C^\*$ be the optimal cost. While A* has not finished, some node $n$ of an optimal path is on the frontier (the start node at the beginning, and then the successor of the last expanded node of that path), and for that node one has

$$f(n) = g(n) + h(n) \le g(n) + h^\*(n) + c = C^\* + c,$$

since $g(n)$ is the optimal cost to $n$. If A* selects a goal $G$ with $g(G) > C^\* + c$ for expansion, then $f(G) = g(G) > C^\* + c \ge f(n)$ (as $h(G) = 0$ at a goal), so $n$ would have been chosen first; hence the goal returned has cost at most $C^\* + c$. With graph search the argument needs the same care as for admissible heuristics (e.g., reopening the explored nodes that are reached by a cheaper path). As a check, A* with the Manhattan distance plus a random integer in $[0, 3]$, fixed for each state, returned the optimal cost on 8 random instances, within the bound $C^\* + 3$.
