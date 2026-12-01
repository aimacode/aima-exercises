The experiment can be run with `maze_hmm` of aima-python on a maze of the kind of Figure 15.7, with 42 free squares (the rows `....#.....##....`, `.##...#.#....#..`, `..#.#...#.##...#` and `....#.#......#..` inside a border of walls). I let the robot start uniformly in the northwest quadrant (rows 1 and 2, columns 1 to 8) and at each step move, with probability $b$, to a free south or east neighbour chosen uniformly, and otherwise to a uniformly chosen free neighbour. I compare an observer that filters with the HMM of the book (uniform prior and uniform random walk) with one that knows the true prior and transition model. In both cases I measure the error as the Manhattan distance between the most likely square of the filtered distribution and the true square, averaged over 30 steps and 150 runs.

| $\epsilon$ | $b$ | fixed HMM | true model | excess |
|---|---|---|---|---|
| 0.05 | 0.0 | 0.619 | 0.301 | 0.318 |
| 0.05 | 0.5 | 0.645 | 0.319 | 0.326 |
| 0.05 | 0.9 | 0.556 | 0.214 | 0.342 |
| 0.2 | 0.0 | 3.275 | 1.953 | 1.323 |
| 0.2 | 0.5 | 2.837 | 1.606 | 1.231 |
| 0.2 | 0.9 | 2.977 | 0.965 | 2.012 |

With accurate sensing ($\epsilon = 0.05$) the wrong model costs about 0.3 squares whatever the bias. In fact, a few observations suffice to pin down the location and the transition model matters mostly in the first steps, where the wrong (uniform) prior also does most of its damage. With noisy sensing ($\epsilon = 0.2$) much of the information comes from the transition model, and the excess error grows with the bias: for $b = 0.9$ the true model tracks the robot within about one square. In contrast, the fixed model does about as well as for $b = 0$ (the robot drifts into the southeast corner, which is rather easy to recognize); however, it cannot exploit the predictability of the motion. The difference between $b = 0$ and $b = 0.5$ is within the noise of 150 runs. Hence, the effect of the bias is clear only for strong tendencies. For path accuracy I ran the Viterbi algorithm on the same runs and measured the mean Manhattan distance between the most likely path and the true one:

| $\epsilon$ | $b$ | fixed HMM | true model | excess |
|---|---|---|---|---|
| 0.05 | 0.0 | 0.065 | 0.063 | 0.003 |
| 0.05 | 0.5 | 0.063 | 0.045 | 0.018 |
| 0.05 | 0.9 | 0.029 | 0.016 | 0.012 |
| 0.2 | 0.0 | 1.689 | 1.001 | 0.688 |
| 0.2 | 0.5 | 1.501 | 0.818 | 0.684 |
| 0.2 | 0.9 | 1.221 | 0.322 | 0.899 |

The path is much more accurate than the filtered location, since each of its squares is estimated from the whole observation sequence, and the later observations correct most of the damage of the wrong prior. With accurate sensing the wrong model thus costs almost nothing, while with noisy sensing the excess error has the same pattern as for localization (about the same for $b = 0$ and $b = 0.5$, larger for $b = 0.9$), although it is about half as large.
