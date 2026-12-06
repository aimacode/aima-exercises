The variance update is

$$\sigma_{t+1}^2 = g(\sigma_t^2), \qquad g(v) = \frac{(v+\sigma_x^2)\,\sigma_z^2}{v+\sigma_x^2+\sigma_z^2},$$

and, unlike the mean, it does not depend on the observations.

**a.** The sequence can be computed and plotted with a few lines:

```python
import matplotlib.pyplot as plt

def variances(sx2, sz2, v0=1.0, steps=20):
    v, out = v0, [v0]
    for _ in range(steps):
        v = (v + sx2) * sz2 / (v + sx2 + sz2)
        out.append(v)
    return out

for sx2, sz2 in [(1, 1), (4, 1), (1, 4), (0.01, 1), (1, 0.01)]:
    plt.plot(variances(sx2, sz2), label=f"sx2={sx2}, sz2={sz2}")
plt.xlabel("t"); plt.ylabel("sigma_t^2"); plt.legend(); plt.show()
```

With $\sigma_0^2=1$ the first values are

| $\sigma_x^2$ | $\sigma_z^2$ | $t=1$ | $t=2$ | $t=3$ | $t=5$ | $t=10$ | limit |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 1 | 1 | 0.667 | 0.625 | 0.619 | 0.618 | 0.618 | 0.618 |
| 4 | 1 | 0.833 | 0.829 | 0.828 | 0.828 | 0.828 | 0.828 |
| 1 | 4 | 1.333 | 1.474 | 1.528 | 1.557 | 1.562 | 1.562 |
| 0.01 | 1 | 0.502 | 0.339 | 0.259 | 0.181 | 0.120 | 0.095 |
| 1 | 0.01 | 0.00995 | 0.00990 | 0.00990 | 0.00990 | 0.00990 | 0.00990 |

The variance converges quickly and monotonically, except when $\sigma_x^2$ is much smaller than $\sigma_z^2$, where it decreases slowly.

**b.** A fixed point satisfies $\sigma^2 = g(\sigma^2)$, i.e., $\sigma^2(\sigma^2+\sigma_x^2+\sigma_z^2) = (\sigma^2+\sigma_x^2)\sigma_z^2$, i.e.,

$$\sigma^4 + \sigma_x^2\sigma^2 - \sigma_x^2\sigma_z^2 = 0,$$

whose only nonnegative root is

$$\sigma^2 = \frac{-\sigma_x^2 + \sqrt{\sigma_x^4 + 4\sigma_x^2\sigma_z^2}}{2}.$$

(For $\sigma_x^2=\sigma_z^2=1$ this is $(\sqrt5-1)/2 \approx 0.618$.) Convergence from any $\sigma_0^2 \ge 0$ follows because $g$ is a contraction on $[0,\infty)$ when $\sigma_x^2>0$:

$$g'(v) = \frac{\sigma_z^4}{(v+\sigma_x^2+\sigma_z^2)^2} \le \left(\frac{\sigma_z^2}{\sigma_x^2+\sigma_z^2}\right)^2 < 1,$$

so $|\sigma_{t+1}^2-\sigma^2| = |g(\sigma_t^2)-g(\sigma^2)| \le \left(\frac{\sigma_z^2}{\sigma_x^2+\sigma_z^2}\right)^2 |\sigma_t^2-\sigma^2|$, and the error decreases geometrically. Since $g$ is increasing, the sequence is moreover monotone (decreasing if $\sigma_0^2>\sigma^2$, increasing if $\sigma_0^2<\sigma^2$).

**c.** As $\sigma_x^2\rightarrow 0$, $\sigma^2 \approx \sigma_x\sigma_z \rightarrow 0$: the state hardly moves, so every new observation is another measurement of (almost) the same quantity, and averaging more and more observations makes the estimate exact. With $\sigma_x^2=0$ exactly, $\sigma_t^2 = \sigma_0^2\sigma_z^2/(\sigma_z^2+t\sigma_0^2)$, the variance of an average of $t$ readings, which tends to 0 only as $1/t$; this is also why the contraction factor tends to 1 and convergence becomes slow.

As $\sigma_z^2\rightarrow 0$, $\sigma^2 \approx \sigma_z^2 \rightarrow 0$, and $g(v)\approx\sigma_z^2$ for every $v$: the sensor is almost exact, so after a single observation the state is known as precisely as one reading allows, whatever the previous uncertainty and the transition noise. The filter then simply believes the latest observation ($\mu_{t+1}\approx z_{t+1}$).
