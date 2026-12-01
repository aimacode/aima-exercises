With the features $(x_1, x_1 x_2)$ the four examples become

| input $(x_1, x_2)$ | $(-1,-1)$ | $(-1,1)$ | $(1,-1)$ | $(1,1)$ |
|---|---|---|---|---|
| output | $-1$ | $+1$ | $+1$ | $-1$ |
| $(x_1,\ x_1 x_2)$ | $(-1, 1)$ | $(-1, -1)$ | $(1, -1)$ | $(1, 1)$ |

that is, the positive examples lie on the line $x_1 x_2 = -1$ and the negative ones on the line $x_1 x_2 = 1$, at $x_1 = \pm 1$ in both cases. In this space XOR is simply $y = -x_1 x_2$, and the maximal margin separator is the horizontal line $x_1 x_2 = 0$ (i.e., $\textbf{w} = (0, -1)$ and $b = 0$, positive below the line and negative above), midway between the two lines of examples, with all four points as support vectors. The margin, i.e., the distance from the separator to the closest examples, is 1 (the band free of examples between the two classes has width 2); a tilted line would come closer to one of the points $(\pm 1, \pm 1)$, and therefore no other line does better.

Back in the input space the separator $x_1 x_2 = 0$ is the union of the two axes $x_1 = 0$ and $x_2 = 0$, and the classifier $\text{sign}(-x_1 x_2)$ is positive in the second and fourth quadrants and negative in the first and third; the four inputs lie one per quadrant, at distance 1 from both axes.
