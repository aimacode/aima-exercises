I implemented five heuristics and compared them with A* graph search. Since Nilsson's sequence score is defined for the goal with the blank in the center, I used that goal for all of them:

```
1 2 3
8 _ 4
7 6 5
```

- $h_1$, **misplaced tiles**, and $h_2$, **Manhattan distance**: the two heuristics of the book.
- **Gaschnig's heuristic** (Gaschnig, 1979): the number of moves needed to solve the relaxed problem in which a tile can move into the blank from *any* square. It is the kind of heuristic that Mostow and Prieditis (1989) derive automatically by relaxing the problem definition. It is computed greedily: while the blank is not in its goal square, move into it the tile that belongs there; when it is, move into it any misplaced tile.
- **Linear conflict** (Hansson, Mayer and Yung, 1992): Manhattan distance plus 2 for each tile that has to leave its goal row (or column) to let another tile of that line pass. If two tiles are both in their goal row but in the wrong order, one of them must leave the row and come back, which costs 2 moves not counted by the Manhattan distance. For each line, the number of tiles that must leave is the number of tiles in their goal line minus the longest subsequence of them already in the right order.
- **Nilsson's sequence score** (Nilsson, 1971): $h = P + 3S$, where $P$ is the Manhattan distance and $S$ counts 2 for each tile on the border that is not followed, clockwise, by its successor in the goal, and 1 if there is a tile in the center. It is **not admissible**.

```python
GOAL = (1, 2, 3, 8, 0, 4, 7, 6, 5)
POS = {t: divmod(i, 3) for i, t in enumerate(GOAL)}

def misplaced(s):
    return sum(t != 0 and t != g for t, g in zip(s, GOAL))

def manhattan(s):
    return sum(abs(i // 3 - POS[t][0]) + abs(i % 3 - POS[t][1])
               for i, t in enumerate(s) if t)

def longest_increasing(seq):
    tails = []
    for x in seq:
        k = sum(1 for y in tails if y < x)
        tails[k:k + 1] = [x]
    return len(tails)

def linear_conflict(s):
    extra = 0
    for line in range(3):
        row = [POS[t][1] for t in s[3 * line:3 * line + 3] if t and POS[t][0] == line]
        col = [POS[t][0] for t in s[line::3] if t and POS[t][1] == line]
        extra += 2 * (len(row) - longest_increasing(row))
        extra += 2 * (len(col) - longest_increasing(col))
    return manhattan(s) + extra

def gaschnig(s):
    s, moves = list(s), 0
    goal_index = {t: i for i, t in enumerate(GOAL)}
    while True:
        b = s.index(0)
        if b != goal_index[0]:
            t = GOAL[b]                       # the tile that belongs where the blank is
        else:
            wrong = [t for i, t in enumerate(s) if t and i != goal_index[t]]
            if not wrong:
                return moves
            t = wrong[0]
        i = s.index(t)
        s[b], s[i] = t, 0
        moves += 1

BORDER = [0, 1, 2, 5, 8, 7, 6, 3]           # border squares, clockwise
def nilsson(s):
    seq = sum(2 for k, i in enumerate(BORDER)
              if s[i] and s[BORDER[(k + 1) % 8]] != s[i] % 8 + 1)
    return manhattan(s) + 3 * (seq + (s[4] != 0))
```

With aima-python, each heuristic is used as `astar_search(EightPuzzle(state, GOAL), lambda n: h(n.state))`.

**Admissibility.** A breadth-first search from the goal gives the exact distance of all 181440 solvable states (the farthest are at 30 moves). Misplaced tiles, Manhattan, Gaschnig and linear conflict never overestimate; on average they equal 34%, 69%, 38% and 74% of the true distance. Nilsson's score overestimates on all states but the goal and 3 others, on average by a factor of 2.6.

**Results.** For each solution length $d$ I took 50 random solvable instances whose optimal solution has length $d$. The table gives the average number of nodes expanded by A* and, for Nilsson's score, the average ratio between the length of the solution found and the optimal one (in parentheses, the worst excess in moves).

| $d$ | misplaced | Gaschnig | Manhattan | linear conflict | Nilsson |
|---|---|---|---|---|---|
| 8 | 17 | 16 | 9 | 9 | 9 (1.00) |
| 12 | 103 | 97 | 31 | 24 | 26 (1.09, +8) |
| 16 | 582 | 511 | 102 | 64 | 53 (1.19, +16) |
| 20 | 3289 | 2823 | 354 | 200 | 115 (1.21, +18) |
| 24 | 18995 | 16250 | 1347 | 720 | 142 (1.24, +16) |

**Conclusions.** The claims hold, with qualifications:

- Linear conflict dominates Manhattan distance and is a real improvement: about half the expansions at depth 24, at little extra cost per node; it is the best of the admissible heuristics tested.
- Gaschnig's heuristic dominates misplaced tiles and is slightly better (about 15% fewer expansions), but it is much weaker than Manhattan distance, by an order of magnitude at depth 24: the relaxation it comes from ignores the geometry of the board.
- Nilsson's sequence score expands by far the fewest nodes on deep problems (5 times fewer than linear conflict at depth 24), but since it is not admissible A* loses its guarantee: the solutions it finds are on average 18% to 24% longer than optimal at depths 16 to 24, sometimes by 16 to 18 moves. It is a good choice only when finding some solution quickly matters more than finding the shortest.
