**a.** The samples are independent, each positive with probability $\pi$ and negative with probability $1-\pi$, and therefore

$$P(D|\pi) = \pi^p (1-\pi)^n\;.$$

**b.** The log likelihood is $L = p \log \pi + n \log(1-\pi)$, and

$$\frac{\partial L}{\partial \pi} = \frac{p}{\pi} - \frac{n}{1-\pi} = 0 \quad\Longrightarrow\quad \pi = \frac{p}{p+n} = \frac{p}{N}\;,$$

which is a maximum since $L$ is concave in $\pi$; the estimate is the observed fraction of positive samples.

**c.** The network has the node $Y$ as the only parent of each of $X_1, \ldots, X_k$, and no other arc (the naive Bayes model):

```
            Y
         /  |   \
       X1   X2 ... Xk
```

**d.** A single example with values $y, x_1, \ldots, x_k$ has probability $P(y) \prod_i P(x_i|y)$, where $P(x_i|y)$ is one of $\alpha_i$, $1-\alpha_i$, $\beta_i$, $1-\beta_i$ according to the values of $x_i$ and $y$. Multiplying over the $N$ examples and grouping equal factors gives

$$P(D|\pi,\alpha,\beta) = \pi^p (1-\pi)^n \prod_{i=1}^k \alpha_i^{p_i^+} (1-\alpha_i)^{n_i^+}\, \beta_i^{p_i^-} (1-\beta_i)^{n_i^-}\;.$$

**e.** The log likelihood is

$$L = p\log\pi + n\log(1-\pi) + \sum_{i=1}^k \left[ p_i^+ \log\alpha_i + n_i^+ \log(1-\alpha_i) + p_i^- \log\beta_i + n_i^- \log(1-\beta_i) \right],$$

in which each parameter appears in its own terms only, and therefore each derivative involves a single parameter: $\partial L/\partial \alpha_i = p_i^+/\alpha_i - n_i^+/(1-\alpha_i) = 0$ and the same for $\beta_i$ give

$$\alpha_i = \frac{p_i^+}{p_i^+ + n_i^+} = \frac{p_i^+}{p}\;, \qquad \beta_i = \frac{p_i^-}{p_i^- + n_i^-} = \frac{p_i^-}{n}\;,$$

i.e., $\alpha_i$ is the fraction of the positive samples in which $X_i$ is true, and $\beta_i$ the fraction of the negative samples in which $X_i$ is true (while $\pi = p/N$ as in part (b)).

**f.** The four examples of XOR are $(x_1,x_2,y) = (0,0,0), (0,1,1), (1,0,1), (1,1,0)$, hence $p = n = 2$ and $\pi = 1/2$; among the positive examples $X_1$ is true once and $X_2$ is true once, and the same holds among the negative ones, so that

$$\pi = \alpha_1 = \alpha_2 = \beta_1 = \beta_2 = \tfrac{1}{2}\;.$$

**g.** For each example, $P(Y=true|x_1,x_2) = \alpha\, \pi\, P(x_1|true) P(x_2|true)$ and $P(Y=false|x_1,x_2) = \alpha\, (1-\pi)\, P(x_1|false) P(x_2|false)$ are both proportional to $\frac{1}{2} \cdot \frac{1}{2} \cdot \frac{1}{2}$, and therefore the posterior is $1/2$ on all four examples: naive Bayes cannot represent XOR, since each attribute taken by itself carries no information about the class and the model has no term for their interaction. A classifier that must answer has to break the tie arbitrarily (aima-python's `NaiveBayesLearner` returns the first class value, 0, on all four), and gets 2 of the 4 examples right.
