**a.** The vacuum world is deterministic, fully observable and known, with unit step costs, so any of the complete and optimal algorithms of the chapter applies: breadth-first search, uniform-cost search, iterative deepening, and A* (or IDA*) with an admissible heuristic, which is the best choice. Graph search should be used: every move can be undone by the opposite move, so a tree search generates the same states over and over (and depth-first tree search can loop forever). A good admissible and consistent heuristic is the number of dirty squares plus the Manhattan distance to the farthest dirty square: each dirty square needs a $Suck$, and the agent must at least reach the farthest one.

**b.** Number the rows from the top. The agent is in the center $(1,1)$, dirt is in $(0,0)$, $(0,1)$, $(0,2)$.

```python
from aima.search import Problem, astar_search

MOVES = {'Up': (-1, 0), 'Down': (1, 0), 'Left': (0, -1), 'Right': (0, 1)}

class VacuumGrid(Problem):
    """State: (agent location, frozenset of dirty squares) in an n x n grid."""

    def __init__(self, n, loc, dirt):
        self.n = n
        super().__init__((loc, frozenset(dirt)))

    def actions(self, state):
        (r, c), dirt = state
        acts = ['Suck'] if (r, c) in dirt else []
        return acts + [a for a, (dr, dc) in MOVES.items()
                       if 0 <= r + dr < self.n and 0 <= c + dc < self.n]

    def result(self, state, action):
        loc, dirt = state
        if action == 'Suck':
            return loc, dirt - {loc}
        dr, dc = MOVES[action]
        return (loc[0] + dr, loc[1] + dc), dirt

    def goal_test(self, state):
        return not state[1]

    def h(self, node):
        (r, c), dirt = node.state
        return len(dirt) + max((abs(r - x) + abs(c - y) for x, y in dirt), default=0)

print(astar_search(VacuumGrid(3, (1, 1), [(0, 0), (0, 1), (0, 2)])).solution())
```

The optimal sequence has 7 actions: $Up, Suck, Left, Suck, Right, Right, Suck$. It is clearly optimal: 3 sucks are needed, and from the center the agent must visit both top corners, which takes at least 2 moves to reach the first and 2 more to reach the other. A* generates 64 nodes, against 114 for breadth-first and 145 for uniform-cost graph search.

**c.** The search agent computes an optimal plan with A* at the start and executes it. As performance measure I use the number of actions (path cost) plus the search cost, measured in nodes generated, converted at a rate of 1000 nodes per action. (A physical move of a robot takes on the order of a second, in which a program generates far more than 1000 nodes, so this rate is pessimistic for the search agent.) Over 100 random $3\times3$ worlds, each square dirty with probability $0.2$ and the agent in a random square:

| agent | actions | nodes generated (average / max) | performance |
|---|---|---|---|
| A* search | 5.05 | 40 / 436 | 5.09 |
| breadth-first search | 5.05 | 94 / 1399 | 5.14 |
| uniform-cost search | 5.05 | 112 / 1611 | 5.16 |

All are optimal in path cost, and at this rate search cost is negligible; A* is the best.

**d.** The randomized reflex agent (suck if dirty, otherwise move in a random direction; a move into a wall wastes the step) needs on average 26.9 steps to clean the same 100 worlds, more than 5 times the 5.05 of the search agents, and it does not know when it has finished, so it keeps moving (and paying) afterwards. Its only advantages are that it needs no computation and no knowledge of the map and of the dirt, i.e., it also works when the world is not fully observable.

**e.** The two agents scale very differently. Averages over random worlds with dirt probability $0.2$ (100 worlds for $n \le 5$, 50 for larger $n$):

| $n$ | 3 | 4 | 5 | 8 | 10 | 15 | 20 |
|---|---|---|---|---|---|---|---|
| A*: optimal actions | 5.05 | 8.18 | 15.0 | | | | |
| A*: nodes generated, average (max) | 40 (436) | 138 (1821) | 1619 (28941) | | | | |
| random reflex agent: steps | 26.9 | 59.2 | 117 | 440 | 922 | 3127 | 6112 |

For the search agent the path cost grows only like the number of squares, $O(n^2)$, but the state space has $n^2 2^{n^2}$ states and finding an optimal plan is a traveling-salesperson-like problem on the dirty squares: the number of nodes generated grows exponentially with the number of dirty squares, about $0.2 n^2$, already by a factor of 10 from $n = 4$ to $n = 5$, and optimal search becomes infeasible beyond $n \approx 6$ or $7$. The random reflex agent has no search cost, but the number of steps it needs grows like the cover time of a random walk on the grid, about $n^2 \log^2 n$, so it becomes increasingly worse than an optimal plan (7.8 times worse at $n = 5$, and, at $n = 20$, 6112 steps for 80 dirty squares on 400 squares, where a systematic sweep of the whole grid needs only about 400 moves plus 80 sucks). For large $n$ the sensible agent is neither: a search agent with a non-optimal but cheap plan (e.g., a boustrophedon sweep, or greedily going to the nearest dirty square) has linear-time planning and a path cost within a small factor of optimal.
