**a.** See the figure below.

**b.** Given nodes 1&ndash;6, we would need to look at 7 and 8: if they were both $+\infty$ then the values of the min node and chance node above would also be $+\infty$ and the best move would change. Given nodes 1&ndash;7, we do not need to look at 8. Even if it is $+\infty$, the min node cannot be worth more than $-1$, so the chance node above cannot be worth more than $-0.5$, so the best move won't change.

**c.** The worst case is if either of the third and fourth leaves is $-2$, in which case the chance node above is 0. The best case is where they are both 2, then the chance node has value 2. So it must lie between 0 and 2.

**d.** See figure.

![trivial-chance-solution-figure](https://aimacode.github.io/aima-exercises/figures/trivial-chance-solution.svg)

*Pruning with chance nodes solution.*
