The ensemble errs when more than half of the $K$ hypotheses err. With independent errors the number of wrong hypotheses is binomial with parameters $K$ and $\epsilon$, and therefore, for $K$ odd,

$$P(\text{ensemble error}) = \sum_{k > K/2} \binom{K}{k} \epsilon^k (1 - \epsilon)^{K - k};$$

for $K$ even a tie with $K/2$ wrong votes is possible, and if it is broken by a fair coin the term $\frac{1}{2}\binom{K}{K/2}\epsilon^{K/2}(1-\epsilon)^{K/2}$ is added (counting every tie as an error would give a larger value, e.g., 0.367 instead of 0.267 for $K = 10$ and $\epsilon = 0.4$). The values are

| | $\epsilon = 0.1$ | $\epsilon = 0.2$ | $\epsilon = 0.4$ |
|---|---|---|---|
| $K = 5$ | 0.00856 | 0.0579 | 0.317 |
| $K = 10$ | 0.000891 | 0.0196 | 0.267 |
| $K = 20$ | $4 \times 10^{-6}$ | 0.00158 | 0.186 |

and the ensemble is much better than its members when $\epsilon$ is small, and still better (though far less) when $\epsilon = 0.4$. The improvement vanishes as $\epsilon$ approaches 0.5, and for $\epsilon > 0.5$ voting makes things worse. A simulation with 40000 random draws per case agrees with the table to within 0.01.

Without independence the ensemble can indeed be worse than $\epsilon$. Take $K = 3$ hypotheses, each wrong on a fraction $\epsilon \le 1/2$ of the examples, and arrange the errors in such a way that on a fraction $1.5\,\epsilon$ of the examples two of them are wrong (each of the three pairs on a third of that fraction) and on the remaining examples all three are right. Each hypothesis is then wrong on $2 \times 0.5\,\epsilon = \epsilon$ of the examples, while the majority is wrong on $1.5\,\epsilon$. At the opposite extreme, with perfectly correlated errors the ensemble is as good as one member and no better, which is the reason why ensemble methods (bagging, boosting, random forests) try to make the errors of their members as different as possible.
