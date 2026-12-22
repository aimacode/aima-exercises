

You have classification data with classes $Y \in \{+1,-1\}$ and features $F_i \in \{+1,-1\}$ for $i \in \{1, \ldots, K\}$. Say you duplicate each feature, so now each example has $2K$ features, with $F_{K+i} = F_i$ for $i \in \{1, \ldots, K\}$. Compare the <i>original</i> feature set with the <i>doubled</i> one and indicate whether the below statements are true or false for Naïve Bayes. You may assume that in the case of ties, class $+1$ is always chosen. Assume that there are equal numbers of training examples in each class.<br>

(i) The test accuracy could be higher with the original features.<br>

(ii) The test accuracy could be higher with the doubled features.<br>

(iii) The test accuracy will be the same with either feature set.<br>

(iv) On a given training instance, the conditional probability $P(Y|F_1,\ldots)$ on a training instance could be more extreme (i.e. closer to 0 or 1) with the original features.<br>

(v) On a given training instance, the conditional probability $P(Y|F_1,\ldots)$ on a training instance could be more extreme (i.e. closer to 0 or 1) with the doubled features.<br>

(vi) On a given training instance, the conditional probability $P(Y|F_1,\ldots)$ on a training instance will be the same with either feature set.
