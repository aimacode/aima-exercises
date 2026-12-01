**a.** Let $X_1 \sim N(\mu_1, \sigma_1^2)$ and $P(X_2 \mid X_1 = x_1) = N(a x_1 + b, \sigma_2^2)$. Then

$$P(x_1, x_2) = \frac{1}{2\pi\sigma_1\sigma_2} \exp\left(-\frac{(x_1 - \mu_1)^2}{2\sigma_1^2} - \frac{(x_2 - a x_1 - b)^2}{2\sigma_2^2}\right),$$

and the exponent is a quadratic form in $(x_1, x_2)$, negative definite, so the joint distribution is a multivariate Gaussian. Its parameters are most easily found by writing $X_2 = a X_1 + b + Z$, with $Z \sim N(0, \sigma_2^2)$ independent of $X_1$: the mean is $(\mu_1, a\mu_1 + b)$, and

$$\mathrm{Var}(X_2) = a^2 \sigma_1^2 + \sigma_2^2,\qquad \mathrm{Cov}(X_1, X_2) = a\,\mathrm{Var}(X_1) = a \sigma_1^2,$$

so that the covariance matrix is

$$\Sigma = \begin{pmatrix} \sigma_1^2 & a\sigma_1^2 \\ a\sigma_1^2 & a^2\sigma_1^2 + \sigma_2^2 \end{pmatrix}.$$

For instance, with $\mu_1 = 1$, $\sigma_1 = 2$, $a = 0.5$, $b = -1$, $\sigma_2 = 1$ one gets $\Sigma = \begin{pmatrix} 4 & 2 \\ 2 & 2 \end{pmatrix}$, which agrees with the sample covariance of 20000 samples drawn from the network.

**b.** Order the variables topologically, and assume by induction that $X_1, \ldots, X_{n-1}$ are jointly Gaussian. In a linear Gaussian network $X_n = \sum_{i \in Pa(n)} a_i X_i + b + Z$, with $Z \sim N(0, \sigma^2)$ independent of $X_1, \ldots, X_{n-1}$ (and the root nodes are Gaussian). Then $(X_1, \ldots, X_n)$ is an affine transformation of the vector $(X_1, \ldots, X_{n-1}, Z)$, which is Gaussian, since its two parts are Gaussian and independent; and an affine transformation of a Gaussian vector is Gaussian. (Equivalently, $P(x_1, \ldots, x_n) = P(x_1, \ldots, x_{n-1}) P(x_n \mid x_{pa(n)})$ is the exponential of minus the sum of two quadratic forms, the first positive definite in $x_1, \ldots, x_{n-1}$ and the second, $(x_n - \sum_i a_i x_i - b)^2 / 2\sigma^2$, positive semidefinite and zero only if $x_n$ is determined by the other variables. The quadratic part of their sum is therefore positive definite in $x_1, \ldots, x_n$, and the density is Gaussian.) The base case is a single Gaussian root, and the claim follows for all $n$.
