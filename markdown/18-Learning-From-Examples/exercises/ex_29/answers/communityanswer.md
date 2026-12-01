**a.** Let $\textbf{x}$ be the vector of the $n$ inputs, $W^{(1)}$ the $h \times n$ matrix of the weights from the inputs to the hidden units and $W^{(2)}$ the $m \times h$ matrix from the hidden units to the outputs (a bias, if any, can be treated as an input fixed at 1). Each unit outputs $c$ times its weighted input, and therefore the hidden layer computes $c\,W^{(1)}\textbf{x}$ and the output layer

$$\textbf{y} = c\,W^{(2)}\left(c\,W^{(1)}\textbf{x}\right) = c^2\, W^{(2)} W^{(1)}\, \textbf{x}, \qquad \text{i.e.,} \qquad y_j = c^2 \sum_{k=1}^{h} W^{(2)}_{jk} \sum_{i=1}^{n} W^{(1)}_{ki}\, x_i .$$

A network with no hidden layer, whose output units also have activation $c$ times their input, computes the same function with the weight matrix $W = c\,W^{(2)} W^{(1)}$, since then $\textbf{y} = c\,W\textbf{x}$; with the identity as activation of the new outputs one would take $W = c^2\,W^{(2)} W^{(1)}$ instead.

**b.** With $L$ hidden layers and weight matrices $W^{(1)}, \ldots, W^{(L+1)}$, the same argument applied layer by layer gives

$$\textbf{y} = c^{L+1}\, W^{(L+1)} W^{(L)} \cdots W^{(1)}\, \textbf{x},$$

which is again a linear function of the inputs, computed by a network with no hidden layer and the single matrix $W = c^{L}\, W^{(L+1)} \cdots W^{(1)}$ (with activation $c$ at the outputs). Hence, a network of linear units, however deep, can only represent linear functions, which is the reason why hidden layers are useful only with nonlinear activation functions.

**c.** The network with one hidden layer has $nh + hn = 2nh$ weights, while the equivalent network with no hidden layer has $n^2$ weights, one for each (input, output) pair. If $h \ll n$ (more precisely, if $h < n/2$) the transformation increases the number of weights; e.g., with $n = 10$ and $h = 2$ it goes from 40 to 100, and with $n = 1000$ and $h = 10$ from 20000 to $10^6$. The converse transformation is not always possible, since the product $W^{(2)} W^{(1)}$ has rank at most $h$. Hence, a network with a narrow hidden layer represents only the linear maps of rank at most $h$ (a bottleneck that compresses the inputs, as in principal component analysis), which are fewer than those of the network with no hidden layer, although it describes them with fewer parameters.
