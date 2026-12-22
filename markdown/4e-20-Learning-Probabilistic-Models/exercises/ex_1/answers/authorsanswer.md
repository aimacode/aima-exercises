(i) False.

(ii) False.

(iii) True. Since there are equal numbers of training examples in each class, the class prior is uniform, and the decision depends only on the sign of $\sum_i \log\frac{P(f_i|+1)}{P(f_i|-1)}$; doubling the features doubles this sum, which does not change its sign (and a tie stays a tie), so every prediction, and hence the test accuracy, is the same with either feature set.

(iv) False.

(v) True.

(vi) False.

Naïve Bayes makes the conditional independence assumption that all features are independent given the class label. Redundant features lead to "overconfidence": the conditional probabilities are pushed towards 0 or 1, although here, with equal class priors, the predicted classes do not change.
