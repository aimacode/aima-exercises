A path from `X` is `[X]` if `X` is a goal, and otherwise `X` followed by a path from one of its successors:

```prolog
solve(X, [X]) :- goal(X).
solve(X, [X | P]) :- successor(X, Y), solve(Y, P).
```

Prolog explores this definition depth first, trying the successors in the order of the `successor` facts. For instance, with the facts `successor(s, a)`, `successor(s, b)`, `successor(a, c)`, `successor(b, c)`, `successor(c, g)`, `successor(a, d)` and `goal(g)`, the query `solve(s, P)` returns `P = [s, a, c, g]`. As in any depth-first search, the program loops forever on a state space with cycles; this can be avoided by carrying the list of the states on the current path and checking that `Y` is not in it (`\+ member(Y, Path)`), or by bounding the depth and increasing the bound (iterative deepening), which also makes the first solution a shortest one.

Heuristic search control is not easy to add, since the order in which Prolog tries the alternatives is fixed by the order of the clauses and of the facts. To get best-first or A* search one has to program the frontier explicitly: `solve` becomes a loop over a priority queue of paths, ordered by the evaluation function, in which each step removes the best path, tests its last state and adds its extensions. The logic program then only implements an ordinary search algorithm, and the declarative reading of `solve` as "P is a solution path from X" is lost. A cheap partial alternative is to order the successors of each state by the heuristic before recursing (e.g., with `findall` and `sort`), which gives a greedy depth-first search.
