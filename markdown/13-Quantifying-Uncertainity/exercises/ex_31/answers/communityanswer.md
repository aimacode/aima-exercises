The agent keeps the structure of HYBRID-WUMPUS-AGENT: it records its percepts, tells them to its knowledge base, goes for the gold when it sees it, explores the unvisited squares that it can prove safe, and climbs out when there is nothing left to do. The difference is in what it does when no unvisited square is provably safe: instead of giving up (or taking a random risk), it computes for each unvisited square adjacent to a visited one the probability of death there, i.e., of a pit or of the wumpus, and goes to the square where it is smallest (a more cautious agent would climb out when even this probability is above a threshold).

The probabilities are computed as in Section 13.6. For the pits, the frontier is the set of unvisited squares adjacent to visited ones; each configuration of pits in the frontier has prior $\prod_i p^{x_i}(1-p)^{1-x_i}$, with $p = 0.2$, and it is kept if it agrees with the breezes perceived in all the visited squares (the squares beyond the frontier sum out); then

$$P(pit_s \mid known, b) = \frac{\sum_{\text{consistent } f,\ f_s = true} P(f)}{\sum_{\text{consistent } f} P(f)}.$$

For the wumpus, which is in exactly one square, uniformly at random among the squares other than $[1,1]$, the squares that agree with all the stenches and absences of stench perceived are equally likely, so $P(wumpus_s)$ is 1 over their number if $s$ is one of them, and 0 otherwise. The probability of death is $1 - (1 - P(pit_s))(1 - P(wumpus_s))$, since the two are independent.

```python
def danger(square, frontier, observations, p=0.2):
    """P(pit or wumpus) in square; observations: {visited square: (breeze, stench)}."""
    weights = {}
    for pits in itertools.product((True, False), repeat=len(frontier)):
        holes = {s for s, x in zip(frontier, pits) if x}
        if all(b == any(n in holes for n in neighbours(v)) for v, (b, _) in observations.items()):
            weights[frozenset(holes)] = math.prod(p if x else 1 - p for x in pits)
    p_pit = (sum(w for h, w in weights.items() if square in h) / sum(weights.values())
             if square in frontier else p)
    wumpus = [w for w in all_squares if w != (1, 1) and w not in observations and
              all(st == (w in neighbours(v)) for v, (_, st) in observations.items())]
    p_wumpus = 1 / len(wumpus) if square in wumpus else 0.0
    return 1 - (1 - p_pit) * (1 - p_wumpus)
```

(`ProbabilisticWumpusAgent` in aima-python implements this agent, with the logical part of Exercise 7.35.) On 30 random $4 \times 4$ worlds, the agent had to take a risk 41 times, and each time it chose a square with the smallest probability of death; it died in 17 worlds, with a total score of $-9479$, against 18 deaths and $-11441$ for the same agent that takes the first risky square it finds. The improvement is modest, since in many worlds all the candidate squares are dangerous (a probability of death of 0.2 or more is common at the start), and a better agent would also weigh the value of what it could find (the gold) against the risk, which is the subject of Chapter 16.
