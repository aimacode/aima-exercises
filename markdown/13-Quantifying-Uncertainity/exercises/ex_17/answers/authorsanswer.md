If the probability $x$ is known, then successive flips of the coin are independent of each other, since we know that each flip of the coin will land $heads$ with probability $x$. Formally, if $F1$ and $F2$ represent the results of two successive flips, we have

$$P(F1= heads, F2 = heads | x) = x * x = P(F1 = heads | x) P(F2 = heads | x)$$

Thus, the events $F1= heads$ and $F2 = heads$ are independent.

If we do not know the value of $x$, however, the probability of each successive flip is dependent on the result of all previous flips. The reason for this is that each successive flip gives us information to better estimate the probability $x$ (i.e., determining the posterior estimate for $x$ given our prior probability and the evidence we see in the most recent coin flip). This new estimate of $x$ would then be used as our "best guess" of the probability of the coin coming up $heads$ on the next flip. Since this estimate for $x$ is based on all the previous flips we have seen, the probability of the next flip coming up $heads$ depends on how many $heads$ we saw in all previous flips, making them dependent.

For example, if we had a uniform prior over the probability $x$, then one can show that after $n$ flips if $m$ of them come up heads then the probability that the next one comes up heads is $(m+1)/(n+2)$, showing dependence on previous flips.
