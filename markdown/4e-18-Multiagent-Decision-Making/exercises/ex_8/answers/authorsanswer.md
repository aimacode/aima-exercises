First let's fix utility functions to make things clear:

$$\begin{array}{l} u_1(a) = 3 \quad u_1(b) = 2 \quad u_1(c) = 1 \\ u_2(a) = 1 \quad u_2(b) = 2 \quad u_2(c) = 3 \end{array}$$

The following figure then illustrates the extensive form game (numbers inside decision nodes indicate the decision maker for that node).

![The extensive form game](https://aimacode.github.io/aima-exercises/figures/extensive-exam.svg)

Darker lines coming out from each node indicate subgame perfect Nash equilibria choices for that decision node.

Via backwards induction, the unique subgame perfect equilibrium is thus where player $1$ vetoes $c$, and player $2$ then chooses $b$. With our utility functions, this results in both players getting a payoff of $2$.
