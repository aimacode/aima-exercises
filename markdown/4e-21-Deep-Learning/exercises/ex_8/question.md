

We consider the following different classifiers for classification of samples in a 2-dimensional feature space.<br>

PNoBias: linear perceptron <i>without</i> a bias term (features $\begin{bmatrix} x_1 & x_2 \end{bmatrix}^\intercal$)<br>
PBias: linear perceptron with a bias term (features $\begin{bmatrix} 1 & x_1 & x_2 \end{bmatrix}^\intercal$)<br>
PQuad: kernel perceptron with the quadratic kernel function $K(x, z) = (1 + x \cdot z)^2$<br>
PCutoff: kernel perceptron with the kernel function $K(x, z) = \max\lbrace 0, 0.01 - \lVert x - z\rVert_2\rbrace$ ($\lVert a - b\rVert_2$ is the Euclidean distance between $a$ and $b$)<br>
1NN: 1-nearest neighbor classifier<br>
3NN: 3-nearest neighbor classifier<br>

In each of the plots below you are given points from two classes, shown as filled rectangles and open circles.
For each plot, list each classifier that will be able to perfectly classify all of the training data (or, if none, mark "None of these will classify the data perfectly").<br>

Note that when computing the nearest neighbors for a training data point, the training data point will be its own nearest neighbor.<br>

1.  <figure>
      <img src="https://aimacode.github.io/aima-exercises/figures/generalization-linear-unbiased.svg" alt="generalization-linear-unbiased-figure" id="generalization-linear-unbiased-figure" style="width:40%">
    </figure>

2.  <figure>
      <img src="https://aimacode.github.io/aima-exercises/figures/generalization-linear-biased.svg" alt="generalization-linear-biased-figure" id="generalization-linear-biased-figure" style="width:40%">
    </figure>

3.  <figure>
      <img src="https://aimacode.github.io/aima-exercises/figures/generalization-quadratic.svg" alt="generalization-quadratic-figure" id="generalization-quadratic-figure" style="width:40%">
    </figure>

4.  <figure>
      <img src="https://aimacode.github.io/aima-exercises/figures/generalization-random.svg" alt="generalization-random-figure" id="generalization-random-figure" style="width:40%">
    </figure>
