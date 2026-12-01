At each step one looks for the smallest conjunction of literals $A_i = v$ whose matching examples (among those not yet covered) all have the same class, preferring among tests of equal size the one that matches more examples, and then the lower attribute indices.

The first step considers tests with one literal on all 8 examples: the only pure one is $A_1 = 1$, which matches $\textbf{x}_1, \textbf{x}_2, \textbf{x}_5$, all positive, and therefore the first rule is $A_1 = 1 \Rightarrow 1$. Among the remaining examples $\textbf{x}_3, \textbf{x}_4, \textbf{x}_6, \textbf{x}_7, \textbf{x}_8$ (all with $A_1 = 0$) no single literal is pure, whereas 8 pairs are. Among them, $A_3 = 1 \wedge A_4 = 0$ is the only one matching two examples ($\textbf{x}_4$ and $\textbf{x}_8$, both negative, while each of the others matches one), which gives $A_3 = 1 \wedge A_4 = 0 \Rightarrow 0$. Of $\textbf{x}_3, \textbf{x}_6, \textbf{x}_7$, the literals $A_2 = 0$, $A_3 = 1$ and $A_4 = 0$ are pure and match one example each, and the tie goes to $A_2 = 0 \Rightarrow 1$ (covering $\textbf{x}_7$). Then $A_4 = 0$ is pure on $\textbf{x}_3$ (and $A_4 = 1$ on $\textbf{x}_6$), and the last example $\textbf{x}_6$ is matched by $A_1 = 0$. The decision list is

$$
\begin{array}{ll}
\text{if } A_1 = 1 & \text{then } y = 1 \\
\text{else if } A_3 = 1 \wedge A_4 = 0 & \text{then } y = 0 \\
\text{else if } A_2 = 0 & \text{then } y = 1 \\
\text{else if } A_4 = 0 & \text{then } y = 1 \\
\text{else} & y = 0
\end{array}
$$

where the last test ($A_1 = 0$, matching all the examples left) is written as the default, and it classifies the 8 examples correctly. The DecisionListLearner of aima-python, which takes the first pure test in a fixed order of the literals with no regard to the number of examples it covers, returns a different list of the same kind, with $A_2 = 0 \wedge A_4 = 0 \Rightarrow 0$ as its second rule.
