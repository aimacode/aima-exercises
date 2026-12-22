

Suppose that in a Bayesian network containing an unobserved variable $Y$, all the variables in the Markov blanket $\mathit{MB}(Y)$ have been observed. Suppose we now remove the node $Y$ from the network. $Y$'s parents lose a child, and $Y$'s children lose a parent. The CPTs for $Y$'s children given their now-reduced sets of parents are reset to <i>arbitrary</i> values. Prove that the posterior distribution $Q(X_i|mb(Y))$ for any other unobserved variable $X_i$ in the new network is identical to $P(X_i|mb(Y))$ in the original network.
