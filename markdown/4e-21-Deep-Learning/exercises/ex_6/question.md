

In this question we will perform the backward pass algorithm on the formula

$$f = \frac{1}{2}\left\lVert \mathbf{A} \mathbf{x} \right\rVert ^ 2\ .$$

The formula can be decomposed into a computation graph as shown in the figure below.
Here,

$$\mathbf{A} =\begin{bmatrix}A_{11} & A_{12} \\ A_{21} & A_{22} \end{bmatrix},\quad \mathbf{x} = \begin{bmatrix} x_{1} \\ x_{2} \end{bmatrix},\quad \mathbf{b} = \mathbf{A} \mathbf{x} = \begin{bmatrix} A_{11}x_1 + A_{12}x_2 \\ A_{21}x_1+A_{22}x_2 \end{bmatrix} = \begin{bmatrix} b_{1} \\ b_{2} \end{bmatrix},$$

and $f = \frac{1}{2}\left\lVert \mathbf{b} \right\rVert^2 = \frac{1}{2}\left(b_1^2 + b_2^2 \right)$ is a scalar.<br>

1.  Calculate the following partial derivatives of $f$.<br>

    1.  Find

        $$\frac{\partial f}{\partial \mathbf{b}} = \begin{bmatrix} \frac{\partial f}{\partial b_1} \\ \frac{\partial f}{\partial b_2} \end{bmatrix}\ .$$


2.  Calculate the following partial derivatives of $b_1$.<br>

    1.  $\left( \frac{\partial b_1}{\partial A_{11}},\frac{\partial b_1}{\partial A_{12}} \right)$<br>

    2.  $\left( \frac{\partial b_1}{\partial A_{21}},\frac{\partial b_1}{\partial A_{22}} \right)$<br>

    3.  $\left( \frac{\partial b_1}{\partial x_{1}},\frac{\partial b_1}{\partial x_{2}} \right)$<br>

3.  Calculate the following partial derivatives of $f$.<br>

    1.  $\left( \frac{\partial f}{\partial A_{11}},\frac{\partial f}{\partial A_{12}} \right)$<br>

    2.  $\left( \frac{\partial f}{\partial A_{21}},\frac{\partial f}{\partial A_{22}} \right)$<br>

    3.  $\left( \frac{\partial f}{\partial x_{1}},\frac{\partial f}{\partial x_{2}} \right)$<br>

4.  Now we consider the general case where $\mathbf{A}$ is an $n \times d$ matrix, and $\mathbf{x}$ is a $d \times 1$ vector. As before, $f = \frac{1}{2}\left\lVert \mathbf{A} \mathbf{x} \right\rVert^2$.<br>

    1.  Find $\frac{\partial f}{\partial \mathbf{A}}$ in terms of $\mathbf{A}$ and $\mathbf{x}$ only.<br>

    2.  Find $\frac{\partial f}{\partial \mathbf{x}}$ in terms of $\mathbf{A}$ and $\mathbf{x}$ only.<br>

<figure>
  <img src="https://aimacode.github.io/aima-exercises/figures/matrix-norm-backprop.svg" alt="matrix-norm-backprop-figure" id="matrix-norm-backprop-figure" style="width:50%">
  <figcaption><center><b>Graphical depiction of the formula $f = \frac{1}{2}\left\lVert \mathbf{A} \mathbf{x} \right\rVert ^ 2$.</b></center></figcaption>
</figure>
