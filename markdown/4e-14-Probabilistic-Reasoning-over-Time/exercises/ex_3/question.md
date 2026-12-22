

Computing the evidence likelihood $L_{1:t} = P(\mathbf{e}_{1:t})$ in a temporal sequence can be done using a recursive computation similar to the filtering algorithm. Show that the <b>likelihood message</b> $\boldsymbol{\ell}_{1:t}(\mathbf{X}_t)= \mathbf{P}(\mathbf{X}_t,\mathbf{e}_{1:t})$ satisfies the same recursive relationship as the filtering message; that is,<br>

$$\boldsymbol{\ell}_{1:t+1} = \text{Forward}(\boldsymbol{\ell}_{1:t},\mathbf{e}_{t+1})\,.$$
