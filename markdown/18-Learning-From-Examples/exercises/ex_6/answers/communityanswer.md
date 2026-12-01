Let the leaf predict the value $v$ for all its $p+n$ examples, where a positive example has label 1 and a negative one has label 0; since the attributes cannot separate the examples, the same $v$ must be predicted for all of them.

**a.** The total absolute error is

$$E_1(v) = p\left|1-v\right| + n\left|0-v\right| = p(1-v) + nv = p + (n-p)v\ ,\qquad 0\le v\le 1\ .$$

This is a linear function of $v$, minimized at an end of the interval: at $v=1$ if $p > n$ (error $n$) and at $v=0$ if $n > p$ (error $p$), while every $v$ gives the same error $p=n$ when the two counts are equal. Hence, the minimum is attained by the majority classification, with error $\min(p,n)$; the same holds a fortiori if $v$ is restricted to the labels 0 and 1, as for a classifier.

**b.** The sum of squared errors is

$$E_2(v) = p(1-v)^2 + nv^2\ ,$$

whose derivative $E'_2(v) = -2p(1-v) + 2nv = 2\left((p+n)v - p\right)$ vanishes only at $v = p/(p+n)$; since $E''_2(v) = 2(p+n) > 0$, $E_2$ is strictly convex and this stationary point is its unique minimum, the class probability. Its minimum value is $E_2 = pn/(p+n)$, smaller than the $\min(p,n)$ of the majority classification (which gives the same squared error as absolute error, the errors being 0 or 1), unless $p$ or $n$ is 0.
