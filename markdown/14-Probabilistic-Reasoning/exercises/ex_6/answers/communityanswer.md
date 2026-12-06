**a.** Let $\mathbf{e}$ be the evidence, which includes all of ${MB}(Y)$, let $X$ be another unobserved variable and $\mathbf{Z}$ the remaining unobserved variables. The posterior of $X$ is

$$P(x \mid \mathbf{e}) = \alpha \sum_{\mathbf{z}} \sum_{y} \prod_{j} P(v_j \mid {parents}(V_j)).$$

The variable $Y$ appears only in its own factor $P(y \mid {parents}(Y))$ and in the factors $P(c \mid {parents}(C))$ of its children $C$. All the other variables in these factors (the parents of $Y$, the children of $Y$ and the other parents of the children) belong to ${MB}(Y)$ and are therefore fixed by the evidence. Hence

$$K = \sum_y P(y \mid {parents}(Y)) \prod_{C \in {Children}(Y)} P(c \mid {parents}(C))$$

is a constant that does not depend on $x$ or $\mathbf{z}$; it can be taken out of the sums and absorbed into $\alpha$.

Now remove $Y$, giving each child $C$ any CPT conditioned on its remaining parents. In the new network the factors of the children again involve only observed variables, so they are also a constant $K'$, and

$$P'(x \mid \mathbf{e}) = \alpha' K' \sum_{\mathbf{z}} \prod_{V_j \notin \{Y\}\cup {Children}(Y)} P(v_j \mid {parents}(V_j)) = P(x \mid \mathbf{e}),$$

since both sides are the same product of the untouched factors, normalized. So the posterior of every other unobserved variable is unchanged. (Removing $Y$ does change the probability of the evidence, which is why the result is only about posteriors.)

**b.** (i) Rejection sampling estimates the posterior of the network it samples from, and by (a) the reduced network has the same posteriors for the remaining variables, so $Y$ can be removed. One variable fewer is sampled, but the acceptance rate changes, because the children of $Y$ are now sampled from their new CPTs and match the evidence with a different probability; with a poor choice it can drop sharply (to zero, if a new CPT gives probability 0 to an observed value), so the CPTs given to the children should approximate $\sum_y P(c \mid y,\ldots)\,P(y \mid {parents}(Y))$.

(ii) In likelihood weighting the children of $Y$ are evidence, so the value sampled for $Y$ influences no other sampled variable: it only multiplies the weight by $\prod_C P(c \mid {parents}(C))$, a factor that depends on the sampled $y$ and on nothing else. Removing $Y$ replaces this random factor with one that is the same for every sample and cancels in the normalization, so the estimate stays consistent and its variance decreases. So $Y$ can be removed, and it is worth doing.
