**a.** The coin drawn is the only common cause of the three flips, and given the coin the flips are independent. The network therefore has a root $Coin$, with domain $\{a,b,c\}$, and three Boolean children $X_1$, $X_2$, $X_3$ (true meaning heads):

```
          Coin
        /   |   \
      X1    X2    X3
```

The CPTs are

$$P(Coin=a)=P(Coin=b)=P(Coin=c)=1/3,$$

| $Coin$ | $P(X_i = heads \mid Coin)$ |
|:-:|:-:|
| $a$ | 0.30 |
| $b$ | 0.60 |
| $c$ | 0.75 |

and the same table is shared by $X_1$, $X_2$ and $X_3$.

**b.** By Bayes' rule, for a coin with heads probability $p$ and any particular order of two heads and one tail,

$$P(Coin \mid 2\ heads, 1\ tail) = \alpha\, P(Coin)\, p^2(1-p).$$

The prior is uniform and the number of orderings (3) is the same for every coin, so both cancel in the normalization:

| $Coin$ | $p^2(1-p)$ | posterior |
|:-:|:-:|:-:|
| $a$ | $0.09\times0.7=0.063$ | $0.063/0.347625 \approx 0.181$ |
| $b$ | $0.36\times0.4=0.144$ | $0.144/0.347625 \approx 0.414$ |
| $c$ | $0.5625\times0.25=0.140625$ | $0.140625/0.347625 \approx 0.405$ |

The most likely coin is $b$, but only narrowly ahead of $c$: the likelihood $p^2(1-p)$ peaks at $p=2/3$, and 0.6 and 0.75 lie on opposite sides of it at almost the same likelihood.
