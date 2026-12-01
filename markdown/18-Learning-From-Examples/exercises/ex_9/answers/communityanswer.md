The greedy choice of DECISION-TREE-LEARNING can be misled by an attribute that is correlated with the class at the root but becomes useless once the attributes that really define the class are tested. Take the target $y = A_1 \oplus A_2$ and a third attribute $A_3$ that agrees with $y$ on 6 of the 8 examples:

| | $A_1$ | $A_2$ | $A_3$ | $y$ |
|---|---|---|---|---|
| $\textbf{x}_1, \textbf{x}_2$ | 0 | 1 | 1 | 1 |
| $\textbf{x}_3$ | 1 | 0 | 1 | 1 |
| $\textbf{x}_4$ | 1 | 0 | 0 | 1 |
| $\textbf{x}_5, \textbf{x}_6$ | 0 | 0 | 0 | 0 |
| $\textbf{x}_7$ | 1 | 1 | 0 | 0 |
| $\textbf{x}_8$ | 1 | 1 | 1 | 0 |

At the root each value of $A_1$ (and of $A_2$) leaves two positive and two negative examples, and therefore both have gain 0, whereas $A_3$ splits the examples into $3{+}/1{-}$ and $1{+}/3{-}$, with gain $1 - B(3/4) \approx 0.189$ bits; hence, $A_3$ is chosen. In each of its two branches $A_1$ has gain 0.31 (one of its values leaves a pure pair of duplicates) and $A_2$ only 0.12, so the algorithm tests $A_1$ and then, where needed, $A_2$:

```
A3 = 0: A1 = 0 -> 0
        A1 = 1: A2 = 0 -> 1
                A2 = 1 -> 0
A3 = 1: A1 = 0 -> 1
        A1 = 1: A2 = 0 -> 1
                A2 = 1 -> 0
```

This tree has 5 internal nodes, 6 leaves and depth 3. The minimal tree ignores $A_3$, which is irrelevant to $y$, and tests $A_1$ at the root and $A_2$ below it, with 3 internal nodes, 4 leaves and depth 2; an exhaustive search over all trees confirms that no consistent tree has fewer than 4 leaves.
