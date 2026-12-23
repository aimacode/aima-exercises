There are a couple of ways to solve this problem. Here, we show the indicator variable method, in which the values 0 and 1 of the variables appear as exponents. Assume we have a child variable $Y$ with parents $X_1,\ldots,X_k$ and let the range of each variable be $\{0,1\}$. Let the noisy-OR parameters be $q_i = P(Y= 0 | X_i= 1, X_{-i}= 0)$. The noisy-OR model then asserts that

$$P(Y= 1|x_1,\ldots,x_k) = 1 - \prod_{i= 1}^k q_i^{x_i}\ .$$

Assume we have $m$ complete-data samples with values $y_j$ for $Y$ and $x_{ij}$ for each $X_i$. The conditional log likelihood for $P(Y|X_1,\ldots,X_k)$ is given by

$$\begin{aligned} L &= \sum_j \log \left(1- \prod_l q_l^{x_{lj}}\right)^{y_j} \left(\prod_l q_l^{x_{lj}}\right)^{1-y_j}\\ &= \sum_j y_j\log \left(1- \prod_l q_l^{x_{lj}}\right) + (1-y_j)\sum_l x_{lj}\log q_l \end{aligned}$$

The gradient with respect to each noisy-OR parameter is

$$\begin{aligned} \frac{\partial L}{\partial q_i} &= \sum_j - \frac{y_j x_{ij} \prod_l q_l^{x_{lj}}}{q_i\left(1- \prod_l q_l^{x_{lj}}\right)} + \frac{(1-y_j)x_{ij}}{q_i} \\ &= \sum_j \frac{x_{ij}\left(1-y_j- \prod_l q_l^{x_{lj}}\right)}{q_i\left(1- \prod_l q_l^{x_{lj}}\right)} \end{aligned}$$

Setting these derivatives to zero gives no closed-form solution in general, so the maximum-likelihood parameters are found by gradient ascent on $L$, keeping each $q_i$ between 0 and 1.
