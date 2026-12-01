**a.** A physical state of the offline problem is a pair (agent location, wall configuration). The agent does not know the configuration, so its initial belief state is the set of all pairs $((1,1), W)$ for every possible configuration $W$; actions are deterministic given $W$, and the percept (the set of legal actions in the current square) rules out every configuration that disagrees with it. This is an ordinary partially observable problem, which can be solved offline by and–or search in belief-state space: the percepts play the role of the nondeterministic outcomes.

A $3\times 3$ grid has $12$ internal edges between adjacent squares ($6$ horizontal and $6$ vertical), each of which can have a wall or not, so the initial belief state has $2^{12}=4096$ elements (fewer, if one keeps only the configurations in which $(3,3)$ is reachable from $(1,1)$).

The physical state space has $9 \times 4096 = 36864$ states, so a priori there are $2^{36864}$ belief states. The reachable ones are far fewer: the location is always known, and the belief state is determined by what the agent has learned about each internal edge (wall, no wall, or unknown). Hence there are at most $9 \times 3^{12} = 4\,782\,969$ reachable belief states (and in fact fewer, since knowledge is gathered only around visited squares).

**b.** In $(1,1)$ the moves *Left* and *Down* are blocked by the outer walls, and *Up* and *Right* may or may not be blocked. The percept is one of the $4$ subsets of $\{\textit{Up}, \textit{Right}\}$.

**c.** The plan branches on the percept after every move. Its first steps could be:

- percept $\{\}$: no plan exists (the goal is unreachable), stop;
- percept $\{\textit{Right}\}$: *Right*; in $(2,1)$ the agent perceives which of *Up*, *Right* are open (*Left* is known to be open): $4$ branches;
- percept $\{\textit{Up}\}$: *Up*; in $(1,2)$ it perceives which of *Up*, *Right* are open: $4$ branches;
- percept $\{\textit{Up}, \textit{Right}\}$: *Right* (say); then as in the second case, keeping in mind that *Up* from $(1,1)$ is still available if the agent has to come back.

Each move reveals at most $3$ new edges, so a node has at most $8$ children, and the plan must include the moves back out of dead ends. A simple bound on the size: every wall configuration produces exactly one execution path, so the plan has at most $4096$ leaves, and each path is at most a few dozen steps long (each square is entered a bounded number of times). The complete plan therefore has at most on the order of $10^4$ to $10^5$ steps, and actually far fewer, because many configurations differ only in walls that the plan never observes and so share the same branch.
