The question leaves the model open, so I fix the assumptions first: the bag has $N$ candies whose flavors are i.i.d. given the bag type $h_i$ (lime with probability $\theta_i$, with $\theta = 0, 0.25, 0.5, 0.75, 1$ and prior $\langle 0.1, 0.2, 0.4, 0.2, 0.1\rangle$ as in the chapter); Ann eats each candy she unwraps; and Bob, who sees what Ann has unwrapped, pays for the $M$ remaining candies his expected utility $M\,E[u_B]$, so that Ann gets the whole surplus (a different split of the surplus changes the numbers, not the structure). Here $u_A(\theta) = c_A(1-\theta) + \ell_A\theta$ is Ann's expected utility of one candy from a bag of lime fraction $\theta$, and similarly $u_B$.

**Structure of the problem.** After observing $d$ ($c$ cherries and $l$ limes, $M = N-c-l$ left), Ann can sell, getting $M\,E[u_B(\theta)\mid d]$, or unwrap one more candy, getting its utility to her and moving to a new belief state. This is an optimal stopping problem (an MDP whose states are the counts $(c,l)$), solved by backward induction:

$$V(c,l) = \max\Big\{ M\,E[u_B \mid d],\ \ P(\text{lime}\mid d)\,\big(\ell_A + V(c,l+1)\big) + P(\text{cherry}\mid d)\,\big(c_A + V(c+1,l)\big) \Big\},\qquad V = 0 \text{ when } M = 0\ ,$$

with $P(\text{lime}\mid d) = E[\theta\mid d]$. Keeping the bag is the same as unwrapping everything.

Since $u_A$ and $u_B$ are linear in $\theta$, the value of selling relative to keeping depends only on $\delta(\theta) = u_B(\theta) - u_A(\theta)$, also linear. This gives the key observations:

- if $\delta(\theta_i)$ has the same sign for all hypotheses still possible, no observation can change the decision, so Ann should act at once (sell if $\delta \ge 0$, keep otherwise);
- unwrapping is worthwhile only while the possible hypotheses disagree on the sign of $\delta$, and it costs $\delta$ per candy (the candy is worth more to Bob than to Ann) when selling is the right decision. The trade-off is between this cost, paid on each candy unwrapped, and the value of information, which grows with the number $M$ of candies affected by the decision; so the larger the bag, the more testing pays.

**Example.** Take $c_A = 2$, $\ell_A = 1$ (Ann prefers cherry) and $c_B = 1$, $\ell_B = 4$ (Bob likes lime much more). Then $\delta(\theta) = 4\theta - 1$, negative only for $h_1$ ($\theta = 0$) and zero for $h_2$. With the prior, $E[\theta] = 0.5$, so selling at once gives $N\,u_B(0.5) = 2.5N$, against $N\,u_A(0.5) = 1.5N$ for keeping. The only risk in selling is that the bag is all cherry ($h_1$), in which case Ann would rather keep it; and the first lime rules $h_1$ out. So the only candidate policies are "sell now" and "unwrap until the first lime, then sell" (keeping the bag if no lime ever appears). For the second, with $K$ the number of candies unwrapped, $E[K \mid h_i] = (1-(1-\theta_i)^N)/\theta_i$ for $\theta_i > 0$ and $K = N$ under $h_1$, and its expected utility is

$$0.1 \cdot 2N + \sum_{i=2}^{5} P(h_i)\Big(N\,u_B(\theta_i) - E[K\mid h_i]\,\delta(\theta_i)\Big) \approx 2.6N - 1.63$$

(the $(1-\theta)^N$ terms are negligible for $N$ larger than about 15). Testing gains $0.1N$ (selling an all-cherry bag would lose $N$ with probability 0.1) and costs about $0.4\cdot 2\cdot 1 + 0.2\cdot\frac{4}{3}\cdot 2 + 0.1\cdot 1\cdot 3 = 1.63$ in candies unwrapped before the first lime. Solving the recursion above exactly confirms this:

- for $N \le 16$, Ann should sell the bag unopened, with expected utility $2.5N$ (e.g., $25$ for $N = 10$);
- for $N \ge 17$, she should unwrap until the first lime and then sell, with expected utility $2.6N - 1.63$ (e.g., $50.37$ for $N = 20$, against $50$ for selling at once and $30$ for keeping).

With other utilities the optimal policy can have more interesting stopping rules (e.g., when $\delta$ changes sign between $\theta = 0.5$ and $\theta = 0.75$, Ann must estimate the lime fraction, not just detect a lime), but it is always found by the same backward induction, whose expected utility at $(0,0)$ is the value of the optimal procedure.
