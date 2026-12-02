**a.**

```
                         1
              /                     \
            2                         3
        /       \                 /       \
      4           5             6           7
    /   \       /   \         /   \       /   \
   8     9    10     11     12     13   14     15
```

**b.** Children are generated left ($2k$) before right ($2k+1$); I list the nodes in the order in which they are visited (goal-tested when expanded).

- Breadth-first: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11.
- Depth-limited with limit 3: 1, 2, 4, 8, 9, 5, 10, 11.
- Iterative deepening: limit 0: 1; limit 1: 1, 2, 3; limit 2: 1, 2, 4, 5, 3, 6, 7; limit 3: 1, 2, 4, 8, 9, 5, 10, 11.

**c.** Very well. Each state $k > 1$ has exactly one predecessor, $\lfloor k/2 \rfloor$, so the branching factor is 2 in the forward direction and 1 in the backward direction. The backward search from 11 is just the chain $11, 5, 2, 1$, and meets the forward search after a few steps; the whole search generates $O(d)$ nodes in the backward direction and $O(2^{d/2})$ in the forward one, instead of $O(2^d)$.

**d.** Yes: search backward only. Since the predecessor is unique, starting from the goal and applying $k \to \lfloor k/2 \rfloor$ reaches 1 in $\lfloor \log_2 g \rfloor$ steps with no branching at all; reversing this path gives the solution.

**e.** Yes. Write the goal in binary; the leading 1 is the start state, and each following bit gives an action: 0 is Left ($k \to 2k$), 1 is Right ($k \to 2k + 1$), because appending a bit $x$ to the binary representation of $k$ gives $2k + x$. For example, $11 = 1011_2$, so the solution is Left, Right, Right: $1 \to 2 \to 5 \to 11$.

```python
def solve(goal):
    return ['Left' if bit == '0' else 'Right' for bit in bin(goal)[3:]]
```

*A remark on the answer of Angelo Huang:* the branching factor of the bidirectional search is 2 forward but 1 backward, since each state $k > 1$ has the single predecessor $\lfloor k/2 \rfloor$; the 3 neighbours of a node in the drawing are its parent and its two children. Part (d) rests on this asymmetry.
