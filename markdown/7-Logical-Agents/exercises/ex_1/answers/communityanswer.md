Each of [1,3], [2,2], [3,1] may or may not hold a pit ($2^3 = 8$ pit configurations), and the wumpus is in [1,3], in [2,2], in [3,1] or in none of them (4 choices), so there are $8 \times 4 = 32$ possible worlds.

The KB contains the rules of the wumpus world and the percepts:

- nothing in [1,1]: no pit and no wumpus in [1,2] and [2,1] (already known);
- breeze but no stench in [2,1]: a pit in [2,2] or [3,1], and no wumpus in [2,2] or [3,1];
- stench but no breeze in [1,2]: the wumpus is in [1,3] or [2,2], and there is no pit in [1,3] or [2,2].

Together these force: no pit in [1,3], no pit in [2,2], a pit in [3,1], and the wumpus in [1,3]. In the table below each cell is a world (row = squares with a pit, column = wumpus position) and lists the sentences true in it.

| Pits in | no wumpus | W in [1,3] | W in [2,2] | W in [3,1] |
|---|---|---|---|---|
| none | $\alpha_2$ | $\alpha_2, \alpha_3$ | $\alpha_2$ | $\alpha_2$ |
| [1,3] | $\alpha_2$ | $\alpha_2, \alpha_3$ | $\alpha_2$ | $\alpha_2$ |
| [2,2] | | $\alpha_3$ | | |
| [3,1] | $\alpha_2$ | **KB**, $\alpha_2, \alpha_3$ | $\alpha_2$ | $\alpha_2$ |
| [1,3], [2,2] | | $\alpha_3$ | | |
| [1,3], [3,1] | $\alpha_2$ | $\alpha_2, \alpha_3$ | $\alpha_2$ | $\alpha_2$ |
| [2,2], [3,1] | | $\alpha_3$ | | |
| all three | | $\alpha_3$ | | |

So $\alpha_2$ is true in 16 worlds, $\alpha_3$ in 8 worlds, and the KB in exactly one world (pit in [3,1] only, wumpus in [1,3]). That world is among the models of $\alpha_2$ and among the models of $\alpha_3$, so $M(KB) \subseteq M(\alpha_2)$ and $M(KB) \subseteq M(\alpha_3)$, i.e., $KB \models \alpha_2$ and $KB \models \alpha_3$.
