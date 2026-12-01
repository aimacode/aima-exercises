With the logistic function $g(z) = 1/(1+e^{-z})$ and the convention $x_0 = 1$ for the bias weight, the probability that the model assigns to $f(\textbf{x}) = 1$ is

$$p = h_{\textbf{w}}(\textbf{x}) = g(\textbf{w}\cdot\textbf{x}) = \frac{1}{1+e^{-\textbf{w}\cdot\textbf{x}}}\ .$$

The logistic function satisfies $g'(z) = g(z)\left(1-g(z)\right)$, and the chain rule, with $\partial(\textbf{w}\cdot\textbf{x})/\partial w_i = x_i$, gives $\partial p/\partial w_i = p(1-p)x_i$. Hence

$$\frac{\partial\log p}{\partial w_i} = \frac{1}{p}\cdot p(1-p)x_i = (1-p)x_i\ ,\qquad \frac{\partial\log(1-p)}{\partial w_i} = \frac{-p(1-p)x_i}{1-p} = -px_i\ .$$

For an example $(\textbf{x}, y)$ with $y\in\lbrace 0,1\rbrace$, the log likelihood of the label is $y\log p + (1-y)\log(1-p)$, whose derivative is, by the two formulae above,

$$y(1-p)x_i - (1-y)px_i = (y - p)x_i = \left(y - h_{\textbf{w}}(\textbf{x})\right)x_i\ .$$

Minimizing the negative log likelihood by gradient descent therefore gives the update

$$w_i \leftarrow w_i + \alpha\left(y - h_{\textbf{w}}(\textbf{x})\right)x_i\ ,$$

summed over the examples in the batch version. This is formally the same rule as the gradient descent update for linear regression with squared loss and as the perceptron learning rule, the only difference being the hypothesis: a linear function in the first case, a hard threshold in the second, and the logistic function here. It differs from the rule given in the chapter for logistic regression (cf. section 18.6.4) with squared loss, $w_i \leftarrow w_i + \alpha(y - h_{\textbf{w}}(\textbf{x}))h_{\textbf{w}}(\textbf{x})(1-h_{\textbf{w}}(\textbf{x}))x_i$, by the missing factor $h(1-h)$. This factor is close to 0 when the output saturates. Hence, with squared loss a confidently wrong prediction is corrected very slowly, while with the log likelihood its correction is proportional to the size of the error. Furthermore, the negative log likelihood is a convex function of $\textbf{w}$, which the squared loss of a logistic output is not.
