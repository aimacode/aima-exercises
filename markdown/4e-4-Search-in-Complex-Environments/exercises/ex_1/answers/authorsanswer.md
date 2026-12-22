**a.** False. Such an algorithm will reach a local optimum and stop (or wander on a plateau).

**b.** False. If the temperature is fixed the algorithm always has a certain amount of randomness, so when it stops there is no guarantee it will be in an optimal state. Cooling slowly towards zero is the key to optimality.

**c.** False. The intervening neighbor could be a local minimum and the current state is on another slope leading to a local maximum. Consider, for example, starting at the state valued 5 in the linear sequence 7,6,5,0,9,0,0.

**d.** True. For any given sequence of actions and observations, removing spurious action outcomes can only eliminate states from the final belief state. (The formal proof is straightforward.)

**e.** False. Stochastic hill climbing chooses from the uphill moves at random, but, unlike simulated annealing, it stops if there are none, so it still gets trapped in local optima.

**f.** False. With a fixed step size gradient descent can overshoot and oscillate or diverge; e.g., for $f(x)=x^2$ and step size $\alpha$, $x \leftarrow x-2\alpha x=(1-2\alpha)x$, which oscillates forever for $\alpha=1$ and diverges for $\alpha>1$.

**g.** False. While convexity implies that gradient descent will find a global optimum, the converse is not true. A function can have no local optima other than the global one without being convex&mdash;e.g., in one dimension, it just needs to be strictly decreasing/increasing to the left/right of the global optimum.
