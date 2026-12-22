This result emphasizes the fact that any statistical fluctuations caused by the random sampling process will result in an apparent information gain.

The easy part is showing that the gain is zero when each subset has the same ratio of positive examples. The gain is defined as

$$B\left(\frac{p}{p+n}\right) - \sum\limits_{k=1}^d \frac{p_k+n_k}{p+n} B\left(\frac{p_k}{p_k+n_k}\right)$$

Since $p = \sum p_k$ and $n = \sum n_k$, if $p_k/(p_k+n_k)$ is the same for all $k$ we must have $p_k/(p_k+n_k)=p/(p+n)$ for all $k$. From this, we obtain

$$\begin{aligned} Gain & = B\left(\frac{p}{p+n}\right) - B\left(\frac{p}{p+n}\right) \frac{1}{p+n} \sum\limits_{k=1}^d p_k+n_k\\ & = B\left(\frac{p}{p+n}\right) - B\left(\frac{p}{p+n}\right) \frac{1}{p+n} (p+n) = 0 \end{aligned}$$

Note that this holds for all values of $p_k+n_k$. To prove that the value is positive elsewhere, we can apply the method of Lagrange multipliers to show that this is the only stationary point; the gain is clearly positive at the extreme values, so it is positive everywhere but the stationary point. In detail, we have constraints $\sum_k p_k= p$ and $\sum_k n_k= n$, and the Lagrange function is

$$\Lambda = B\left(\frac{p}{p+n}\right) - \sum_k \frac{p_k+n_k}{p+n} B\left(\frac{p_k}{p_k+n_k}\right) + \lambda_1\left(p-\sum_k p_k\right) + \lambda_2\left(n-\sum_k n_k\right)\ .$$

Setting its derivatives to zero, we obtain, for each $k$,

$$\begin{aligned} \frac{\partial\Lambda}{\partial p_k} &= -\frac{1}{p+n} B\left(\frac{p_k}{p_k+n_k}\right) + \frac{p_k+n_k}{p+n} \log\frac{p_k}{n_k} \left(\frac{1}{p_k+n_k} - \frac{p_k}{(p_k+n_k)^2}\right) - \lambda_1 = 0 \\ \frac{\partial\Lambda}{\partial n_k} &= -\frac{1}{p+n} B\left(\frac{p_k}{p_k+n_k}\right) + \frac{p_k+n_k}{p+n} \log\frac{p_k}{n_k} \left(\frac{-p_k}{(p_k+n_k)^2}\right) - \lambda_2 = 0 \ . \end{aligned}$$

Subtracting these two, we obtain $\log(p_k/n_k)= (p+n)(\lambda_1-\lambda_2)$ for all $k$, implying that at any stationary point the ratios $p_k/n_k$ must be the same for all $k$. Given the two summation constraints, the only solution is the one given in the question.
