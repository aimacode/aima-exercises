**a.** See the figure below; the values are just (minus) the number of steps along the path from the root.

**b.** See the figure below; note that there is both an upper bound and a lower bound for the left child of the root.

**c.** See figure.

**d.** The shortest-path length between the two players is a lower bound on the total capture time (here the players take turns, so no need to divide by two), so the "?" leaves have a capture time greater than or equal to the sum of the cost from the root and the shortest-path length. Notice that this bound is derived when the Evader plays very badly. The true value of a node comes from best play by both players, so we can get better bounds by assuming better play. For example, we can get a better bound from the cost when the Evader simply moves backwards and forwards rather than moving towards the Pursuer.

**e.** See figure (we have used the simple bounds). Notice that once the right child is known to have a value of at most $-6$, the remaining successors need not be considered.

**f.** The pursuer always wins if the tree is finite. To prove this, let the tree be rooted as the pursuer's current node. (I.e., pick up the tree by that node and dangle all the other branches down.) The evader must either be at the root, in which case the pursuer has won, or in some subtree. The pursuer takes the branch leading to that subtree. This process repeats at most $d$ times, where $d$ is the maximum depth of the original subtree, until the pursuer either catches the evader or reaches a leaf node. Since the leaf has no subtrees, the evader must be at that node.

![pursuit-evasion-solution-figure](https://aimacode.github.io/aima-exercises/figures/tree-game3.svg)

*Pursuit-evasion solution tree.*
