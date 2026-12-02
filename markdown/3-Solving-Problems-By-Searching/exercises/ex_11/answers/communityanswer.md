**a.** Only the numbers matter, not which individuals are where, and all the people and the boat on the far bank are determined by those on the starting bank.

- *States:* $(m, c, b)$: the numbers of missionaries and cannibals on the starting bank, and $b = 1$ if the boat is on the starting bank, $0$ otherwise.
- *Initial state:* $(3, 3, 1)$. *Goal test:* the state is $(0, 0, 0)$.
- *Actions:* the boat carries $(\Delta m, \Delta c) \in \{(1,0), (2,0), (0,1), (0,2), (1,1)\}$ people across, from the bank where it is.
- *Transition model:* if $b = 1$, $(m, c, 1) \to (m - \Delta m, c - \Delta c, 0)$; if $b = 0$, $(m, c, 0) \to (m + \Delta m, c + \Delta c, 1)$; the action is applicable only if the result is safe, i.e., on each bank the missionaries are either absent or at least as many as the cannibals: $(m = 0 \lor m \ge c)$ and $(3 - m = 0 \lor 3 - m \ge 3 - c)$.
- *Path cost:* 1 per crossing.

There are 20 safe states, of which 16 are reachable from the initial state. The complete state space of reachable states, with each edge labeled by the boat load $(\Delta m, \Delta c)$ (every edge can be traveled in both directions):

```
              (3,2,0)
                 | 0,1
              (3,3,1)
          1,1 /     \ 0,2
       (2,2,0)       (3,1,0)
          1,0 \     / 0,1
              (3,2,1)
                 | 0,2
              (3,0,0)
                 | 0,1
              (3,1,1)
                 | 2,0
              (1,1,0)
                 | 1,1
              (2,2,1)
                 | 2,0
              (0,2,0)
                 | 0,1
              (0,3,1)
                 | 0,2
              (0,1,0)
          0,1 /     \ 1,0
       (0,2,1)       (1,1,1)
          0,2 \     / 1,1
              (0,0,0)
                 | 0,1
              (0,1,1)
```

The space is symmetric (swapping the two banks maps it onto itself), and apart from the two diamonds at the ends it is a single chain. The other 4 safe states, $(3,3,0)$, $(0,0,1)$, $(3,0,1)$ and $(0,3,0)$, are unreachable: in $(3,3,0)$ and $(0,0,1)$ the boat is on a bank where nobody could have rowed it, and $(3,0,1)$ and $(0,3,0)$ have no safe predecessor.

**b.** All actions cost 1, so breadth-first search is optimal:

```python
from aima.search import Problem, breadth_first_graph_search

class MissionariesCannibals(Problem):
    def __init__(self, n=3, capacity=2):
        self.n = n
        self.loads = [(dm, dc) for dm in range(capacity + 1) for dc in range(capacity + 1)
                      if 1 <= dm + dc <= capacity]
        super().__init__((n, n, 1), (0, 0, 0))

    def safe(self, m, c):
        n = self.n
        return (0 <= m <= n and 0 <= c <= n and (m == 0 or m >= c)
                and (n - m == 0 or n - m >= n - c))

    def actions(self, state):
        m, c, b = state
        sign = -1 if b else 1        # people leave the bank where the boat is
        return [(dm, dc) for dm, dc in self.loads if self.safe(m + sign * dm, c + sign * dc)]

    def result(self, state, action):
        m, c, b = state
        dm, dc = action
        sign = -1 if b else 1
        return (m + sign * dm, c + sign * dc, 1 - b)

node = breadth_first_graph_search(MissionariesCannibals())
print(node.solution())
print(node.path_states())
```

The optimal solution has 11 crossings:
$(3,3,1) \xrightarrow{0,2} (3,1,0) \xrightarrow{0,1} (3,2,1) \xrightarrow{0,2} (3,0,0) \xrightarrow{0,1} (3,1,1) \xrightarrow{2,0} (1,1,0) \xrightarrow{1,1} (2,2,1) \xrightarrow{2,0} (0,2,0) \xrightarrow{0,1} (0,3,1) \xrightarrow{0,2} (0,1,0) \xrightarrow{0,1} (0,2,1) \xrightarrow{0,2} (0,0,0)$.

Checking for repeated states is a good idea: every action can be undone by the same load crossing back, so a tree search would keep generating the parent of each node, and the search tree would grow as $b^d$ with $b$ up to 5 and $d = 11$, against only 16 reachable states. Graph search (or at least not returning to the parent state) makes the search trivial.

**c.** The state space is tiny, but people do not search it systematically. They tend to use a greedy, hill-climbing strategy (move as many people as possible to the far bank), and the solution requires moves that look like going backwards: after $(3,1,1)$, the move $(1,1,0) \to (2,2,1)$ brings a missionary and a cannibal back to the start bank, increasing the number of people there. People also find it hard to keep track of the safety constraint on both banks and of which states they have already tried, and they reason about individuals (which missionary goes) instead of the abstract counts, so the space they think about is larger than the 16-state one.

*A remark on the answer of Angelo Huang:* its state does not record the side of the boat, so `Mc.actions` lets people cross from either bank at every step. Moreover, `Mc(3)` starts with three missionaries on one bank and three cannibals on the other (instead of all six on the starting bank), and an unsafe crossing, which should not be applicable, returns the state unchanged and adds a self-loop to the state space. With the state $(m, c, b)$ of part (a) the search finds the 11-crossing solution above.
