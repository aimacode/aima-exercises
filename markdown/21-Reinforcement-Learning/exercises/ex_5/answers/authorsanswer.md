This utility estimation function is similar to the linear function approximator of the chapter, $\hat{U}_{\theta}(x,y) = \theta_0 + \theta_1 x + \theta_2 y$, but adds a term to represent Euclidean distance to the goal on a grid. Using the TD update rule for the parameters,

$$\theta_i \leftarrow \theta_i + \alpha\,[R(s,a,s') + \gamma\,\hat{U}_{\theta}(s') - \hat{U}_{\theta}(s)]\,\frac{\partial \hat{U}_{\theta}(s)}{\partial \theta_i}\ ,$$

the update equations are the same for $\theta_0$ through $\theta_2$, and the new parameter $\theta_3$ can be calculated by taking the derivative with respect to $\theta_3$. With $s = (x,y)$ and the TD error $\delta = R(s,a,s') + \gamma\,\hat{U}_{\theta}(s') - \hat{U}_{\theta}(s)$:

$$\begin{aligned} \theta_0 &\leftarrow \theta_0 + \alpha\,\delta \ ,\\ \theta_1 &\leftarrow \theta_1 + \alpha\,\delta\, x \ ,\\ \theta_2 &\leftarrow \theta_2 + \alpha\,\delta\, y \ ,\\ \theta_3 &\leftarrow \theta_3 + \alpha\,\delta \sqrt{(x-x_g)^2 + (y-y_g)^2}\ . \end{aligned}$$
