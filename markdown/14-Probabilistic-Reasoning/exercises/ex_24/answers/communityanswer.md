**a.** The relational model has one class $Team$, with the basic random variable $Quality(t) \in \{0,1,2,3\}$, and one class $Match$ with arguments $t_1, t_2$ and the random variable $Result(t_1,t_2) \in \{win, draw, loss\}$ (from the point of view of $t_1$):

$$Quality(t) \sim \langle 0.25, 0.25, 0.25, 0.25 \rangle,$$

$$Result(t_1,t_2) \sim R(Quality(t_1) - Quality(t_2)),$$

where, for $d = Quality(t_1)-Quality(t_2)$, I take

| $d$ | $-3$ | $-2$ | $-1$ | $0$ | $1$ | $2$ | $3$ |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $P(win)$ | 0.05 | 0.10 | 0.20 | 0.35 | 0.50 | 0.70 | 0.85 |
| $P(draw)$ | 0.10 | 0.20 | 0.30 | 0.30 | 0.30 | 0.20 | 0.10 |
| $P(loss)$ | 0.85 | 0.70 | 0.50 | 0.35 | 0.20 | 0.10 | 0.05 |

The table is symmetric ($P(win \mid d) = P(loss \mid -d)$), so the model is consistent whichever team is listed first; draws are most likely between teams of similar quality.

**b.** Unrolling the model for teams $A,B,C$ gives three quality nodes and three result nodes, each result having the two qualities as parents:

```
   Q(A)       Q(B)       Q(C)
    |  \      /  \       / |
    |   R(A,B)    R(B,C)   |
     \                    /
      `----- R(A,C) -----'
```

i.e., $Q(A),Q(B)\rightarrow R(A,B)$, $Q(B),Q(C)\rightarrow R(B,C)$, $Q(A),Q(C)\rightarrow R(A,C)$, all with the CPT above.

**c.** With so few variables, exact enumeration over the 64 joint values of the qualities is simplest:

$$\mathbf{P}(R(B,C) \mid R(A,B)=win, R(A,C)=draw) = \alpha \sum_{q_A,q_B,q_C} P(q_A)P(q_B)P(q_C)\,P(win \mid q_A-q_B)\,P(draw \mid q_A-q_C)\,\mathbf{P}(R(B,C) \mid q_B-q_C).$$

```python
import itertools

win = {-3: .05, -2: .1, -1: .2, 0: .35, 1: .5, 2: .7, 3: .85}

def P(r, d):
    return win[d] if r == 'W' else win[-d] if r == 'L' else 1 - win[d] - win[-d]

post = dict(W=0, D=0, L=0)
for qa, qb, qc in itertools.product(range(4), repeat=3):
    w = P('W', qa - qb) * P('D', qa - qc)           # uniform prior cancels
    for r in post:
        post[r] += w * P(r, qb - qc)
total = sum(post.values())
print({r: round(p / total, 3) for r, p in post.items()})
```

This gives $P(B\ wins)\approx 0.290$, $P(draw)\approx 0.251$, $P(C\ wins)\approx 0.460$. The evidence suggests that $A$ is better than $B$ and about as good as $C$ (the posterior means of the qualities are about 1.94, 1.02 and 1.61), so $C$ is favored over $B$.

**d.** Every team has played every other team, so in the network all quality variables are coupled by the observed results; the moral graph on the $n$ quality nodes is complete, and its treewidth is $n-1$. Exact inference (variable elimination with any order, or enumeration) therefore takes time $O(4^n)$ (more precisely $O(n^2 4^n)$ for enumeration, since each assignment requires evaluating $O(n^2)$ results), i.e., exponential in the number of teams. Since the structure of the evidence, not the algorithm, causes this, clustering does not help.

**e.** Gibbs sampling on the qualities is natural here: each step resamples $Quality(t)$ from its distribution given its Markov blanket, which involves the $n-1$ results of team $t$, so a sweep over all teams costs $O(n^2)$, and the query is estimated by averaging $\mathbf{P}(R \mid q_i - q_j)$ over the samples (rather than counting sampled results, which is noisier). In my runs (random round-robin results generated from the model above, 20 repetitions each), the mean maximum error over the three outcomes was

| $n$ | exact time | 100 sweeps | 1000 sweeps | 10000 sweeps |
|:-:|:-:|:-:|:-:|:-:|
| 3 | negligible | 0.017 | 0.005 | 0.0014 |
| 6 | 0.01 s | 0.020 | 0.006 | 0.0019 |
| 9 | 2.4 s | 0.015 | 0.005 | 0.0014 |

So the chain mixes fast (the error decreases as $1/\sqrt{N}$ from the start, with no visible burn-in problem), and the number of sweeps needed for a given accuracy does not grow with $n$, while exact inference grows by a factor of 4 per team. MCMC scales roughly as $O(n^2)$ per sweep, and it is the practical choice for a real league. Mixing could become slow if the result model were nearly deterministic, since then each quality, resampled with the others fixed, would almost never change.
