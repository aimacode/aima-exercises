Sorted, the values are $4, 6, 7, 7, 8, 11, 100$.

The $L_1$ loss $\sum_i\left|y_i - \hat{y}\right|$ is minimized by the *median* of the values, here the fourth of the seven sorted values, $\hat{y} = 7$. In fact, the derivative of the loss with respect to $\hat{y}$ (where it exists) is the number of values below $\hat{y}$ minus the number of values above it, which is negative while fewer than half of the values are below $\hat{y}$ and positive as soon as more than half are. With an odd number of values the minimum is attained at the middle one only. Its minimum is $3+1+0+0+1+4+93 = 102$.

The $L_2$ loss $\sum_i\left(y_i - \hat{y}\right)^2$ is minimized by the *mean* of the values, since its derivative $-2\sum_i(y_i - \hat{y})$ vanishes only at $\hat{y} = \frac{1}{7}\sum_iy_i$ and the loss is strictly convex; here

$$\hat{y} = \frac{7+6+8+4+7+11+100}{7} = \frac{143}{7} \approx 20.43\ .$$

The example shows the difference between the two losses: the single outlier 100 moves the mean far above all the other six values, while the median ignores it, which is why $L_1$ loss is preferred when the data may contain outliers.
