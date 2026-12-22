1.  The probability of a positive example is $\pi$ and of a negative example is $(1-\pi)$, and the data are independent, so the probability of the data is $\pi^p (1-\pi)^n$.

2.  We have $L= p\log\pi + n\log(1-\pi)$; if the derivative is zero, we have

    $$\frac{\partial L}{\partial \pi} = \frac{p}{\pi} - \frac{n}{1-\pi} = 0$$

    so the ML value is $\pi= p/(p+n)$, i.e., the proportion of positive examples in the data.

3.  This is the "naive Bayes" probability model.

    ![The naive Bayes network](https://aimacode.github.io/aima-exercises/figures/naive-bayes-net.svg)

4.  The likelihood of a single instance is a product of terms. For a positive example, $\pi$ times $\alpha_i$ for each true attribute and $(1-\alpha_i)$ for each negative attribute; for a negative example, $(1-\pi)$ times $\beta_i$ for each true attribute and $(1-\beta_i)$ for each negative attribute. Over the whole data set, the likelihood is $\pi^p (1-\pi)^n \prod_i \alpha_i^{p_i^+} (1-\alpha_i)^{n_i^+} \beta_i^{p_i^-} (1-\beta_i)^{n_i^-}$.

5.  The log likelihood is

    $L = p\log\pi +n\log (1-\pi) + \sum_i p_i^+\log\alpha_i + n_i^+\log(1-\alpha_i) + p_i^-\log \beta_i + n_i^-\log (1-\beta_i)$.

    Setting the derivatives w.r.t. $\alpha_i$ and $\beta_i$ to zero, we have

    $$\frac{\partial L}{\partial \alpha_i} = \frac{p_i^+}{\alpha_i} - \frac{n_i^+}{1- \alpha_i} = 0 \quad\mbox{and}\quad \frac{\partial L}{\partial \beta_i} = \frac{p_i^-}{\beta_i} - \frac{n_i^-}{1- \beta_i} = 0$$

    giving $\alpha_i = p_i^+/(p_i^+ + n_i^+)$, i.e., the fraction of cases where $X_i$ is true given $Y$ is true, and $\beta_i = p_i^-/(p_i^- + n_i^-)$, i.e., the fraction of cases where $X_i$ is true given $Y$ is false.

6.  In the data set we have $p= 2$, $n= 2$, $p_i^+= 1$, $n_i^+= 1$, $p_i^-= 1$, $n_i^-= 1$. From our formulae, we obtain $\pi= \alpha_1= \alpha_2= \beta_1= \beta_2= 0.5$.

7.  Each example is predicted to be positive with probability 0.5.
