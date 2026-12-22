1.  The circle equation expands into five terms

    $$0 = x_1^2 + x_2^2 - 2a x_1 - 2b x_2 + (a^2 + b^2- r^2)$$

    corresponding to weights $w=(-2a, -2b, 1, 1)$ and intercept $a^2 + b^2- r^2$. This shows that a circular boundary is linear in this feature space, allowing linear separability.

    In fact, the three features $x_1, x_2, x_1^2 + x_2^2$ suffice.

2.  The (axis-aligned) ellipse equation expands into six terms

    $$0 = c x_1^2 + d x_2^2 - 2ac x_1 - 2bd x_2 + (a^2c + b^2d - 1)$$

    corresponding to weights $w=(-2ac, -2bd, c, d, 0)$ and intercept $a^2c + b^2d - 1$. This shows that an elliptical boundary is linear in this feature space, allowing linear separability.

    In fact, the four features $x_1, x_2, x_1^2, x_2^2$ suffice for any axis-aligned ellipse.
