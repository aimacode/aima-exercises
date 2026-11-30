I use a grid world whose free squares are unknown to the agent. The percept is $(dirty, bump)$: whether the current square is dirty and whether the last move hit a wall. The actions are $Up$, $Down$, $Left$, $Right$, $Suck$, $NoOp$, and the performance measure is one point per clean square per time step.

**a.** No. A simple reflex agent sees only $(dirty, bump)$, so when the square is clean it must choose its move from at most two percepts ($bump$ or not). Any such deterministic rule makes it move in a fixed pattern that ignores the shape of the world: e.g., "$Right$, and $Down$ after a bump" drives it to the bottom-right corner, where it stays bumping forever. Whatever the rule, there are geographies (and dirt placements) where it never reaches some dirty squares, while an agent that explores would. So it cannot be perfectly rational when the geography is unknown.

**b.** Yes. A randomized reflex agent, "$Suck$ if dirty, otherwise move in a random direction", performs a random walk, which eventually visits every reachable square of any finite connected world, so it never gets stuck as the deterministic one does. The code (a minimal simulator; the agent programs are functions from percepts to actions):

```python
import random
MOVES = {'Up': (0, -1), 'Down': (0, 1), 'Left': (-1, 0), 'Right': (1, 0)}

class GridVacuumEnvironment:
    def __init__(self, free, dirt_prob=0.5, seed=None):
        rnd = random.Random(seed)
        self.free = set(free)
        self.dirt = {s for s in self.free if rnd.random() < dirt_prob}
        self.loc = rnd.choice(sorted(self.free))
        self.bump, self.score = False, 0

    def percept(self):
        return (self.loc in self.dirt, self.bump)

    def execute(self, action):
        self.bump = False
        if action == 'Suck':
            self.dirt.discard(self.loc)
        elif action in MOVES:
            dx, dy = MOVES[action]
            new = (self.loc[0] + dx, self.loc[1] + dy)
            if new in self.free:
                self.loc = new
            else:
                self.bump = True
        self.score += len(self.free) - len(self.dirt)

def run(env, program, steps=1000):
    for _ in range(steps):
        env.execute(program(env.percept()))
    return env.score / (steps * len(env.free))     # fraction of the maximum score

def reflex_program(percept):
    dirty, bump = percept
    return 'Suck' if dirty else ('Down' if bump else 'Right')

def random_reflex_program(percept):
    dirty, bump = percept
    return 'Suck' if dirty else random.choice(list(MOVES))
```

**c.** Yes: worlds with narrow passages. A random walk takes a long time to find and cross a corridor, and its expected cover time grows quickly with the size of the world. I tested two open rooms ($5\times5$ and $10\times10$), a $10\times10$ room with 25% of the squares blocked at random (keeping the largest connected part), and two $5\times5$ rooms joined by a corridor 20 squares long. Each square is dirty with probability $0.5$; the results are averages over 100 random worlds and starting positions, over 1000 steps.

| World | Squares | Reflex | Random reflex | Reflex with state (d) |
|---|---|---|---|---|
| $5\times5$ room | 25 | 0.595 | 0.971 | 0.988 |
| $10\times10$ room | 100 | 0.545 | 0.873 | 0.951 |
| $10\times10$, 25% obstacles | 71 on average | 0.530 | 0.811 | 0.955 |
| two rooms and a corridor | 70 | 0.600 | 0.706 | 0.950 |

The numbers are the score as a fraction of the maximum (every square clean at every step). The median number of steps needed to clean everything tells the same story more sharply: the deterministic reflex agent never finishes in any of these worlds; the random agent needs a median of 194 steps in the $5\times5$ room, 1118 in the $10\times10$ room, 1747 with obstacles and 3070 in the corridor world; the agent with state needs 50, 210, 209 and 199.

**d.** Yes. A reflex agent with state can keep track of its position by dead reckoning (it knows which moves succeeded, thanks to the bump sensor), build a map of the squares it has visited and of the walls it has hit, and explore the world by online depth-first search: move to an adjacent square not yet visited nor known to be a wall, and backtrack when there is none; when backtracking ends, the whole reachable world has been visited and cleaned, and it does $NoOp$.

```python
def dfs_explorer_program():
    pos, visited, walls, stack, last = (0, 0), {(0, 0)}, set(), [], None
    back = {'Up': 'Down', 'Down': 'Up', 'Left': 'Right', 'Right': 'Left'}

    def program(percept):
        nonlocal pos, last
        dirty, bump = percept
        if last in MOVES:                      # update the model with the last move
            dx, dy = MOVES[last]
            target = (pos[0] + dx, pos[1] + dy)
            if bump:
                walls.add(target)
                if stack and stack[-1][1] == 'fwd':
                    stack.pop()                # the move failed: nothing to undo
            else:
                pos = target
                visited.add(pos)
        last = None
        if dirty:
            return 'Suck'
        for a, (dx, dy) in MOVES.items():      # an unvisited neighbor, if any
            t = (pos[0] + dx, pos[1] + dy)
            if t not in visited and t not in walls:
                stack.append((back[a], 'fwd'))
                last = a
                return a
        if stack:                              # otherwise backtrack
            last = stack.pop()[0]
            return last
        return 'NoOp'

    return program
```

It visits every reachable square with at most about $2N$ moves for $N$ free squares plus the bumps against walls, and the table shows that it beats both reflex agents everywhere, the more so in the corridor world. Is it rational? Not exactly: a rational agent would choose the exploration order that maximizes the expected score given a prior over geographies and dirt, e.g., cleaning nearby dirty squares before going far, which is a hard problem (a partially observable planning problem). Depth-first exploration is a good approximation; in the special case where the world is known to be a corridor or a small room it is close to optimal, and in general its number of moves is at most about twice the $N-1$ moves that any agent needs to visit $N$ squares, plus the bumps needed to discover the walls.
