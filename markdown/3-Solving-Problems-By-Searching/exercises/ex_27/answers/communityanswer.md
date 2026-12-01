We use the straight-line distances to Bucharest of the book: $h$(Lugoj) $= 244$, $h$(Mehadia) $= 241$, $h$(Drobeta) $= 242$, $h$(Craiova) $= 160$, $h$(Timisoara) $= 329$, $h$(Pitesti) $= 100$, $h$(Rimnicu Vilcea) $= 193$ and $h$(Arad) $= 366$. A* with graph search expands the nodes in the following order (the last column gives the nodes added to the frontier by each expansion):

| Expanded | $g$ | $h$ | $f$ | Nodes added to the frontier ($f = g + h$) |
|---|---|---|---|---|
| Lugoj | 0 | 244 | 244 | Mehadia $70+241=311$, Timisoara $111+329=440$ |
| Mehadia | 70 | 241 | 311 | Drobeta $145+242=387$ |
| Drobeta | 145 | 242 | 387 | Craiova $265+160=425$ |
| Craiova | 265 | 160 | 425 | Pitesti $403+100=503$, Rimnicu Vilcea $411+193=604$ |
| Timisoara | 111 | 329 | 440 | Arad $229+366=595$ |
| Pitesti | 403 | 100 | 503 | Bucharest $504+0=504$ (Rimnicu Vilcea via Pitesti costs 500, more than 411) |
| Bucharest | 504 | 0 | 504 | goal |

The solution is Lugoj, Mehadia, Drobeta, Craiova, Pitesti, Bucharest, of cost 504, which is optimal, and the $f$-values of the nodes along it are nondecreasing, as they must be with a consistent heuristic. The detour to Timisoara is expanded because its $f = 440$ is smaller than that of Pitesti; the nodes left in the frontier (Rimnicu Vilcea and Arad) are never expanded.

The `romania_map` of aima-python computes $h$ from the coordinates of the cities, which give slightly different straight-line distances (e.g., 240 for Lugoj and 89 for Pitesti), but `astar_search` expands the cities in the same order and returns the same path.
