**a.** $n^{2n}$. There are $n$ vehicles in $n^2$ locations, so roughly (ignoring the one-per-square constraint) $(n^2)^n = n^{2n}$ states.

**b.** $5^n$.

**c.** Manhattan distance, i.e., $|(n-i+1)-x_i| + |n-y_i|$. This is exact for a lone vehicle.

**d.** Only (iii) $\min\{h_1,\ldots,h_n\}$. The explanation is nontrivial as it requires two observations. First, let the *work* $W$ in a given solution be the total *distance* moved by all vehicles over their joint trajectories; that is, for each vehicle, add the lengths of all the steps taken. We have $W \geq \sum_i h_i \geq n\cdot \min\{h_1,\ldots,h_n\}$. Second, the total work we can get done per step is $\leq n$. (Note that for every car that jumps 2, another car has to stay put (move 0), so the total work per step is bounded by $n$.) Hence, completing all the work requires at least $n \cdot \min\{h_1,\ldots,h_n\}/n = \min\{h_1,\ldots,h_n\}$ steps.
