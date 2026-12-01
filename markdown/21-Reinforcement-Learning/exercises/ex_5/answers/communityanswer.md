The TD update with a parameterized utility function (cf. (21.12)) is

$$\theta_i \leftarrow \theta_i + \alpha\left[R(s) + \gamma\hat{U}_\theta(s') - \hat{U}_\theta(s)\right]\frac{\partial\hat{U}_\theta(s)}{\partial\theta_i}\ ,$$

applied after each transition from $s = (x,y)$ to $s' = (x',y')$. Here the given function is linear in the parameters, so that each derivative is the corresponding feature, evaluated at the state $s$ being updated: $\partial\hat{U}/\partial\theta_0 = 1$, $\partial\hat{U}/\partial\theta_1 = x$, $\partial\hat{U}/\partial\theta_2 = y$, and $\partial\hat{U}/\partial\theta_3 = d(x,y)$, where $d(x,y) = \sqrt{(x-x_g)^2+(y-y_g)^2}$ is the distance from the goal. With the temporal-difference error

$$\delta = R(x,y) + \gamma\hat{U}(x',y') - \hat{U}(x,y)\ ,$$

where both utilities are computed with the current parameters, the four updates are

$$\theta_0 \leftarrow \theta_0 + \alpha\delta\ ,\qquad \theta_1 \leftarrow \theta_1 + \alpha\delta x\ ,\qquad \theta_2 \leftarrow \theta_2 + \alpha\delta y\ ,\qquad \theta_3 \leftarrow \theta_3 + \alpha\delta\sqrt{(x-x_g)^2+(y-y_g)^2}\ ,$$

all computed with the same $\delta$, i.e., before any of the parameters is changed. When $s'$ is a terminal state its utility is its reward, so that $\hat{U}(x',y')$ is replaced by $R(x',y')$ (or by 0, if the terminal reward is counted in $R(x,y)$ of the last transition).
