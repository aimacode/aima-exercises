In the umbrella world $P(r_t \mid r_{t-1})=0.7$, $P(r_t \mid \lnot r_{t-1})=0.3$, $P(u_t \mid r_t)=0.9$, $P(u_t \mid \lnot r_t)=0.2$, and $P(r_0)=0.5$.

**a.** Let $p_t = P(r_t \mid u_{1:t})$. One filtering step with $u_{t+1}$ is

$$q_t = 0.7p_t + 0.3(1-p_t) = 0.3+0.4p_t, \qquad p_{t+1} = f(p_t) = \frac{0.9\,q_t}{0.9\,q_t + 0.2(1-q_t)} = \frac{0.9\,q_t}{0.2+0.7\,q_t}.$$

The map $q \mapsto 0.9q/(0.2+0.7q)$ is increasing (its derivative is $0.18/(0.2+0.7q)^2>0$) and $q_t$ is increasing in $p_t$, so $f$ is increasing. Then $p_1 = f(p_0) \approx 0.818 > p_0 = 0.5$, and by induction $p_t > p_{t-1}$ implies $p_{t+1}=f(p_t) > f(p_{t-1}) = p_t$: the sequence is monotonically increasing. If $p^*$ is the fixed point and $p_t<p^*$, then $p_{t+1}=f(p_t)<f(p^*)=p^*$, so the sequence is bounded by $p^*$ and converges to it. Setting $p=f(p)$ with $q=0.3+0.4p$:

$$p(0.2+0.7(0.3+0.4p)) = 0.9(0.3+0.4p) \iff 0.28p^2+0.05p-0.27=0,$$

whose positive root is

$$p^* = \frac{-0.05+\sqrt{0.3049}}{0.56} \approx 0.8967.$$

The filtered values are 0.818, 0.883, 0.895, 0.896, 0.8967, ..., so after about five days the fixed point is reached to four decimal places.

**b.** Starting from $P(r_2 \mid u_1,u_2) \approx 0.8834$, prediction only applies the transition model:

$$P(r_{2+k+1} \mid u_{1:2}) = 0.7P(r_{2+k} \mid u_{1:2}) + 0.3(1-P(r_{2+k} \mid u_{1:2})).$$

The values for $k=1,\ldots,20$ are

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 15 | 20 |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $P(r_{2+k} \mid u_{1:2})$ | 0.6533 | 0.5613 | 0.5245 | 0.5098 | 0.5039 | 0.5016 | 0.5006 | 0.5003 | 0.50004 | 0.500000 | 0.500000 |

and a plot of them decays geometrically to 0.5 (they can be plotted with `matplotlib` from the recurrence above). To prove the limit, let $x_k = P(r_{2+k} \mid u_{1:2}) - 0.5$. Then

$$x_{k+1} = 0.3+0.4\,P(r_{2+k} \mid u_{1:2}) - 0.5 = 0.4\,(P(r_{2+k} \mid u_{1:2}) - 0.5) = 0.4\,x_k,$$

so $x_k = 0.4^k x_0 \rightarrow 0$, i.e., $P(r_{2+k} \mid u_{1:2}) = 0.5 + 0.3834\cdot 0.4^k \rightarrow 0.5$. In other words, 0.5 is the stationary distribution of the transition matrix (the eigenvector with eigenvalue 1, by symmetry of the matrix), and the other eigenvalue, $0.7-0.3=0.4$, gives the rate at which the evidence is forgotten.
