The probit model for a Boolean child $Y$ with one continuous parent $X$ is $P(y \mid x) = \Phi((x-\mu)/\sigma)$ (or with $-x$ for a decreasing relation), which can be read as a hard threshold on $x$ whose position is perturbed by Gaussian noise.

**a.** With continuous parents $X_1,\ldots,X_k$, apply the same soft threshold to a linear combination of the parents:

$$P(y \mid x_1,\ldots,x_k) = \Phi\!\left(\frac{w_1x_1+\cdots+w_kx_k-\mu}{\sigma}\right).$$

The weights $w_i$ say how much, and in which direction, each parent pushes the child, and the latent-variable reading is unchanged: $y$ is true when $\sum_i w_ix_i$ plus Gaussian noise exceeds $\mu$. (Since $\mathbf{w}$ can be scaled, one may fix $\sigma=1$.) The decision boundary is the hyperplane $\sum_i w_ix_i=\mu$.

**b.** *Ordered values* $y_1<y_2<\cdots<y_m$ (e.g., gears). Use one latent quantity $L=\sum_i w_ix_i + \epsilon$, with $\epsilon\sim N(0,\sigma^2)$, and $m-1$ thresholds $\mu_1<\cdots<\mu_{m-1}$; the child takes value $y_j$ when $\mu_{j-1} < L \le \mu_j$ (with $\mu_0=-\infty$, $\mu_m=+\infty$). Each threshold splits the values into the two sets $\{y_1,\ldots,y_j\}$ and $\{y_{j+1},\ldots,y_m\}$, and

$$P(Y \le y_j \mid \mathbf{x}) = \Phi\!\left(\frac{\mu_j-\mathbf{w}\cdot\mathbf{x}}{\sigma}\right), \qquad
P(Y = y_j \mid \mathbf{x}) = \Phi\!\left(\frac{\mu_j-\mathbf{w}\cdot\mathbf{x}}{\sigma}\right)-\Phi\!\left(\frac{\mu_{j-1}-\mathbf{w}\cdot\mathbf{x}}{\sigma}\right).$$

This is the ordered probit; it uses one weight vector and $m-1$ thresholds, and higher speed or slope moves probability mass smoothly from lower to higher gears.

*Unordered values* (bus, train, car). A single latent axis would impose an order that does not exist, so there are two natural options.
(i) A tree of binary splits: a probit with its own weights decides between two sets of values (e.g., $\{bus, train\}$ against $\{car\}$, public versus private transport), then another probit decides within the chosen set, and so on; $P(Y=v \mid \mathbf{x})$ is the product of the probits along the path to $v$. This needs $m-1$ binary models, and the result depends on the chosen tree, which should group similar alternatives.
(ii) One latent utility per value, $L_j = \mathbf{w}_j\cdot\mathbf{x} + \epsilon_j$ with Gaussian $\epsilon_j$, and $Y$ is the value with the largest $L_j$ (the multinomial probit). Its probabilities are integrals of a multivariate normal with no closed form beyond two values; replacing the Gaussian noise with Gumbel noise gives the closed-form softmax, the multinomial version of the logit.
