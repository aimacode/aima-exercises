The $L_1$ loss is minimized by the median, in this case 7, and the $L_2$ loss by the mean, in this case $143/7$.

For the first, suppose we have an odd number $2n+1$ of elements $y_{-n} \le \dots \le y_0 \le \dots \le y_{n}$. For $n=0$, $\hat{y} = y_0$ is the median and minimizes the loss. Then, observe that the $L_1$ loss for $n+1$ is

$$\frac{1}{2n+3} \sum_{i=-(n+1)}^{n+1} |\hat{y} - y_i| = \frac{1}{2n+3} \left(|\hat{y} - y_{n+1}| + |\hat{y} - y_{-(n+1)}|\right) + \frac{1}{2n+3} \sum_{i=-n}^{n} |\hat{y} - y_i|$$

The first term is equal to $|y_{n+1} - y_{-(n+1)}|/(2n+3)$ whenever $y_{-(n+1)} \le \hat{y} \le y_{n+1}$, in particular for $\hat{y}=y_0$, and is strictly larger otherwise. But by inductive hypothesis the second term also is minimized by $\hat{y} = y_0$, the median.

For the second, notice that as the $L_2$ loss of $\hat{y}$ given data $y_1,\dots,y_n$

$$\frac{1}{n} \sum_i (\hat{y} - y_i)^2$$

is differentiable we can find critical points:

$$0 = \frac{2}{n} \sum_i (\hat{y} - y_i)$$

or $\hat{y} = (1/n) \sum_i y_i$. Taking the second derivative we see this is the unique local minimum, and thus the global minimum as the loss is infinite when $\hat{y}$ tends to either infinity.
