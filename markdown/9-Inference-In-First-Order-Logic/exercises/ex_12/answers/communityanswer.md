The idea is the chain $5 \leq 5+0 \leq 0+5 \leq 4+9$, in which the last step adds the inequalities $0 \leq 4$ and $5 \leq 9$.

**a.** Backward chaining, with the subgoals solved from left to right (and the variables of the axioms renamed at each use):

1. Goal $5 \leq 4+9$. Axiom 8 with $\{x/5, z/4+9\}$ gives the subgoals $5 \leq y_1$ and $y_1 \leq 4+9$.
2. Goal $5 \leq y_1$. Axiom 8 with $\{x/5, z/y_1\}$ gives the subgoals $5 \leq y_2$ and $y_2 \leq y_1$.
3. Goal $5 \leq y_2$. Axiom 4 with $\{x/5\}$ solves it with $y_2 = 5+0$.
4. Goal $5+0 \leq y_1$. Axiom 6 with $\{x/5, y/0\}$ solves it with $y_1 = 0+5$.
5. Goal $0+5 \leq 4+9$. Axiom 7 with $\{w/0, x/5, y/4, z/9\}$ gives the subgoals $0 \leq 4$ and $5 \leq 9$.
6. $0 \leq 4$ is axiom 1 and $5 \leq 9$ is axiom 2.

All the subgoals succeed, and therefore $5 \leq 4+9$ is proved.

**b.** Forward chaining, from the facts to the goal:

1. Axiom 7 with facts 1 and 2, i.e., $\{w/0, y/4, x/5, z/9\}$, adds $0+5 \leq 4+9$.
2. Axiom 8 with the instance $5 \leq 5+0$ of axiom 4 and the instance $5+0 \leq 0+5$ of axiom 6, i.e., $\{x/5, y/5+0, z/0+5\}$, adds $5 \leq 0+5$.
3. Axiom 8 with $5 \leq 0+5$ and $0+5 \leq 4+9$, i.e., $\{x/5, y/0+5, z/4+9\}$, adds $5 \leq 4+9$, which is the goal.
