This question is quite tricky and students may require additional guidance, particularly on the last part. It does, however, help them become comfortable with operating on complex sum-of-product expressions, which are at the heart of graphical models.

**a.** By Equations (12.3) and (12.7), we have

$$P(z\,|\, y) = \frac{P(y,z)}{P(y)} = \frac{\sum_{x}P(x,y,z)}{\sum_{x,z'}P(x,y,z')} \ .$$

**b.** By Equation (13.1), this can be written as

$$P(z\,|\, y) = \frac{\sum_{x}\theta(x)\theta(y\,|\, x)\theta(z\,|\, y)}{\sum_{x,z'}\theta(x)\theta(y\,|\, x)\theta(z'\,|\, y)} \ .$$

**c.** For students who are not familiar with direct manipulation of summation expressions, the expanding-out step makes it a bit easier to see how to simplify the expressions. Expanding out the sums, collecting terms, using the sum-to-1 property of the parameters, and finally cancelling, we have

$$\begin{aligned} P(z\,|\, y) &= \frac{\theta(x)\theta(y\,|\, x)\theta(z\,|\, y) + \theta(\lnot x)\theta(y\,|\, \lnot x)\theta(z\,|\, y)}{ {\scriptstyle \theta(x)\theta(y\,|\, x)\theta(z\,|\, y) + \theta(x)\theta(y\,|\, x)\theta(\lnot z\,|\, y) + \theta(\lnot x)\theta(y\,|\, \lnot x)\theta(z\,|\, y) + \theta(\lnot x)\theta(y\,|\, \lnot x)\theta(\lnot z\,|\, y)}} \\ &= \frac{\theta(z\,|\, y)\ [\theta(x)\theta(y\,|\, x) + \theta(\lnot x)\theta(y\,|\, \lnot x)]}{[\theta(x)\theta(y\,|\, x) + \theta(\lnot x)\theta(y\,|\, \lnot x)]\ [\theta(z\,|\, y) + \theta(\lnot z\,|\, y)]} \\ &= \frac{\theta(z\,|\, y)\ [\theta(x)\theta(y\,|\, x) + \theta(\lnot x)\theta(y\,|\, \lnot x)]}{[\theta(x)\theta(y\,|\, x) + \theta(\lnot x)\theta(y\,|\, \lnot x)]} \\ &= \theta(z\,|\, y)\ . \end{aligned}$$

If, instead, students are prepared to work on the summations directly, the key step is moving the sum over $z'$ inwards:

$$\begin{aligned} P(z\,|\, y) &= \frac{\theta(z\,|\, y)\ \sum_{x}\theta(x)\theta(y\,|\, x)}{\sum_{x}\theta(x)\theta(y\,|\, x)\ \sum_{z'} \theta(z'\,|\, y)} \\ &= \frac{\theta(z\,|\, y)\ \sum_{x}\theta(x)\theta(y\,|\, x)}{\sum_{x}\theta(x)\theta(y\,|\, x)} \\ &= \theta(z\,|\, y)\ . \end{aligned}$$

**d.** The general case is a bit more difficult&mdash;the key to a simple proof is figuring out how to split up all the variables. First, however, we need a little lemma: for any set of variables $\mathbf{V}$, we have

$$\sum_{\mathbf{v}} \prod_i \theta(v_i \,|\, pa(V_i)) = 1\ .$$

This generalizes the sum-to-1 rule for a single variable, and is easily proved by induction given any topological ordering for the variables in $\mathbf{V}$.

One of the principal rules for manipulating nested summations is that a particular summation can be pushed to the right as long as all occurrences of that variable remain to the right of the summation. For this reason, the *descendants* of $Z$, which we will call $\mathbf{U}$, are a very useful subset of the variables in the network. In particular, they have the property that they cannot be parents of any variable outside $\mathbf{U}$. (If there was such a variable, it would be a descendant of $Z$ by definition!) We will divide the variables into $Z$, $\mathbf{Y}$ (the parents of $Z$), $\mathbf{U}$ (the descendants of $Z$), and $\mathbf{X}$ (all other variables). We know that variables in $\mathbf{X}$ and $\mathbf{Y}$ have no parents in $Z$ and $\mathbf{U}$. So we have

$$\begin{aligned} P(z\,|\, \mathbf{y}) &= \frac{\sum_{\mathbf{x},\mathbf{u}} P(\mathbf{x},\mathbf{y},z,\mathbf{u})}{\sum_{\mathbf{x},{z'},\mathbf{u}} P(\mathbf{x},\mathbf{y},z',\mathbf{u})} \\ &= \frac{\sum_{\mathbf{x},\mathbf{u}}\prod_i \theta(x_i\,|\, pa(X_i)) \prod_j \theta(y_j\,|\, pa(Y_j)) \theta(z\,|\, \mathbf{y}) \prod_k \theta(u_k\,|\, pa(U_k))}{\sum_{\mathbf{x},{z'},\mathbf{u}}\prod_i \theta(x_i\,|\, pa(X_i)) \prod_j \theta(y_j\,|\, pa(Y_j)) \theta(z'\,|\, \mathbf{y}) \prod_k \theta(u_k\,|\, pa(U_k))} \\ &= \frac{\sum_{\mathbf{x}}\prod_i \theta(x_i\,|\, pa(X_i)) \prod_j \theta(y_j\,|\, pa(Y_j)) \theta(z\,|\, \mathbf{y}) \sum_{\mathbf{u}} \prod_k \theta(u_k\,|\, pa(U_k))}{\sum_{\mathbf{x}}\prod_i \theta(x_i\,|\, pa(X_i)) \prod_j \theta(y_j\,|\, pa(Y_j))\sum_{z'} \theta(z'\,|\, \mathbf{y}) \sum_{\mathbf{u}} \prod_k \theta(u_k\,|\, pa(U_k))} \\ & \qquad\qquad\qquad \mbox{(moving the sums in as far as possible)} \\ &= \frac{\sum_{\mathbf{x}}\prod_i \theta(x_i\,|\, pa(X_i)) \prod_j \theta(y_j\,|\, pa(Y_j)) \theta(z\,|\, \mathbf{y})}{\sum_{\mathbf{x}}\prod_i \theta(x_i\,|\, pa(X_i)) \prod_j \theta(y_j\,|\, pa(Y_j))\sum_{z'} \theta(z'\,|\, \mathbf{y})} \\ & \qquad\qquad\qquad (\mbox{using the generalized sum-to-1 rule for }\mathbf{u}) \\ &= \frac{\sum_{\mathbf{x}}\prod_i \theta(x_i\,|\, pa(X_i)) \prod_j \theta(y_j\,|\, pa(Y_j)) \theta(z\,|\, \mathbf{y})}{\sum_{\mathbf{x}}\prod_i \theta(x_i\,|\, pa(X_i)) \prod_j \theta(y_j\,|\, pa(Y_j))} \\ & \qquad\qquad\qquad (\mbox{using the sum-to-1 rule for }z') \\ &= \theta(z\,|\, \mathbf{y})\ . \end{aligned}$$
