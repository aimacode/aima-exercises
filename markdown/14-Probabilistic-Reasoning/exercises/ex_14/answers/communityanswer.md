**a.** Network (ii) is correct: it is the causal model, in which each measurement depends on the true number of stars and on the focus of its own telescope, and the two telescopes are independent of each other given $N$.

Network (iii) is also correct. It corresponds to the ordering $M_1, M_2, N, F_1, F_2$: the first three nodes are fully connected, so no independence is asserted among them, and the parents of $F_1$ are $\{M_1, N\}$ and those of $F_2$ are $\{M_2, N\}$, which matches the true model, where $F_1$ is independent of $M_2$ and $F_2$ given $N$ and $M_1$ (and symmetrically for $F_2$).

Network (i) is not correct. For example, it asserts that $M_1$ and $M_2$ are independent when nothing is observed, whereas both depend on $N$; and it asserts that $N$ is independent of $F_1$ given $M_1$ and $M_2$, whereas knowing that telescope 1 was out of focus makes a larger $N$ more likely for the same measurements.

**b.** Network (ii) is the best one. It has the fewest arcs, it is causal, so its CPTs are the natural quantities to estimate ($P(M_i \mid N, F_i)$ comes straight from the description of the error model), and it is easy to extend with more telescopes. Network (iii) needs CPTs such as $P(N \mid M_1, M_2)$ and $P(F_1 \mid M_1, N)$, which are larger and much harder to assess.

**c.** I read "a small possibility $e$ of error by up to one star in each direction" as: with probability $e$ the count is one too high, with probability $e$ one too low, and otherwise correct. When the telescope is out of focus (probability $f$) and $N\le 3$, the measured count is 0. Then $P(M_1 \mid N)$, summing over $F_1$, is

| | $M_1=0$ | $M_1=1$ | $M_1=2$ | $M_1=3$ | $M_1=4$ |
|:-:|:-:|:-:|:-:|:-:|:-:|
| $N=1$ | $f+e(1-f)$ | $(1-2e)(1-f)$ | $e(1-f)$ | 0 | 0 |
| $N=2$ | $f$ | $e(1-f)$ | $(1-2e)(1-f)$ | $e(1-f)$ | 0 |
| $N=3$ | $f$ | 0 | $e(1-f)$ | $(1-2e)(1-f)$ | $e(1-f)$ |

(For $N=3$ an undercount by three or more stars gives 0.) Each row sums to 1. If instead $e$ is read as the total probability of an error, split equally between the two directions, each $e$ above becomes $e/2$ and each $1-2e$ becomes $1-e$.

**d.** $M_1=1$ is possible if telescope 1 is in focus and $N\in\{0,1,2\}$, or if it is out of focus and $N\ge 4$ (an undercount by at least 3 that leaves 1). $M_2=3$ is possible if telescope 2 is in focus and $N\in\{2,3,4\}$, or out of focus and $N\ge 6$. The intersection is

$$N \in \{2, 4\} \cup \{6, 7, 8, \ldots\}.$$

$N=2$ means both in focus, $N=4$ telescope 1 out of focus and telescope 2 in focus with an undercount of one, $N\ge 6$ both out of focus.

**e.** The posterior is $P(N \mid M_1=1, M_2=3) \propto P(N)\,P(M_1=1 \mid N)\,P(M_2=3 \mid N)$, and the likelihoods are
- $N=2$: $e(1-f)\cdot e(1-f) \approx e^2$;
- $N=4$: $f\,P(\text{undercount by }3)\cdot e(1-f) \approx e f\,u_3$;
- $N\ge6$: $f\,P(\text{undercount by }N-1)\cdot f\,P(\text{undercount by }N-3) \approx f^2 u_{N-1}u_{N-3}$.

To compute the answer one needs two things that the problem does not give: the prior $P(N)$ and the distribution $u_k$ of the size of the undercount when a telescope is out of focus. Since $f$ is much smaller than $e$, the likelihood of $N=2$ is larger than the others by a factor of order $e/f$ or more, so with any prior that is not strongly biased against 2 stars the most likely number is $N=2$. Only if the prior made $N=4$ (or larger) much more probable than $N=2$, by a factor comparable to $e/(f u_3)$, would the answer change.
