**a.** The core temperature $T$ influences both the gauge reading $G$ and the chance that the gauge is faulty $F_G$; the reading depends on the temperature and on whether the gauge works; the alarm $A$ depends on the reading and on whether the alarm works, $F_A$:

```
   T ------> F_G
    \        /
     v      v
        G        F_A
         \       /
          v     v
             A
```

i.e., the arcs are $T\rightarrow G$, $T\rightarrow F_G$, $F_G\rightarrow G$, $G\rightarrow A$, $F_A\rightarrow A$.

**b.** It is not a polytree: ignoring directions, $T - F_G - G - T$ is a cycle, so there are two undirected paths between $T$ and $G$. The cycle is forced by the statement that the gauge fails more often at high temperature (the arc $T\rightarrow F_G$) while the reading depends on the temperature directly.

**c.** With $t$, $g \in \{normal, high\}$:

| $T$ | $F_G$ | $P(G=normal)$ | $P(G=high)$ |
|:-:|:-:|:-:|:-:|
| $normal$ | $f$ | $x$ | $1-x$ |
| $normal$ | $t$ | $y$ | $1-y$ |
| $high$ | $f$ | $1-x$ | $x$ |
| $high$ | $t$ | $1-y$ | $y$ |

**d.** The alarm sounds exactly when the reading is high and the alarm is not faulty:

| $G$ | $F_A$ | $P(A=true)$ |
|:-:|:-:|:-:|
| $normal$ | $f$ | 0 |
| $normal$ | $t$ | 0 |
| $high$ | $f$ | 1 |
| $high$ | $t$ | 0 |

**e.** Given $\lnot f_A$, the alarm sounds iff $G=high$, so the evidence $a, \lnot f_A, \lnot f_G$ is equivalent to $G=high, \lnot f_G$ (and $F_A$ is independent of $T$). Write $p=P(T=high)$, $g_h = P(f_G \mid T=high)$, $g_n = P(f_G \mid T=normal)$. Then

$$P(T=high \mid a, \lnot f_A, \lnot f_G) = \frac{P(T=high)P(\lnot f_G \mid T=high)P(G=high \mid T=high,\lnot f_G)}{\sum_{t} P(t)P(\lnot f_G \mid t)P(G=high \mid t,\lnot f_G)}
= \frac{p\,(1-g_h)\,x}{p\,(1-g_h)\,x + (1-p)\,(1-g_n)\,(1-x)}.$$

The terms $P(a \mid G=high,\lnot f_A)=1$ and $P(\lnot f_A)$ appear in both numerator and denominator and cancel. Note that $y$ does not appear, since the gauge is known to be working.
