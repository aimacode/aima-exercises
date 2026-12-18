

The network in the figure below is a neural network with inputs $x_1$ and $x_2$, and outputs $y_1$ and $y_2$. All variables are scalar values. Note that $ReLU(x) = \max(0, x)$.
The expressions for the internal nodes in the network are as follows:

$$h_1 = w_{11} x_1 + w_{12} x_2 \qquad h_2 = w_{21} x_1 + w_{22} x_2 \qquad h_3 = w_{31} x_1 + w_{32} x_2$$

$$r_1 = ReLU(h_1) \qquad r_2 = ReLU(h_2) \qquad r_3 = ReLU(h_3)$$

$$s_1 = x_1 + r_1 + r_2 \qquad s_2 = x_2 + r_2 + r_3$$

$$y_1 = \frac{exp(s_1)}{exp(s_1) + exp(s_2)} \qquad y_2 = \frac{exp(s_2)}{exp(s_1) + exp(s_2)}$$

1.  Forward propagation: suppose for this part only, $x_1 = 3, x_2 = 5, w_{11} = -10, w_{12} = 7, w_{21} = 2, w_{22} = 5, w_{31} = 4, w_{32} = -4$. What are the values of the internal nodes? Please simplify any fractions.<br>

    1.  $h_1$<br>

    2.  $s_1$<br>

    3.  $y_2$<br>

2.  Back-propagation: compute the following gradients analytically in terms of the variables in the network ($x_1, x_2, h_1, h_2, h_3, r_1, r_2, r_3, s_1, s_2, y_1, y_2$) or the weights $w_{11}, w_{12}, w_{21}, w_{22}, w_{31}, w_{32}$. In some cases, the gradient depends on the value of nodes which may cause some of the ReLU nodes to be active (linear region) or inactive (flat region). In such cases, list each possible expression for the derivative and the conditions under which it is valid.<br>

    1.  $\frac{\partial h_2}{\partial x_1}$<br>

    2.  $\frac{\partial h_1}{\partial w_{21}}$<br>

    3.  $\frac{\partial r_3}{\partial w_{31}}$<br>

    4.  $\frac{\partial s_1}{\partial r_1}$<br>

    5.  $\frac{\partial s_1}{\partial x_1}$<br>

    6.  $\frac{\partial y_2}{\partial s_2}$<br>

    7.  $\frac{\partial y_1}{\partial x_1}$<br>

3.  Briefly explain in words the role played by non-negative values in node $r_2$.

<figure>
  <img src="https://aimacode.github.io/aima-exercises/figures/relu-softmax-network.svg" alt="relu-softmax-network-figure" id="relu-softmax-network-figure" style="width:100%">
  <figcaption><center><b>A neural network that combines linear, ReLU, and softmax functions.</b></center></figcaption>
</figure>
