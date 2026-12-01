In the erratic vacuum world $Suck$ on a dirty square cleans it (and sometimes the other square too), while $Suck$ on a clean square may deposit dirt on it. Numbering the states as in the book (states 1 to 4 have dirt in the left square, and in the odd states the agent is on the left), the belief states reachable from $\{1, \ldots, 8\}$ are only three:

| Belief state | $Left$ | $Right$ | $Suck$ |
|---|---|---|---|
| $\{1, 2, 3, 4, 5, 6, 7, 8\}$ | $\{1, 3, 5, 7\}$ | $\{2, 4, 6, 8\}$ | $\{1, 2, 3, 4, 5, 6, 7, 8\}$ |
| $\{1, 3, 5, 7\}$ | $\{1, 3, 5, 7\}$ | $\{2, 4, 6, 8\}$ | $\{1, 3, 5, 7\}$ |
| $\{2, 4, 6, 8\}$ | $\{1, 3, 5, 7\}$ | $\{2, 4, 6, 8\}$ | $\{2, 4, 6, 8\}$ |

None of them is contained in the goal set $\{7, 8\}$, so the problem has no solution. The reason is that $Suck$ applied to a square that may be clean can also make it dirty. After $Suck$ in $\{1, 3, 5, 7\}$ the agent may be in state 7 (it cleaned a dirty square, or the square was clean and stayed so); however, it may also be in state 3 or 5 (it deposited dirt on a clean square, or did not clean the other one). Since a sensorless agent cannot tell which case occurred, no sequence of actions ever rules out the states with dirt, and therefore the belief state never shrinks to the goal states.
