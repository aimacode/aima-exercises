**a.** The first heads appears on toss $n$ with probability $2^{-n}$, and then the prize is $2^n$, so

$$EMV = \sum_{n=1}^{\infty} 2^{-n}\, 2^n = \sum_{n=1}^{\infty} 1 = \infty.$$

**b.** This is a matter of personal risk attitude. I would pay only a few dollars, perhaps 5 to 10 dollars: half of the time the game pays 2 dollars, and the chance of winning more than 64 dollars is $1/64$. Most people, asked the same question, name similarly small amounts.

**c.** If the player starts with nothing, the final state after a game that ends at toss $n$ is $S_{2^n}$, with utility $a\log_2 2^n + b = an + b$. Hence

$$EU = \sum_{n=1}^\infty 2^{-n}(an+b) = a\sum_{n=1}^\infty \frac{n}{2^n} + b = 2a + b,$$

using $\sum_n n x^n = x/(1-x)^2 = 2$ for $x=1/2$. This is the utility of having 4 dollars for sure ($a\log_2 4 + b$), so the game is worth exactly 4 dollars to such an agent.

**d.** With initial wealth $k$, paying $c$ to play is rational as long as the expected utility of playing is at least the utility of not playing:

$$\sum_{n=1}^{\infty} 2^{-n}\log_2(k - c + 2^n) \ \ge\ \log_2 k$$

(the constants $a>0$ and $b$ cancel). The maximum price $c^*(k)$ is the value of $c$ at which equality holds; there is no closed form, but the left side is decreasing in $c$, so it is easily found numerically (the series converges quickly):

| $k$ (dollars) | 1 | 10 | 100 | 1,000 | 10,000 | 1,000,000 | $10^9$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $c^*$ (dollars) | 2.82 | 4.97 | 7.79 | 10.95 | 14.24 | 20.87 | 30.84 |

For large $k$, $c^*(k)\approx \log_2 k + 1$: the price grows only logarithmically with wealth, so even a millionaire should pay only about 21 dollars. (For $k=1$ the rational price exceeds the initial wealth, which assumes the player can borrow the difference.)

```python
from math import log2
from scipy.optimize import brentq

def max_price(k, terms=200):
    eu = lambda c: sum(2**-n * log2(k - c + 2**n) for n in range(1, terms)) - log2(k)
    return brentq(eu, 0, k + 1.999)
```

(At $c = k + 2$ the first term is $\log_2 0$, and hence the bracket ends at a fixed distance below $k + 2$; indeed, for $k = 10^9$ a margin of $10^{-9}$ is lost in floating point.)
