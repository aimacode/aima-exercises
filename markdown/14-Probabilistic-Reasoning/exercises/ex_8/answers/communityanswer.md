Let the network have variables $X_1,\ldots,X_n$ and consider $X_i$, with children $Y_1,\ldots,Y_k$; the Markov blanket ${MB}(X_i)$ consists of the parents $\mathbf{U}$ of $X_i$, the children $Y_j$, and the other parents $\mathbf{Z}_j$ of each child. Let $\mathbf{W}$ be all the variables other than $X_i$ and ${MB}(X_i)$.

By the semantics of the network,

$$P(x_i, {mb}(X_i), \mathbf{w}) = \prod_{m=1}^{n} P(x_m \mid {parents}(X_m)).$$

Split the product into the factors that mention $x_i$ and the rest. The factors that mention $x_i$ are exactly $P(x_i \mid \mathbf{u})$ and the $k$ factors $P(y_j \mid x_i, \mathbf{z}_j)$, because $X_i$ appears in its own CPT and in the CPTs of its children only. Every variable in these factors other than $X_i$ is in ${MB}(X_i)$. Call the product of the remaining factors $g({mb}(X_i), \mathbf{w})$; it does not depend on $x_i$. Then

$$P(x_i \mid {mb}(X_i), \mathbf{w}) = \frac{P(x_i \mid \mathbf{u})\prod_j P(y_j \mid x_i,\mathbf{z}_j)\; g({mb}(X_i),\mathbf{w})}{\sum_{x_i'} P(x_i' \mid \mathbf{u})\prod_j P(y_j \mid x_i',\mathbf{z}_j)\; g({mb}(X_i),\mathbf{w})}
= \frac{P(x_i \mid \mathbf{u})\prod_j P(y_j \mid x_i,\mathbf{z}_j)}{\sum_{x_i'} P(x_i' \mid \mathbf{u})\prod_j P(y_j \mid x_i',\mathbf{z}_j)},$$

because $g$ cancels. The right-hand side depends only on $x_i$ and ${mb}(X_i)$, not on $\mathbf{w}$, so $P(x_i \mid {mb}(X_i), \mathbf{w}) = P(x_i \mid {mb}(X_i))$ for every $\mathbf{w}$, i.e., $X_i$ is conditionally independent of all the other variables given its Markov blanket. Writing the denominator as a normalizing constant gives the required equation:

$$P(x_i' \mid {mb}(X_i)) = \alpha\, P(x_i' \mid {parents}(X_i)) \prod_{Y_j \in {Children}(X_i)} P(y_j \mid {parents}(Y_j)).$$
