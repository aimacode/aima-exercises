In a naive Bayes model the effects $E_1, \ldots, E_n$ are conditionally independent given the cause, so that $\textbf{P}(Cause, E_1, \ldots, E_n) = \textbf{P}(Cause) \prod_i \textbf{P}(E_i \mid Cause)$. If the evidence $\textbf{e}$ assigns values to a subset $\textbf{E}$ of the effects and $\textbf{Y}$ are the other effects, then summing over $\textbf{Y}$ gives

$$\textbf{P}(Cause \mid \textbf{e}) = \alpha \sum_{\textbf{y}} \textbf{P}(Cause) \prod_{E_i \in \textbf{E}} \textbf{P}(e_i \mid Cause) \prod_{Y_j \in \textbf{Y}} P(y_j \mid Cause) = \alpha\, \textbf{P}(Cause) \prod_{E_i \in \textbf{E}} \textbf{P}(e_i \mid Cause),$$

since the sum over the values of each unobserved effect of $P(y_j \mid Cause)$ is 1. Hence the unobserved effects can simply be ignored:

```python
def naive_bayes_ask(prior, likelihood, evidence):
    """prior: {c: P(c)}; likelihood: {effect: {c: {v: P(effect = v | c)}}};
    evidence: {effect: v} for any subset of the effects."""
    scores = {c: prior[c] * math.prod(likelihood[e][c][v] for e, v in evidence.items())
              for c in prior}
    total = sum(scores.values())
    return {c: s / total for c, s in scores.items()}
```

The algorithm takes time $O(|Cause| \cdot |\textbf{e}|)$, linear in the number of observed effects. For instance, with $P(cause) = 0.3$, $P(e_1 \mid cause) = 0.8$, $P(e_1 \mid \lnot cause) = 0.3$, $P(e_3 \mid cause) = 0.6$, $P(e_3 \mid \lnot cause) = 0.5$, and the evidence $e_1 \land \lnot e_3$ ($E_2$ unobserved), the unnormalized values are $0.3 \cdot 0.8 \cdot 0.4 = 0.096$ and $0.7 \cdot 0.3 \cdot 0.5 = 0.105$, hence $P(cause \mid e_1, \lnot e_3) = 0.096/0.201 \approx 0.478$, the same value that inference by enumeration on the whole network gives.
