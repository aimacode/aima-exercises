1.  The number of parameters in the Bayes Net is the total number of probability values you need in the CPTs of the Bayes Net. You also need to remember that if $A$ takes $k$ values, $P(A)$ can be represented by $k-1$ values as the last value can be chosen so that the probabilities sum to 1. For example in (a), $P(X_1|Y=0)$ has 1 parameter and so does $P(X_1|Y=1)$.

    - (a): $7$. $P(Y)$ needs 1 parameter, $P(X_i | Y)$ needs 2 parameters, one parameter for each possible value of $Y$. Hence we have $1 + 3 \cdot 2 = 7$.
    - (b): $11$. $P(X_i)$ needs 1 parameter, $P(Y | X_1, X_2, X_3)$ needs 8 parameters, one parameter for each possible value of $(X_1, X_2, X_3)$. Hence we have $3 \cdot 1 + 8 = 11$.
    - (c): $11$. $P(Y)$ needs 1 parameter, $P(X_1 | Y)$ needs 2 parameters, $P(X_2 | X_1, Y)$ needs 4 parameters, and $P(X_3 | X_2, Y)$ needs 4 parameters. Hence we have $1 + 2 + 4 + 4 = 11$.
    - (d): $15$. $P(Y)$ needs 1 parameter, $P(X_1 | Y)$ needs 2 parameters, $P(X_2 | X_1, Y)$ needs 4 parameters, and $P(X_3 | X_1, X_2, Y)$ needs 8 parameters. Hence we have $1 + 2 + 4 + 8 = 15$.

2.  The rationale is to test knowledge about "power" of a model and overfitting/underfitting. Bayes Nets with fewer parameters have low capacity/power as they can model a more restricted class of distributions due to greater independence assumptions. A more powerful model would overfit on less data and a weak model would underfit. In this question, we are assuming that $D_l$ is *very* large.

    (i)

    - A. $e_{tr}(D, D_l) \geq e_{tr}(D, D_m) \geq e_{tr}(D,D_s)$. A larger dataset would be tougher to model than a smaller. Thus training error would be greater for a larger dataset.
    - B. $e_{te}(D,D_s)\geq e_{te}(D,D_m)\geq e_{te}(D,D_l)$. A smaller dataset would overfit for a complex model like $D$ and thus testing errors would be more.
    - C. $e_{tr}(D,D_l)\leq e_{te}(D,D_l)$. Training error is less than test error in general because we explicitly model the training data and need to generalize to test data.
    - D. $e_{tr}(D,D_s)\leq e_{te}(D,D_s)$. Overfitting for smaller data and complex model.

    (ii)

    - A. $e_{tr}(A,D_l)\geq e_{tr}(B,D_l)\geq e_{tr}(D,D_l)$. Weaker model underfits on large dataset.
    - B. $e_{te}(A,D_l)\geq e_{te}(B,D_l)\geq e_{te}(D,D_l)$. Same as above. Weaker model can't model the distribution well enough if we have a lot of data.
