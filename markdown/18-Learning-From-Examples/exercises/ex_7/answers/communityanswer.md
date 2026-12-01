Let $p = \sum_k p_k$ and $n = \sum_k n_k$ be the counts in $E$, consider only the nonempty subsets $E_k$ (the empty ones contribute nothing to the remainder), and write $q_k = p_k/(p_k+n_k)$ for the fraction of positive examples in $E_k$ and $w_k = (p_k+n_k)/(p+n) > 0$ for its weight, and therefore $\sum_k w_k = 1$. With the entropy of a Boolean variable $B(q) = -q\log_2 q - (1-q)\log_2(1-q)$, the information gain of the attribute is

$$Gain = B\left(\frac{p}{p+n}\right) - \sum_k w_kB(q_k)\ .$$

The fraction of positive examples in $E$ is the weighted average of those of the subsets, since

$$\sum_k w_kq_k = \sum_k\frac{p_k+n_k}{p+n}\cdot\frac{p_k}{p_k+n_k} = \frac{p}{p+n}\ .$$

The function $B$ is strictly concave on $[0,1]$, since $B''(q) = -1/\left(q(1-q)\ln 2\right) < 0$ on $(0,1)$ and $B$ is continuous at the ends. By Jensen's inequality for a strictly concave function, with positive weights,

$$\sum_k w_kB(q_k) \le B\left(\sum_k w_kq_k\right) = B\left(\frac{p}{p+n}\right)\ ,$$

with equality if and only if all the $q_k$ are equal. Hence, $Gain \ge 0$ always, and $Gain > 0$ unless the ratio $p_k/(p_k+n_k)$ is the same for all (nonempty) $k$, which is the claim. Conversely, if all the ratios are equal, they all equal $p/(p+n)$ and the gain is 0; hence, the condition is also necessary.
