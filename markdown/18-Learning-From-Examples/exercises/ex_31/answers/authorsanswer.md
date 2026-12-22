This question is especially important for students who are not expected to implement or use a neural network system. It gives the student a concrete (if slender) grasp of what the network actually does. Many other similar questions can be devised.

Intuitively, the data suggest that a probabilistic prediction $P(\mathit{Output} = 1) = 0.8$ is appropriate. The network will adjust its weights to minimize the error function. Since all 100 examples have the same input, the network gives the same output $a_1$ on all of them, and the error is

$$E = \frac{1}{2}\sum_i (y_i - a_i)^2 = \frac{1}{2}[80(1-a_1)^2 + 20(0-a_1)^2] = 50 a_1^2 - 80 a_1 + 40\ .$$

The derivative of the error with respect to the single output $a_1$ is

$$\frac{\partial E}{\partial a_1} = 100 a_1 - 80\ .$$

Setting the derivative to zero, we find that indeed $a_1 = 0.8$. The student should spot the connection to Exercise 18.6 (the class probability minimizes the sum of squared errors).
