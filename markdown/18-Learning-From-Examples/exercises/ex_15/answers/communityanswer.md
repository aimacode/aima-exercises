A contradiction arises when the same input vector appears twice with different labels. Since the labels are random, two occurrences of the same input disagree with probability $1/2$.

With $m$ examples there are $\binom{m}{2}$ pairs; each pair has the same input with probability $2^{-n}$ and then contradicts with probability $1/2$. As in the birthday problem, if $m \ll 2^n$ the contradicting pairs are approximately independent rare events, so

$$P(\text{no contradiction}) \approx \exp\left(-\frac{m(m-1)}{2}\cdot\frac{1}{2^{n+1}}\right) \approx \exp\left(-\frac{m^2}{2^{n+2}}\right)\ .$$

Setting this equal to $0.5$ gives

$$m \approx \sqrt{2^{n+2}\ln 2} = 2\sqrt{\ln 2}\; 2^{n/2} \approx 1.67\cdot 2^{n/2}\ .$$

The exact value can be computed by tracking the number $k$ of distinct inputs seen so far without contradiction: a new example is a new input with probability $(2^n-k)/2^n$, and a repeat that agrees with the earlier label with probability $\frac{k}{2^n}\cdot\frac{1}{2}$. Running this recursion gives the smallest $m$ at which $P(\text{contradiction}) \ge 0.5$:

| $n$ | 4 | 6 | 8 | 10 | 12 | 16 | 20 |
|---|---|---|---|---|---|---|---|
| exact $m$ | 8 | 14 | 28 | 54 | 108 | 427 | 1706 |
| $\sqrt{2^{n+2}\ln 2}$ | 6.7 | 13.3 | 26.6 | 53.3 | 106.6 | 426.3 | 1705.1 |

So the number of examples grows as $2^{n/2}$, i.e., the square root of the size of the instance space; a consistent hypothesis can be found for random data until about that many examples have been seen, which is why consistency with a small training set says little about whether there is any pattern to learn.
