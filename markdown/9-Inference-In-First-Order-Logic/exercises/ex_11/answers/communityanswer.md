The idea is the chain $7 \leq 7+0 \leq 0+7 \leq 3+9$.

**a.** Backward chaining, solving subgoals left to right (variables renamed at each use of a rule):

1. Goal $7 \leq 3+9$. Use axiom 8 with $\{x/7, z/3+9\}$: subgoals $7 \leq y_1$ and $y_1 \leq 3+9$.
2. Goal $7 \leq y_1$. Use axiom 8 again with $\{x'/7, z'/y_1\}$: subgoals $7 \leq y_2$ and $y_2 \leq y_1$.
3. Goal $7 \leq y_2$. Axiom 4 with $\{x/7\}$ gives $y_2 = 7+0$.
4. Goal $7+0 \leq y_1$. Axiom 6 with $\{x/7, y/0\}$ gives $y_1 = 0+7$.
5. Goal $0+7 \leq 3+9$. Axiom 7 with $\{w/0, x/7, y/3, z/9\}$: subgoals $0 \leq 3$ and $7 \leq 9$.
6. $0 \leq 3$ is axiom 1, $7 \leq 9$ is axiom 2.

All subgoals succeed, so $7 \leq 3+9$ is proved.

**b.** Forward chaining, from facts to the goal:

1. Axiom 7 with facts 1 and 2 ($\{w/0, y/3, x/7, z/9\}$): add $0+7 \leq 3+9$.
2. Axiom 8 with the instance $7 \leq 7+0$ of axiom 4 and the instance $7+0 \leq 0+7$ of axiom 6 ($\{x/7, y/7+0, z/0+7\}$): add $7 \leq 0+7$.
3. Axiom 8 with $7 \leq 0+7$ and $0+7 \leq 3+9$ ($\{x/7, y/0+7, z/3+9\}$): add $7 \leq 3+9$, which is the goal.
