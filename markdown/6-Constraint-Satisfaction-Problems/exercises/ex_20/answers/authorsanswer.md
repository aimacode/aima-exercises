The key aspect of any correct formulation is that a complete assignment satisfying the constraints must be a real solution to the real problem.

**a.** Variable domains: all pairs of adjacent squares. You might want to avoid having the same pair of squares appearing twice in different orders.

Constraints: every pair of variables is connected by a constraint stating that their values may not overlap (i.e., they cannot share any square).

**b.** Variable domains: the set of (up to four) adjacent squares. The idea is that the domino covering this square can choose exactly one of the adjacent squares to cover too.

Constraints: between every pair of adjacent squares $A$ and $B$. $A$ can have value $B$ iff $B$ has value $A$.

**c.** The constraints in (b) are binary constraints relating adjacent squares, so they will form a loop whenever the squares form a loop (e.g., any 2 by 2 block). So any problem where the "width" of the shape is 1 is OK, e.g., 6 in a row, and there are no loops.

**d.** The instances with a tree-structured constraint graph are the surfaces with no loop of squares, i.e., with no $2\times 2$ block and no hole. Such an instance is solvable exactly when its tree of squares has a perfect matching, which can be checked by repeatedly pairing a leaf square with its only neighbor and removing both: the instance is solvable if and only if this never leaves a square with no neighbor.
