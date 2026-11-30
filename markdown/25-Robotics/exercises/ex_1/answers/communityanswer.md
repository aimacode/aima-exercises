The second column of the sensor table should read $P(\neg z \mid x_i)$. I assume that the robot observes $z$, so the particle weights are $w = (0.8, 0.4, 0.1, 0.1)$ for $x_1, \ldots, x_4$. With the uniform prior, the true posterior is
$$P(x_i \mid z) = \frac{w_i}{\sum_j w_j} = \left(\tfrac{4}{7}, \tfrac{2}{7}, \tfrac{1}{14}, \tfrac{1}{14}\right) = (0.5714,\ 0.2857,\ 0.0714,\ 0.0714)\ .$$

**a.** Let $n_i$ be the number of the $N$ initial particles at $x_i$; $(n_1,\ldots,n_4)$ is multinomial with parameters $N$ and $\frac{1}{4}$ each. Given the counts, the resampled particle is at $x_i$ with probability $n_i w_i / \sum_j n_j w_j$, so
$$Q_N(x_i) = \sum_{n_1+\cdots+n_4 = N} \frac{N!}{n_1!\cdots n_4!}\,\frac{1}{4^N}\ \frac{n_i w_i}{\sum_j n_j w_j}\ .$$
For $N = 1$ the single particle is resampled whatever its weight, so $Q_1$ is uniform. Evaluating the sum exactly:

| $N$ | $Q_N(x_1)$ | $Q_N(x_2)$ | $Q_N(x_3)$ | $Q_N(x_4)$ | $KL(Q_N, P)$ | $KL(P, Q_N)$ |
|---|---|---|---|---|---|---|
| 1 | 0.2500 | 0.2500 | 0.2500 | 0.2500 | 0.3863 | 0.3316 |
| 2 | 0.3681 | 0.3042 | 0.1639 | 0.1639 | 0.1293 | 0.1149 |
| 3 | 0.4302 | 0.3145 | 0.1277 | 0.1277 | 0.0563 | 0.0519 |
| 4 | 0.4661 | 0.3141 | 0.1099 | 0.1099 | 0.0295 | 0.0278 |
| 5 | 0.4886 | 0.3115 | 0.1000 | 0.1000 | 0.0176 | 0.0168 |
| 6 | 0.5037 | 0.3086 | 0.0939 | 0.0939 | 0.0115 | 0.0111 |
| 7 | 0.5143 | 0.3060 | 0.0898 | 0.0898 | 0.0080 | 0.0078 |
| 8 | 0.5221 | 0.3039 | 0.0870 | 0.0870 | 0.0059 | 0.0058 |
| 9 | 0.5281 | 0.3021 | 0.0849 | 0.0849 | 0.0045 | 0.0044 |
| 10 | 0.5328 | 0.3006 | 0.0833 | 0.0833 | 0.0036 | 0.0035 |
| $\infty$ | 0.5714 | 0.2857 | 0.0714 | 0.0714 | 0 | 0 |

(For example, for $N = 2$: with probability $\frac{1}{16}$ both particles are at $x_1$; with probability $\frac{2}{16}$ one is at $x_1$ and one at $x_2$, and then $x_1$ is chosen with probability $\frac{0.8}{1.2}$; and so on.) As $N \to \infty$ the counts $n_i/N \to \frac{1}{4}$, and $Q_N$ tends to the true posterior. For finite $N$ the distribution is pulled towards the prior: the unlikely locations $x_3, x_4$ are overrepresented and $x_1$ underrepresented, because the normalizing constant $\sum_j n_j w_j$ is itself random.

**b.** The KL divergences, with natural logarithms, are in the last two columns of the table: $KL(Q_N, P) = \sum_i Q_N(x_i)\ln\frac{Q_N(x_i)}{P(x_i)}$ with $P$ the true posterior, and the reverse direction for comparison. Both decrease roughly as $1/N^2$ for large $N$ (the bias of $Q_N$ is of order $1/N$), from $0.386$ for $N = 1$ to $0.0036$ for $N = 10$, and are 0 for $N = \infty$.

**c.** The bias comes from the random normalizer $\sum_j n_j w_j$: when it is the same for every possible particle set, $Q_N(x_i) = E[n_i]w_i/\text{const}$ is exactly the posterior. Each of the following changes of the problem makes this happen:

1. *An uninformative sensor*: if $P(z \mid x_i)$ is the same for all $i$ (e.g., all equal to 0.5), all weights are equal, the resampled particle is distributed as the initial ones, i.e., uniformly, and the posterior is also uniform.
2. *A known initial location*: if the prior puts all its mass on one location (so the $N$ samples are all at the same place), the resampled particle is at that location with probability 1, which is also the posterior.
3. More generally, if the sensor likelihood is the same at all locations that have nonzero prior probability (e.g., the robot is known to be in $x_3$ or $x_4$, between which the sensor cannot distinguish), the estimator is unbiased for every $N$.
