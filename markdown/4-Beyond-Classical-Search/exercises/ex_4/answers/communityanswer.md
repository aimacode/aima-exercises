**Setup.** Both problems use the complete-state formulation and an objective to be minimized:
- 8-puzzle: $h$ = sum of the Manhattan distances of the tiles (zero exactly at the goal); the neighbors of a state are the states reached by one move of the blank;
- 8-queens: one queen per column, $h$ = number of attacking pairs; the neighbors are the $56$ states obtained by moving one queen within its column.

The algorithms are steepest descent (stop when no neighbor is strictly better), first-choice (neighbors in random order, take the first strictly better one, stop when none is), random restart of steepest descent from random states until a solution is found, and simulated annealing (a random neighbor at each step, schedule $T = T_0 \cdot 0.9997^t$ with $T_0=2$, at most $50\,000$ steps for the 8-puzzle; $T = 2 \cdot 0.9995^t$, at most $30\,000$ steps for 8-queens). The search cost is the number of states generated and evaluated (a failed annealing run counts all its steps).

```python
def steepest(s, h, neighbors):
    cost = 0
    while h(s) > 0:
        succ = list(neighbors(s)); cost += len(succ)
        best = min(succ, key=h)
        if h(best) >= h(s):
            break
        s = best
    return h(s) == 0, cost

def first_choice(s, h, neighbors):
    cost = 0
    while h(s) > 0:
        succ = list(neighbors(s)); random.shuffle(succ)
        for t in succ:
            cost += 1
            if h(t) < h(s):
                s = t
                break
        else:
            break
    return h(s) == 0, cost

def annealing(s, h, random_neighbor, T0=2.0, decay=0.9997, steps=50000):
    for t in range(steps):
        if h(s) == 0:
            return True, t
        T = T0 * decay ** t
        s2 = random_neighbor(s)
        delta = h(s) - h(s2)
        if delta > 0 or random.random() < math.exp(delta / T):
            s = s2
    return h(s) == 0, steps
```

**8-puzzle.** The goal has the tiles $1, \dots, 8$ in reading order and the blank last, and the neighbors are generated moving the blank up, down, left and right, in this order. The optimal solution cost of every state was computed by a breadth-first search backwards from the goal over the $9!/2 = 181\,440$ solvable states; for each optimal cost $d$ below, $200$ states were drawn at random, with replacement, among those at distance $d$ (there are only $16$ states at distance $4$ and $116$ at distance $8$).

| optimal cost | steepest: solved, cost | first-choice: solved, cost | annealing: solved, cost |
|---|---|---|---|
| 4 | 100%, 12 | 100%, 8 | 88%, 6642 |
| 8 | 62%, 17 | 44%, 10 | 73%, 14633 |
| 12 | 13%, 13 | 12%, 9 | 64%, 19334 |
| 16 | 0.5%, 9 | 1%, 6 | 66%, 18559 |
| 20 | 0%, 9 | 0%, 6 | 71%, 16164 |
| 24 | 0%, 7 | 0%, 4 | 60%, 21393 |
| 28 | 0%, 6 | 0%, 4 | 66%, 18719 |

Random restart is not listed: in the 8-puzzle the initial state is part of the problem, and restarting from a random state means solving a different instance.

**8-queens.** Here there is no "optimal solution cost" (every solution is a complete placement), so $1000$ random initial states were grouped by their number of attacking pairs, which plays the role of the difficulty. The success rate and the cost turned out to be practically independent of it, so only the totals are given:

| algorithm | solved | mean cost |
|---|---|---|
| steepest descent | 15% | 230 |
| first-choice | 15% | 91 |
| random restart | 100% | 1609 |
| simulated annealing | 100% | 2674 |

**Comments.**
- Hill climbing is cheap but gets stuck: on 8-queens it succeeds in about $15\%$ of the cases (close to the $14\%$ quoted in the book) after a handful of steps. On the 8-puzzle the Manhattan landscape is full of local minima, and the success rate collapses as the instances get harder: from an optimal cost of $16$ on, both variants (almost) never succeed. The cost of a failed run *decreases* with the difficulty, because the run stops at the first local minimum, which comes sooner.
- First-choice has about the same success rate as steepest descent on 8-queens and a lower one on the easier 8-puzzles ($44\%$ against $62\%$ at optimal cost $8$), at a lower cost per run, since it does not generate all the successors at every step.
- Random restart solves every 8-queens instance, at a cost of roughly $7$ times that of a single run, as predicted by the $1/p$ expected number of restarts with $p \approx 0.15$.
- Simulated annealing solves every 8-queens instance and about two thirds of the 8-puzzles, almost independently of the optimal cost, but it costs thousands of evaluations on 8-queens and tens of thousands on the 8-puzzle; on the 8-puzzle the success rate depends mostly on the schedule (a slower cooling solves more instances at a higher cost). For the 8-puzzle a systematic search such as A\* is of course the better tool, while for $n$-queens the local methods scale much better than systematic ones.
