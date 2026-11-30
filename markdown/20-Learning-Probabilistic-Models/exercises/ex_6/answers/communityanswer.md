The model is $P(y \mid x) = \frac{1}{\sqrt{2\pi}\,\sigma}\, e^{-\frac{(y-(\theta_1 x+\theta_2))^2}{2\sigma^2}}$, so the conditional log likelihood of the data is

$$L = \sum_{j=1}^N \log P(y_j \mid x_j) = -N\log\left(\sqrt{2\pi}\,\sigma\right) - \frac{1}{2\sigma^2}\sum_{j=1}^N \left(y_j - \theta_1 x_j - \theta_2\right)^2\ .$$

Setting the partial derivatives to zero:

$$\frac{\partial L}{\partial \theta_1} = \frac{1}{\sigma^2}\sum_j x_j\,(y_j - \theta_1 x_j - \theta_2) = 0, \qquad \frac{\partial L}{\partial \theta_2} = \frac{1}{\sigma^2}\sum_j (y_j - \theta_1 x_j - \theta_2) = 0\ .$$

The second equation gives $\theta_2 = \frac{1}{N}\left(\sum_j y_j - \theta_1 \sum_j x_j\right)$, and substituting it into the first gives

$$\theta_1 = \frac{N\sum_j x_j y_j - \sum_j x_j \sum_j y_j}{N\sum_j x_j^2 - \left(\sum_j x_j\right)^2}\ ,$$

which is defined as long as not all $x_j$ are equal. These are the least-squares estimates: since $\sigma$ only scales the sum of squares, maximizing $L$ in $\theta_1,\theta_2$ is the same as minimizing $\sum_j (y_j - \theta_1 x_j - \theta_2)^2$, for any $\sigma$.

For $\sigma$:

$$\frac{\partial L}{\partial \sigma} = -\frac{N}{\sigma} + \frac{1}{\sigma^3}\sum_j (y_j - \theta_1 x_j - \theta_2)^2 = 0 \quad\Longrightarrow\quad \sigma = \sqrt{\frac{1}{N}\sum_{j=1}^N (y_j - \theta_1 x_j - \theta_2)^2}\ ,$$

with $\theta_1,\theta_2$ at their ML values, i.e., $\sigma$ is the root-mean-square residual of the fitted line. (The derivative is positive for smaller $\sigma$ and negative for larger, so this is a maximum; if the points lie exactly on a line, the residual is 0 and the likelihood is unbounded as $\sigma \to 0$.)
