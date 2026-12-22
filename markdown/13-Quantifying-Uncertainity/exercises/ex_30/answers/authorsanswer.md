First we redo the calculations of $P(\mathit{frontier})$ for each model in Figure 12.6. The three models with $P_{1,3}= \mathit{true}$ have probabilities 0.0001, 0.0099, 0.0099; the two models with $P_{1,3}= \mathit{false}$ have probabilities 0.0001, 0.0099. Then

$$\begin{aligned} \mathbf{P}(P_{1,3}\,|\, \mathit{known},b) &= \alpha'\, \langle {0.01}({0.0001} + {0.0099} + {0.0099}),\ {0.99}({0.0001} + {0.0099}) \rangle \\ &\approx \langle {0.0197},{0.9803}\rangle \ . \end{aligned}$$

The four models with $P_{2,2}= \mathit{true}$ have probabilities 0.0001, 0.0099, 0.0099, 0.9801; the one model with $P_{2,2}= \mathit{false}$ has probability 0.0001. Then

$$\begin{aligned} \mathbf{P}(P_{2,2}\,|\, \mathit{known},b) &= \alpha'\, \langle {0.01}({0.0001} + {0.0099} + {0.0099} + {0.9801}),\ {0.99}\times {0.0001} \rangle \\ &\approx \langle {0.9902},{0.0098}\rangle \ . \end{aligned}$$

This means that [2,2] is almost certain death; a probabilistic agent can figure this out and choose [1,3] or [3,1] instead. Its chance of death at this stage will be 0.0197, while a logical agent choosing at random among the three squares will die with probability $(0.0197 + 0.9902 + 0.0197)/3 = 0.3432$. The reason that [2,2] is so much more likely to be a pit in this case is that, for it *not* to be a pit, *both* of [1,3] and [3,1] must contain pits, which is very unlikely. Indeed, as the prior probability of pits tends to 0, the posterior probability of [2,2] tends to 1.
