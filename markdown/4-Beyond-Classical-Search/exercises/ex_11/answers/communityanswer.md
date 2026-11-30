States are numbered as in the book: odd states have the agent in the left square and even states in the right one; $1/2$ both squares dirty, $3/4$ only the left square dirty, $5/6$ only the right one dirty, $7/8$ both clean. In the erratic world *Suck* on a dirty square cleans it and sometimes the other square too, and on a clean square it sometimes deposits dirt; movement is deterministic.

From $b_0=\{1,3,5,7\}$:
- *Left* leaves $b_0$ unchanged; *Right* gives $\{2,4,6,8\}$.
- *Suck*: $1 \to \{5,7\}$, $3 \to \{7\}$, $5 \to \{5,1\}$, $7 \to \{7,3\}$, so the result is $\{1,3,5,7\}=b_0$ again.

From $b_1=\{2,4,6,8\}$:
- *Right* leaves $b_1$ unchanged; *Left* gives $b_0$.
- *Suck*: $2 \to \{4,8\}$, $4 \to \{4,2\}$, $6 \to \{8\}$, $8 \to \{8,6\}$, so the result is $b_1$ again.

The reachable belief-state space therefore has only two nodes:

```
{1,3,5,7} ---Right--> {2,4,6,8}
{1,3,5,7} <--Left---- {2,4,6,8}

self-loops: Left and Suck on {1,3,5,7}, Right and Suck on {2,4,6,8}
```

The goal states are $7$ and $8$, and neither belief state is contained in $\{7,8\}$, so no action sequence can guarantee the goal. The reason is that *Suck* both destroys and creates uncertainty: on a dirty square it may or may not clean the other square, and on a clean square it may make it dirty, so whatever the agent does it can never be sure that both squares are clean at the same time.
