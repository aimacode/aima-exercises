

A softmax layer in a neural network takes an input vector $\mathbf{x}$ and produces an output vector $\mathbf{y}$, where

$$y_j = \frac{e^{x_j}}{\sum_{k=1}^{d} e^{x_k}}\ .$$

1.  Obtain the derivatives $\partial y_j/\partial x_i$ in terms of $x$-values for the cases $i=j$ and $i\neq j$.<br>

2.  Re-express the derivatives in terms of $y$-values.<br>

3.  What can you say about the signs of the derivatives?<br>

4.  Using the indicator function $\mathbf{1}(i=j)$, which has value 1 if $i=j$ and 0 otherwise, combine your two expressions from part (b) into a single expression for the derivative $\partial y_j/\partial x_i$.
