Each wheel shows each symbol with probability $1/4$, independently, so each of the $4^3 = 64$ outcomes has probability $1/64$. I read the payout table as paying only the first (best) line that matches, and the payout as the number of coins returned for the coin played.

**a.** The probabilities of the paying outcomes are:

| outcome | probability | payout |
|---|---|---|
| bar/bar/bar | $1/64$ | 20 |
| bell/bell/bell | $1/64$ | 15 |
| lemon/lemon/lemon | $1/64$ | 5 |
| cherry/cherry/cherry | $1/64$ | 3 |
| cherry/cherry/not cherry | $\frac{1}{4}\cdot\frac{1}{4}\cdot\frac{3}{4} = 3/64$ | 2 |
| cherry/not cherry/? | $\frac{1}{4}\cdot\frac{3}{4} = 12/64$ | 1 |

The expected return per coin is

$$\frac{20 + 15 + 5 + 3 + 3 \cdot 2 + 12 \cdot 1}{64} = \frac{61}{64} \approx 0.953,$$

i.e., a payback of about 95.3%.

**b.** A win is any of the outcomes above:

$$P(\text{win}) = \frac{1+1+1+1+3+12}{64} = \frac{19}{64} \approx 0.297.$$

(If a payout of 1 coin, which only gives the stake back, is not counted as a win, the probability is $7/64 \approx 0.109$.)

**c.** Each play changes the number of coins by the payout minus 1, i.e., on average by $61/64 - 1 = -3/64$, and it can decrease it by at most 1, so the player goes broke exactly at 0 coins. By Wald's identity the expected number of plays is then exactly

$$E[N] = \frac{10}{3/64} = \frac{640}{3} \approx 213.$$

The distribution is very skewed, though: a simulation of 200000 games starting with 10 coins gives a mean of about 215 plays, in agreement with the value above, but a median of only 21 plays. Most players go broke quickly, and a few lucky ones, after a big win, play for a very long time.

```python
import random, statistics

def payout(w):
    if w[0] == w[1] == w[2]:
        return {'bar': 20, 'bell': 15, 'lemon': 5, 'cherry': 3}[w[0]]
    if w[0] == w[1] == 'cherry':
        return 2
    return 1 if w[0] == 'cherry' else 0

def plays_until_broke(coins=10):
    n = 0
    while coins > 0:
        coins += payout([random.choice(['bar', 'bell', 'lemon', 'cherry'])
                         for _ in range(3)]) - 1
        n += 1
    return n

runs = [plays_until_broke() for _ in range(200000)]
print(statistics.mean(runs), statistics.median(runs))
```
