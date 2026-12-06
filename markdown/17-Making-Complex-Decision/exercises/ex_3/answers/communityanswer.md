With $R(s) = 0.5$ in each nonterminal state (and, say, $\gamma = 0.9$) a policy that never enters a terminal state collects $0.5/(1-\gamma) = 5$ from any square, which is more than either terminal can give. Hence, any policy that keeps the agent away from (4,3) and (4,2) with probability 1 is optimal, and the set of Figure sequential-decision-policies-figure(b) contains many of them. I select the one that value iteration returns when ties are broken by taking the first action in the list:

| square | (1,1) | (2,1) | (3,1) | (4,1) | (1,2) | (3,2) | (1,3) | (2,3) | (3,3) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| action | $Right$ | $Left$ | $Left$ | $Down$ | $Right$ | $Left$ | $Right$ | $Left$ | $Left$ |

Note that the squares next to a terminal choose an action whose two slips are both harmless: from (3,2) $Left$ bumps into the obstacle and may slip to (3,3) or (3,1), from (3,3) $Left$ may slip to (3,2) or bump into the top wall, and from (4,1) $Down$ bumps into the wall and may slip to (3,1) or bump into the right wall.

Restricted to the squares reachable from (1,1), the transition matrix of this policy is

$$
\begin{array}{c|ccccc}
 & (1,1) & (2,1) & (1,2) & (1,3) & (2,3) \\ \hline
(1,1) & 0.1 & 0.8 & 0.1 & 0 & 0 \\
(2,1) & 0.8 & 0.2 & 0 & 0 & 0 \\
(1,2) & 0.1 & 0 & 0.8 & 0.1 & 0 \\
(1,3) & 0 & 0 & 0.1 & 0.1 & 0.8 \\
(2,3) & 0 & 0 & 0 & 0.8 & 0.2
\end{array}
$$

(e.g., from (1,1) the move $Right$ succeeds with probability 0.8, the slip $Up$ leads to (1,2) and the slip $Down$ bumps into the wall). These five squares form a closed class, since from (2,1) and (2,3) the action $Left$ can only slip into the obstacle or into a wall. Their stationary distribution $\pi$ solves $\pi = \pi P$ with $\sum_s \pi(s) = 1$; the balance equations of (2,1) and (2,3) give $\pi(2,1) = \pi(1,1)$ and $\pi(2,3) = \pi(1,3)$. Then the balance equation of (1,1), $0.9\,\pi(1,1) = 0.8\,\pi(2,1) + 0.1\,\pi(1,2)$, gives $\pi(1,2) = \pi(1,1)$, and that of (1,2), $0.2\,\pi(1,2) = 0.1\,\pi(1,1) + 0.1\,\pi(1,3)$, gives $\pi(1,3) = \pi(1,1)$. Therefore, in the limit, the agent spends a fraction $1/5$ of the time in each of (1,1), (2,1), (1,2), (1,3) and (2,3), and no time in the other squares. Since the chain is also aperiodic (it has self-loops), the distribution of the state also converges to this vector (cf. Exercise markov-convergence-exercise). Finally, the squares (3,1), (3,2), (3,3) and (4,1) are transient under this policy (each of them eventually leaks into the closed class through (2,1) or (2,3)), and therefore the same limit holds whatever the starting square.
