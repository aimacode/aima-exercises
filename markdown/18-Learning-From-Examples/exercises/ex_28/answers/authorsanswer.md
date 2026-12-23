This question introduces some of the concepts that are studied in depth in Chapter 20; it could be used as an exercise for that chapter too, but is interesting to see at this stage also.

The logistic output is

$$p = \frac{1}{1 + e^{-\mathbf{w} \cdot \mathbf{x}}} = \frac{1}{1 + e^{-\sum_j w_j\, x_j}}\ .$$

Taking the log and differentiating, we have

$$\begin{aligned} \log p &= -\log \left( 1 + e^{-\mathbf{w} \cdot \mathbf{x}} \right) \\ \frac{\partial {\log p}}{\partial w_i} &= - \left( \frac{1}{1 + e^{-\mathbf{w} \cdot \mathbf{x}}} \frac{\partial {}}{\partial w_i} \left(1 + e^{-\mathbf{w} \cdot \mathbf{x}}\right)\right)\\ &= -p \cdot (-x_i) \cdot e^{-\mathbf{w} \cdot \mathbf{x}} = (1-p) x_i\ . \end{aligned}$$

For a negative example, we have

$$\begin{aligned} \log (1-p) &= -\log 1/(1-p) = - \log \left( 1 + e^{\mathbf{w} \cdot \mathbf{x}} \right) \\ \frac{\partial {\log (1-p)}}{\partial w_i} &= - \left( \frac{1}{1 + e^{\mathbf{w} \cdot \mathbf{x}}} \frac{\partial {}}{\partial w_i} \left(1 + e^{\mathbf{w} \cdot \mathbf{x}}\right)\right)\\ &= - (1-p) \cdot x_i \cdot e^{\mathbf{w} \cdot \mathbf{x}} = - (1-p) \cdot x_i \cdot p/(1-p) = -p x_i\ . \end{aligned}$$

The loss function is $L = -\log p$ for a positive example ($y= 1$) and $L = -\log (1-p)$ for a negative example ($y= 0$). We can write this as a single rule:

$$L = - \log p^y (1-p)^{(1-y)} = - y \log p - (1-y) \log (1-p) \ .$$

Using the above results, we obtain

$$\frac{\partial {L}}{\partial w_i} = -y(1-p)x_i + (1-y) px_i = -x_i(y-p) = - x_i(y - h_{\mathbf{w}}(\mathbf{x}))$$

which has the same form as the linear regression and perceptron learning rules.
