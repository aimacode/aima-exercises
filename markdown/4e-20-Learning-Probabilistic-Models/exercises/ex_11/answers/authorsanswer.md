1.  We first write down the likelihood of the training data, $T = (Y, X_1, X_2)$.

    $$\begin{aligned} L &= \prod_{(y_i, x_{1_i}, x_{2_i})}P(Y = y_i, X_1 = x_{1_i}, X_2 = x_{2_i} | p, \lambda) \\ &= \prod_{(y_i, x_{1_i}, x_{2_i})}P(Y = y_i | \lambda) P(X_1 = x_{1_i} | Y = y_i, p) P(X_2 = x_{2_i} | Y = y_i, p) \\ &= \left( \prod_{1}^{n_{000}}\lambda p p \right) \left( \prod_{1}^{n_{001}}(1 - \lambda) (1 - p) (1 - p) \right) \left( \prod_{1}^{n_{010}}\lambda p (1 - p) \right) \left( \prod_{1}^{n_{011}}(1 - \lambda) (1 - p) p \right) \\ &* \left( \prod_{1}^{n_{100}}\lambda (1 - p) p \right) \left( \prod_{1}^{n_{101}}(1 - \lambda) p (1 - p) \right) \left( \prod_{1}^{n_{110}}\lambda (1 - p) (1 - p) \right) \left( \prod_{1}^{n_{111}}(1 - \lambda) p p \right) \\ &= (\lambda^{n_{000} + n_{010} + n_{100} + n_{110}}) ((1 - \lambda)^{n_{001} + n_{011} + n_{101} + n_{111}}) (p^{n_{000} + n_{010} + n_{101} + n_{111}}) \\ &* (p^{n_{000} + n_{011} + n_{100} + n_{111}}) ((1 - p)^{n_{001} + n_{011} + n_{100} + n_{110}}) ((1 - p)^{n_{001} + n_{010} + n_{101} + n_{110}}) \\ &= (\lambda^{n_{000} + n_{010} + n_{100} + n_{110}}) ((1 - \lambda)^{n_{001} + n_{011} + n_{101} + n_{111}}) \\ &* (p^{2n_{000} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{111}}) ((1 - p)^{2n_{001} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{110}}) \\ \end{aligned}$$

    We then take the logarithm of the likelihood.

    $$\begin{aligned} \log (L) &= (n_{000} + n_{010} + n_{100} + n_{110}) \log (\lambda) \\ &+ (n_{001} + n_{011} + n_{101} + n_{111}) \log (1 - \lambda) \\ &+ (2n_{000} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{111}) \log (p) \\ &+ (2n_{001} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{110}) \log (1 - p) \end{aligned}$$

    We want to take the partial derivative with respect to $p$ and solve for when it is $0$ to find the MLE estimate of $p$. When we do this, the first two terms only depend on $\lambda$ and not $p$, so their partial derivative is $0$.

    $$\begin{aligned} 0 &= \frac{\partial}{\partial p} (\log (L)) \\ &= (2n_{000} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{111}) \frac{1}{p} \\ &- (2n_{001} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{110}) \frac{1}{1 - p} \\ \end{aligned}$$

    Multiplying both sides by $(p)(1 - p)$, we have:

    $$\begin{aligned} 0 &= (2n_{000} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{111}) (1 - p) \\ &-(2n_{001} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{110}) p \\ \end{aligned}$$

    and simplifying:

    $$\begin{aligned} &(2n_{000} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{111}) \\ &= 2( n_{000} + n_{001} + n_{010} + n_{011} + n_{100} + n_{101} + n_{110} + n_{111} )p \\ \end{aligned}$$

    so

    $$p = \frac{2n_{000} + n_{010} + n_{011} + n_{100} + n_{101} + 2n_{111}} {2( n_{000} + n_{001} + n_{010} + n_{011} + n_{100} + n_{101} + n_{110} + n_{111})}$$

2.  (i) $P(Y = 0, X_1 = 0, X_2 = 0) = \lambda p p$ and $P(Y = 1, X_1 = 0, X_2 = 0) = (1 - \lambda) (1 - p) (1 - p)$. Since $\lambda \gt (1 - \lambda)$ and $p \gt (1 - p)$, we must have $P(Y = 0, X_1 = 0, X_2 = 0) \gt P(Y = 1, X_1 = 0, X_2 = 0)$. Thus the predicted label is $Y = 0$.

    (ii) $P(Y = 0, X_1 = 0, X_2 = 0) = \lambda p p = \frac{3}{5}\frac{3}{7}\frac{3}{7} = \frac{27}{5 \cdot 7 \cdot 7}$. We also know $P(Y = 1, X_1 = 0, X_2 = 0) = (1 - \lambda) (1 - p) (1 - p) = \frac{2}{5}\frac{4}{7}\frac{4}{7} = \frac{32}{5 \cdot 7 \cdot 7}$. So $\frac{27}{5 \cdot 7 \cdot 7} = P(Y = 0, X_1 = 0, X_2 = 0) \lt P(Y = 1, X_1 = 0, X_2 = 0) = \frac{32}{5 \cdot 7 \cdot 7}$. Thus the predicted label is $Y = 1$.

3.  Yes. $M2$ can represent all of the same probability distributions that $M1$ can (those with $p_1 = p_2$), but also some more (when $p_1 \neq p_2$). So the maximum likelihood parameters of $M2$ fit the training data at least as well as those of $M1$, which results in a likelihood that is at least as high.
