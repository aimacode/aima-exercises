By definition, the maximum a posteriori hypothesis maximizes $P(\mathbf{d}|h_i)P(h_i)$ and the maximum likelihood one maximizes $P(\mathbf{d}|h_i)$; each of them predicts $P(D_{N+1}=lime|h) = q_h$, one of the five values $0, 0.25, 0.5, 0.75, 1$. With the data and the code of Exercise 20.1 one only has to add, after each candy,

```python
h_map = max(range(5), key=lambda i: post[i])
likelihood = [q ** limes * (1 - q) ** cherries for q in LIME]
h_ml = max(range(5), key=lambda i: likelihood[i])
```

and plot `LIME[h_map]` and `LIME[h_ml]` next to the Bayesian prediction. For the all-cherry data of $h_1$ the curves are deterministic: $h_{ML} = h_1$ from the first candy on (its likelihood is 1, the others are smaller), and therefore $P(lime|h_{ML}) = 0$ immediately. Instead, $h_{MAP}$ is $h_3$ after 1 candy (score $0.4 \cdot 0.5 = 0.2$ against $0.15$ of $h_2$), $h_2$ after 2 candies ($0.2 \cdot 0.75^2 = 0.1125$ against $0.1$ of $h_1$ and $h_3$) and $h_1$ from the third candy on, and hence $P(lime|h_{MAP})$ is $0.5, 0.25, 0, 0, \ldots$ (and $0.5$ with no data, when $h_{ML}$ is not defined since all the likelihoods are 1).

On any data set the two curves are step functions that jump between the five values, unlike the Bayesian curve of Exercise 20.1. Of the two, the ML curve follows the observed fraction of limes and jumps earlier and more often (after a first lime it predicts lime with certainty, a rather bold prediction from one candy), while the MAP curve is held near $0.5$ by the prior of $h_3$ and changes only when the data outweigh it. As $N$ grows, the three predictions converge to the true $q_i$, and in my runs with 1000 candies from each hypothesis $h_{MAP} = h_{ML} = h_i$ in all five cases, and the Bayesian prediction is within 0.01 of $q_i$. Hence the difference matters only for small data sets, where the Bayesian prediction is the most cautious and MAP is a reasonable compromise between it and the overconfident ML.
