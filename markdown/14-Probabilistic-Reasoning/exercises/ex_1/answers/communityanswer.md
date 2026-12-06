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
| $a$ | 0.2 |
| $b$ | 0.6 |
| $c$ | 0.8 |

and the same table is shared by $X_1$, $X_2$ and $X_3$.

**b.** By Bayes' rule, for a coin with heads probability $p$ and any particular order of two heads and one tail,

$$P(Coin \mid 2\ heads, 1\ tail) = \alpha\, P(Coin)\, p^2(1-p).$$

The prior is uniform and the number of orderings (3) is the same for every coin, so both cancel in the normalization:

| $Coin$ | $p^2(1-p)$ | posterior |
|:-:|:-:|:-:|
| $a$ | $0.04\times0.8=0.032$ | $0.032/0.304 \approx 0.105$ |
| $b$ | $0.36\times0.4=0.144$ | $0.144/0.304 \approx 0.474$ |
| $c$ | $0.64\times0.2=0.128$ | $0.128/0.304 \approx 0.421$ |

The most likely coin is $b$: the likelihood $p^2(1-p)$ peaks at the observed frequency $p=2/3$, and it falls off faster towards 0.8 than towards 0.6.
