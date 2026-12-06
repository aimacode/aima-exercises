**a.** By the definition of conditional probability and by marginalization,

$$P(z \mid y) = \frac{P(y,z)}{P(y)} = \frac{\sum_x P(x,y,z)}{\sum_x \sum_{z'} P(x,y,z')}.$$

**b.** The network $X\rightarrow Y\rightarrow Z$ defines $P(x,y,z)=\theta(x)\,\theta(y \mid x)\,\theta(z \mid y)$, so

$$P(z \mid y) = \frac{\sum_x \theta(x)\,\theta(y \mid x)\,\theta(z \mid y)}{\sum_x \sum_{z'} \theta(x)\,\theta(y \mid x)\,\theta(z' \mid y)}.$$

**c.** Writing out the sums over $x$ and $z'$,

$$P(z \mid y) = \frac{\theta(x)\theta(y \mid x)\theta(z \mid y) + \theta(\lnot x)\theta(y \mid \lnot x)\theta(z \mid y)}
{\theta(x)\theta(y \mid x)\theta(z \mid y) + \theta(x)\theta(y \mid x)\theta(\lnot z \mid y) + \theta(\lnot x)\theta(y \mid \lnot x)\theta(z \mid y) + \theta(\lnot x)\theta(y \mid \lnot x)\theta(\lnot z \mid y)}.$$

Let $c = \theta(x)\theta(y \mid x) + \theta(\lnot x)\theta(y \mid \lnot x)$. The numerator is $c\,\theta(z \mid y)$ and the denominator is $c\,[\theta(z \mid y)+\theta(\lnot z \mid y)] = c$, because the parameters of $Z$ given $y$ sum to 1. Hence $P(z \mid y)=\theta(z \mid y)$ (whenever $c=P(y)>0$, which is needed for $P(z \mid y)$ to be defined).

**d.** Let $A$ be the set of ancestors of $X_i$ (it contains ${Parents}(X_i)$ and is closed under taking parents), and let $D$ be all the remaining variables other than $X_i$. Order the variables as $A$, then $X_i$, then $D$, each block in a topological order; the whole order is topological, because no variable in $A$ has a parent outside $A$ and the parents of $X_i$ lie in $A$.

Summing the joint distribution over the variables in $D$, starting from the last one in the order: the last variable $X_n$ appears only in its own factor $\theta(x_n \mid {parents}(X_n))$, since it is nobody's parent among the remaining variables, and $\sum_{x_n}\theta(x_n \mid {parents}(X_n))=1$. Repeating this for each variable of $D$ in reverse order gives

$$P(x_i, \mathbf{a}) = \theta(x_i \mid {parents}(X_i)) \prod_{X_j \in A} \theta(x_j \mid {parents}(X_j)),$$

and summing also over $x_i$ gives $P(\mathbf{a}) = \prod_{X_j\in A}\theta(x_j \mid {parents}(X_j))$. Dividing,

$$P(x_i \mid \mathbf{a}) = \theta(x_i \mid {parents}(X_i)),$$

which depends on $\mathbf{a}$ only through the values of the parents. Finally, with $\mathbf{u}$ ranging over the values of $A\setminus{Parents}(X_i)$,

$$P(x_i \mid {parents}(X_i)) = \sum_{\mathbf{u}} P(x_i \mid {parents}(X_i),\mathbf{u})\,P(\mathbf{u} \mid {parents}(X_i)) = \theta(x_i \mid {parents}(X_i))\sum_{\mathbf{u}}P(\mathbf{u} \mid {parents}(X_i)) = \theta(x_i \mid {parents}(X_i)).$$

Part (c) is the special case $X_i=Z$, $A=\{X,Y\}$, $D=\emptyset$, where the extra factor $c$ is $P(y)$.
