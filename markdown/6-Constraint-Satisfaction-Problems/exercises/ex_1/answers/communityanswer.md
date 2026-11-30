Tasmania ($T$) has no neighbors, so it can take any color independently of the mainland, and the number of solutions is (number of colorings of the mainland) $\times$ (number of colors).

On the mainland, $SA$ is adjacent to all the other five regions, and these form the path $WA - NT - Q - NSW - V$. Color $SA$ first, then the path with the remaining colors, each region along the path differing from the previous one.

**Three colors.** $SA$: $3$ choices. The path must use the other $2$ colors, alternating: $2$ choices for $WA$, and then everything is forced. Mainland: $3 \cdot 2 = 6$; with $T$: $6 \cdot 3 = \mathbf{18}$ solutions.

**Four colors.** $SA$: $4$ choices. The path uses the other $3$ colors: $3$ choices for $WA$ and $2$ for each of $NT$, $Q$, $NSW$, $V$, i.e., $3 \cdot 2^4 = 48$. Mainland: $4 \cdot 48 = 192$; with $T$: $192 \cdot 4 = \mathbf{768}$ solutions.

**Two colors.** $WA$, $NT$ and $SA$ are mutually adjacent (a triangle), which needs $3$ colors: **no** solutions.

(An exhaustive enumeration of all assignments gives the same counts, $18$, $768$ and $0$.)
