**a.** Expanding the squares gives

$$(x_1 - a)^2 + (x_2 - b)^2 - r^2 = x_1^2 + x_2^2 - 2a\,x_1 - 2b\,x_2 + (a^2 + b^2 - r^2) = 0,$$

which is a linear equation $w_0 + w_1 x_1 + w_2 x_2 + w_3 x_1^2 + w_4 x_2^2 = 0$ in the features $(x_1, x_2, x_1^2, x_2^2)$, with

$$w_0 = a^2 + b^2 - r^2, \qquad w_1 = -2a, \qquad w_2 = -2b, \qquad w_3 = w_4 = 1.$$

The points inside the circle are those where the left-hand side is negative and those outside where it is positive, and therefore the hyperplane with these weights separates them in the four-dimensional space; since any circle (any $a$, $b$ and $r$) corresponds to some choice of the weights, all circular boundaries are linear there. For instance, the circle with center $(1, -0.5)$ and radius $1.5$ has $\textbf{w} = (-1, -2, 1, 1, 1)$, and a perceptron trained on points sampled on both sides of it reaches zero training error.

**b.** In the same way,

$$c(x_1 - a)^2 + d(x_2 - b)^2 - 1 = c\,x_1^2 + d\,x_2^2 - 2ac\,x_1 - 2bd\,x_2 + (ca^2 + db^2 - 1) = 0,$$

which in the features $(x_1, x_2, x_1^2, x_2^2, x_1 x_2)$ has weights

$$w_0 = ca^2 + db^2 - 1, \qquad w_1 = -2ac, \qquad w_2 = -2bd, \qquad w_3 = c, \qquad w_4 = d, \qquad w_5 = 0.$$

The ellipse of the question has its axes parallel to the coordinate axes, and therefore $w_5 = 0$; an ellipse rotated by an angle has, once the rotation of the coordinates is expanded, a cross term $e\,x_1 x_2$, which is the reason for the fifth feature. In general, any conic $w_0 + w_1 x_1 + w_2 x_2 + w_3 x_1^2 + w_4 x_2^2 + w_5 x_1 x_2 = 0$ (and in particular any ellipse, for which $4 w_3 w_4 > w_5^2$) is a hyperplane in this five-dimensional space. For instance, the rotated ellipse $0.5(x_1 - 0.5)^2 + 2(x_2 - 0.2)^2 + 0.8\,x_1 x_2 = 2$ expands to $\textbf{w} = (-1.795, -0.5, -0.8, 0.5, 2, 0.8)$, which again separates the points inside it from those outside.
