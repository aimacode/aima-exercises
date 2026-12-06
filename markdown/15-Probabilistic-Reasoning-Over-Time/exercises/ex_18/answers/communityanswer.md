In the model of the sleep exercise, $P(es_0)=0.7$, $P(es_t \mid es_{t-1})=0.8$, $P(es_t \mid \lnot es_{t-1})=0.3$, and the two observations are independent given $EnoughSleep_t$, so the evidence "red eyes and sleeping in class" has likelihood $0.2\times0.1=0.02$ if the student slept enough and $0.7\times0.3=0.21$ if not.

**Why there is a fixed point.** Filtering alternates a prediction and an update. However sure one is that the student slept badly last night, the prediction step says that tonight they sleep enough with probability at least 0.3, because the transition model forgets the past at a fixed rate; and each day's evidence then multiplies the odds by the same likelihood ratio $0.02/0.21$. A single day of evidence cannot push the probability below

$$\frac{0.3\times0.02}{0.3\times0.02+0.7\times0.21} \approx 0.039,$$

so the evidence of past days, which only acts through the previous estimate, has a bounded effect, and the estimate settles at the value where one day's update exactly balances the drift of the prediction. (The quantity that keeps going down as evidence accumulates is the probability of the whole sequence of nights with enough sleep, not the filtered probability for one night.)

**Numerically.** With $p_t = P(es_t \mid \mathbf{e}_{1:t})$, $q_t = 0.8p_{t-1}+0.3(1-p_{t-1}) = 0.3+0.5p_{t-1}$ and

$$p_t = \frac{0.02\,q_t}{0.02\,q_t + 0.21(1-q_t)},$$

starting from $p_0=0.7$ the values are 0.1503, 0.0541, 0.0442, 0.0433, 0.04321, 0.04320, 0.04320, ..., stable to four decimal places after 5 days.

**Analytically.** Setting $p_t=p_{t-1}=p$ and $q=0.3+0.5p$, the condition $p(0.21-0.19q)=0.02q$ becomes

$$0.095p^2 - 0.143p + 0.006 = 0,$$

whose root in $[0,1]$ is

$$p = \frac{0.143-\sqrt{0.143^2-4\times0.095\times0.006}}{2\times0.095} = \frac{0.143-\sqrt{0.018169}}{0.19} \approx 0.0432.$$

(The other root, about 1.46, is not a probability.) The update map is increasing in $p$ and the iteration decreases monotonically from 0.7 towards this value, which is the fixed point.
