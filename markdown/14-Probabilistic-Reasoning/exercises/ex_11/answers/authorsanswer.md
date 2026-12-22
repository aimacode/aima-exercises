This exercise is a little tricky and will appeal to more mathematically oriented students.

**a.** The basic idea is to multiply the two densities, match the result to the standard form for a multivariate Gaussian, and hence identify the entries in the inverse covariance matrix. Let's begin by looking at the multivariate Gaussian. From Appendix A we have

$$P(\mathbf{x}) = \frac{1}{\sqrt{(2\pi)^n |\Sigma|}}e^{-\frac{1}{2}\left( (\mathbf{x}-\boldsymbol{\mu})^\top \Sigma^{-1} (\mathbf{x}-\boldsymbol{\mu})\right)}\ ,$$

where $\boldsymbol{\mu}$ is the mean vector and $\Sigma$ is the covariance matrix. In our case, $\mathbf{x}$ is $(x_1\ x_2)^\top$ and let the (as yet) unknown $\boldsymbol{\mu}$ be $(m_1\ m_2)^\top$. Suppose the inverse covariance matrix is

$$\Sigma^{-1} = \left(\begin{array}{cc}{c} & {d} \\ {d} & {e} \end{array}\right)$$

Then, if we multiply out the exponent, we obtain

$$\begin{array}{lll} -\frac{1}{2}\left((\mathbf{x}-\boldsymbol{\mu})^\top \Sigma^{-1} (\mathbf{x}-\boldsymbol{\mu})\right) = \\ \qquad -\frac{1}{2}\left(c(x_1-m_1)^2 + 2d(x_1-m_1)(x_2-m_2) + e (x_2-m_2)^2\right) \end{array}$$

Looking at the distributions themselves, we have

$$P(x_1) = \frac{1}{\sigma_1\sqrt{2\pi}} e^{-(x_1-\mu_1)^2/(2\sigma_1^2)}$$

and

$$P(x_2|x_1) = \frac{1}{\sigma_2\sqrt{2\pi}} e^{-(x_2-(ax_1+b))^2/(2\sigma_2^2)}$$

hence

$$P(x_1,x_2) = \frac{1}{\sigma_1\sigma_2(2\pi)} e^{-(\sigma_2^2(x_1-\mu_1)^2 + \sigma_1^2(x_2-(ax_1+b))^2)/(2\sigma_1^2\sigma_2^2)}$$

We can obtain equations for $c$, $d$, and $e$ by picking out the coefficients of $x_1^2$, $x_1x_2$, and $x_2^2$:

$$\begin{aligned} c & = (\sigma_2^2 + a^2\sigma_1^2)/\sigma_1^2\sigma_2^2 \\ 2d & = -2a/\sigma_2^2\\ e & = 1/\sigma_2^2 \end{aligned}$$

We can check these by comparing the normalizing constants.

$$\frac{1}{\sigma_1\sigma_2(2\pi)} = \frac{1}{\sqrt{(2\pi)^n |\Sigma|}} = \frac{1}{(2\pi)\sqrt{1/|\Sigma^{-1}|}} = \frac{1}{(2\pi)\sqrt{1/(ce-d^2)}}$$

from which we obtain the constraint

$$ce-d^2 = 1/\sigma_1^2\sigma_2^2$$

which is easily confirmed. Similar calculations yield $m_1$ and $m_2$, and plugging the results back shows that $P(x_1,x_2)$ is indeed multivariate Gaussian. The covariance matrix is

$$\Sigma = {\left(\begin{array}{cc}{c} & {d} \\ {d} & {e} \end{array}\right)}^{-1} = \frac{1}{ce-d^2} {\left(\begin{array}{cc}{e} & {-d} \\ {-d} & {c} \end{array}\right)} = {\left(\begin{array}{cc}{\sigma_1^2} & {a\sigma_1^2} \\ {a\sigma_1^2} & {\sigma_2^2 + a^2\sigma_1^2} \end{array}\right)}$$

**b.** The induction is on $n$, the number of variables. The base case for $n= 1$ is trivial. The inductive step asks us to show that if any $P(x_1,\ldots,x_n)$ constructed with linear&ndash;Gaussian conditional densities is multivariate Gaussian, then any $P(x_1,\ldots,x_n,x_{n+1})$ constructed with linear&ndash;Gaussian conditional densities is also multivariate Gaussian. Without loss of generality, we can assume that $X_{n+1}$ is a leaf variable added to a network defined in the first $n$ variables. By the product rule we have

$$\begin{aligned} P(x_1,\ldots,x_n,x_{n+1}) &= P(x_{n+1}|x_1,\ldots,x_n) P(x_1,\ldots,x_n)\\ &= P(x_{n+1}|\mathit{Parents}(X_{n+1})) P(x_1,\ldots,x_n) \end{aligned}$$

which, by the inductive hypothesis, is the product of a linear Gaussian with a multivariate Gaussian. Extending the argument of part (a), this is in turn a multivariate Gaussian of one higher dimension.
