**a.** A game is a sequence of at most $9$ moves on distinct squares, so there are at most $9! = 362\,880$ games. Many games end before the board is full, so the exact number is smaller: enumerating them gives $255\,168$ distinct games. (The number of distinct positions is at most $3^9 = 19\,683$.)

**b–e.** Squares are named by their position: $TL$, $T$, $TR$ (top row), $L$, $C$, $R$ (middle row), $BL$, $B$, $BR$ (bottom row). Up to symmetry $X$ has $3$ first moves: a corner, an edge, the centre. The distinct replies of $O$ (up to the symmetries that fix $X$'s move) are $2$ after the centre, $5$ after a corner and $5$ after an edge, i.e., $12$ positions at depth $2$.

At depth $2$ there is one $X$ and one $O$, so $X_2 = O_2 = 0$ and $\textit{Eval} = X_1 - O_1$: the number of lines through $X$ not blocked by $O$, minus the number of lines through $O$ not blocked by $X$. A corner lies on $3$ lines, an edge on $2$, the centre on $4$.

```
depth 0                          root            value 1 (MAX)
                         /         |          \
depth 1         X at C (min 1)  X at TL (min -1)  X at T (min -2)
                  |                 |                 |
depth 2  O at TL:  1 (x)    O at T :  1 [o]   O at TL: -1 [o]
         O at T :  2 (x)    O at TR:  0 [o]   O at C : -2 (x)
                            O at C : -1 (x)   O at L : 0  [o]
                            O at R :  1 [o]   O at BL: -1 [o]
                            O at BR:  0 [o]   O at B :  0 [o]
```

**c.** The values at depth $2$ are the numbers above. For example, $X$ in the centre and $O$ in a corner: $X$ has $4$ lines, $1$ of which (the diagonal) is blocked by $O$, so $X_1 = 3$; $O$ has $3$ lines, $1$ blocked by $X$, so $O_1 = 2$, and $\textit{Eval} = 1$. With $X$ on $T$ and $O$ in the centre: $X_1 = 1$ (only the top row), $O_1 = 3$, $\textit{Eval} = -2$.

**d.** At depth $1$ it is $O$'s turn, so each node takes the minimum of its children: $1$ for the centre, $-1$ for the corner, $-2$ for the edge. The root takes the maximum, $1$, and the best first move is the **centre**.

**e.** With the optimal ordering, the root examines the centre first, and both of its children must be evaluated to get its exact value $1$ (marked (x) above). Then, under the corner, the best reply for $O$ (in the centre, $-1$) is generated first; since $-1 \le 1$ the other $4$ replies are pruned. Likewise under the edge, the reply in the centre ($-2$) is generated first and the other $4$ are pruned. The $8$ nodes marked [o] are the ones that would *not* be evaluated; only $4$ of the $12$ leaves are.
