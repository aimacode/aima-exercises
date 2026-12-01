The states are the pairs (square, heading), with headings N, S, W, E. If the square ahead is free the robot moves there and keeps its heading with probability 1, and otherwise it picks a new heading uniformly among the free ones and moves one square that way; the sensor is the one of the book (four wall bits, each wrong with probability $\epsilon$). In aima-python this model is `maze_hmm(maze, epsilon, 'bump')`:

```python
bump = maze_hmm(ROOM, 0.2, 'bump')
true, evidence = hmm_sample(bump, 30, random.Random(seed))
path = viterbi(bump, evidence)[0]
```

On the 42-square maze of exercise 15.7, with $\epsilon = 0.2$, 30 steps and 20 runs, the mean Manhattan distance between the Viterbi path and the true path is 0.03 squares, i.e., the path is almost always right. Tracking the same robot with the random-walk model gives a mean error of 2.04 squares, and a random-walk robot tracked with its own model gives 0.67. In this case, therefore, the more constrained policy does give more accurate paths, for two reasons: (i) the transition model rules out most of the sequences that the random walk allows, and hence a noisy observation is often explained by only one path; (ii) after the first bump the heading is known, and each later observation confirms or refutes a whole straight segment of the path. Of course, the gain depends on the maze (in long corridors that look alike the constraint would resolve little ambiguity) and on the observer using the right model, as the error of the random-walk observer shows.
