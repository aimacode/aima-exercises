**Claim.** Let $V(n)$ be the minimax value of node $n$, and suppose MAX plays the minimax decision at every MAX node. Then, whatever MIN does, the utility of the game reached from $n$ is at least $V(n)$.

**Proof** by induction on the height of $n$.
- If $n$ is terminal, the utility is $\textsc{Utility}(n) = V(n)$.
- If $n$ is a MAX node, MAX moves to a child $c^\*$ with $V(c^\*) = \max_c V(c) = V(n)$; by induction the outcome from $c^\*$ is at least $V(c^\*) = V(n)$.
- If $n$ is a MIN node, MIN moves to some child $c$, optimal or not; by induction the outcome from $c$ is at least $V(c) \ge \min_{c'} V(c') = V(n)$.

Against an optimal MIN the outcome is exactly $V(\text{root})$, so the utility obtained against a suboptimal MIN is never lower than against an optimal one.

**Doing better with a suboptimal strategy.** Yes, if MAX knows how MIN errs. Consider

```
              MAX
           a1/   \a2
           MIN     MIN
          /   \   /   \
         5     5 0     10
```

Minimax chooses $a_1$ (value $5$, against value $0$ for $a_2$) and gets $5$ against any MIN. Suppose MIN is suboptimal in a predictable way, e.g. it always plays its right-hand move. Then the minimax decision still gets $5$, while the "suboptimal" decision $a_2$ gets $10$. (Against an optimal MIN, $a_2$ would get $0$; the gain comes from exploiting a model of the opponent, at the risk of losing more if the model is wrong.)
