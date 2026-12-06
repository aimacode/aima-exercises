**a.** Let $A(s)$ and $B(s)$ be the moves available to each player and $P(s' \mid s,a)$ the transition model (deterministic in a game like that of part (c)). For a terminal state $U_A(s)=U_B(s)=R(s)$; otherwise

$$U_A(s) = R(s) + \max_{a\in A(s)} \sum_{s'} P(s' \mid s,a)\, U_B(s'),$$

$$U_B(s) = R(s) + \min_{b\in B(s)} \sum_{s'} P(s' \mid s,b)\, U_A(s'),$$

since after $A$ moves it is $B$'s turn, and vice versa, and $B$ minimizes $A$'s reward. (A discount factor $\gamma$ can multiply the sums if the game may go on for ever.)

**b.** Start with $U_A=U_B=0$ on the nonterminal states and $U_A=U_B=R(s)$ on the terminal ones, and at each iteration compute new $U_A$ from the old $U_B$ and new $U_B$ from the old $U_A$, using the two equations above (or alternate the two updates, using the latest values, as in Gauss–Seidel). After iteration $k$ the values are the minimax values of the game truncated to $k$ moves. Since the game is deterministic with rewards only at the end, the values are integers and stop changing after finitely many iterations, so the natural termination criterion is that no value changes in a whole iteration. In the general (stochastic or discounted) case, stop when the largest change $\max_s \max(|U_A'(s)-U_A(s)|, |U_B'(s)-U_B(s)|)$ falls below $\epsilon(1-\gamma)/\gamma$, as in one-player value iteration; the update is still a contraction with factor $\gamma$, because max and min are both non-expansive.

**c.** The states are the pairs $(s_A, s_B)$ with $s_A \ne s_B$, $s_A, s_B \in \{1,2,3,4\}$; $R(s)=+1$ if $s_A=4$, $R(s)=-1$ if $s_B=1$ and 0 otherwise. Arranged with $s_A$ as the column and $s_B$ as the row, with $R(s)$ in each square (– marks the impossible $s_A=s_B$, and terminal states are in brackets):

| | $s_A=1$ | $s_A=2$ | $s_A=3$ | $s_A=4$ |
|:-:|:-:|:-:|:-:|:-:|
| $s_B=1$ | – | [−1] | [−1] | [+1/−1] |
| $s_B=2$ | 0 | – | 0 | [+1] |
| $s_B=3$ | 0 | 0 | – | [+1] |
| $s_B=4$ | 0 (start) | 0 | 0 | – |

($(4,1)$ cannot be reached, since the game ends as soon as one player arrives.) The moves of $A$ (solid lines in the drawing) change $s_A$, i.e., go horizontally; the moves of $B$ (dashed lines) change $s_B$, i.e., go vertically:

| state | moves of $A$ (solid) | moves of $B$ (dashed) |
|:-:|:-:|:-:|
| (1,4) | (2,4) | (1,3) |
| (2,4) | (3,4), (1,4) | (2,3) |
| (3,4) | (2,4) | (3,2) (jump) |
| (1,3) | (2,3) | (1,4), (1,2) |
| (2,3) | (4,3) (jump), (1,3) | (2,4), (2,1) |
| (1,2) | (3,2) (jump) | (1,3) |
| (3,2) | (4,2), (1,2) (jump) | (3,4), (3,1) |

**d.** Running the updates of (b) (values listed as $U_A / U_B$):

| state | iteration 1 | iteration 2 | iteration 3 |
|:-:|:-:|:-:|:-:|
| (1,4) | 0 / 0 | 0 / 0 | +1 / −1 |
| (2,4) | 0 / 0 | 0 / +1 | +1 / +1 |
| (3,4) | 0 / 0 | 0 / +1 | +1 / +1 |
| (1,3) | 0 / 0 | −1 / 0 | −1 / −1 |
| (2,3) | +1 / −1 | +1 / −1 | +1 / −1 |
| (1,2) | 0 / 0 | −1 / 0 | −1 / −1 |
| (3,2) | +1 / −1 | +1 / −1 | +1 / −1 |

The fourth iteration changes nothing, so the values are final. In particular $U_A(1,4)=+1$: $A$, moving first, wins. Reading off the policy from the final values:
- $A$: (1,4)→(2,4); (2,4)→(3,4); (3,4)→(2,4); (1,3)→(2,3); (2,3)→(4,3); (1,2)→(3,2); (3,2)→(4,2). From the start, $A$ moves to 2; $B$'s only move is to 3; $A$ jumps over $B$ to 4 and wins.
- $B$: (1,4)→(1,3); (2,4)→(2,3) (forced, and losing); (3,4)→(3,2) (forced, and winning for $A$); (1,3)→(1,2); (2,3)→(2,1); (1,2)→(1,3); (3,2)→(3,1). In states where $B$'s value is $+1$ all its moves lose, so its choice there is arbitrary.

Value iteration handles the loops of the game tree (e.g., (1,4)→(1,3)→(1,4)) without special treatment, which is the advantage of working on the state space rather than on the tree.

```python
N = 4
states = [(a, b) for a in range(1, N + 1) for b in range(1, N + 1) if a != b]
terminal = lambda s: s[0] == N or s[1] == 1
R = lambda s: 1 if s[0] == N else -1 if s[1] == 1 else 0

def moves(pos, other):
    out = []
    for d in (1, -1):
        t = pos + d if pos + d != other else pos + 2 * d   # jump over the opponent
        if 1 <= t <= N and t != other:
            out.append(t)
    return out

UA = {s: R(s) if terminal(s) else 0 for s in states}
UB = dict(UA)
while True:
    newA = {s: R(s) if terminal(s) else max(UB[(t, s[1])] for t in moves(s[0], s[1])) for s in states}
    newB = {s: R(s) if terminal(s) else min(UA[(s[0], t)] for t in moves(s[1], s[0])) for s in states}
    if newA == UA and newB == UB:
        break
    UA, UB = newA, newB
print(UA[(1, N)])   # +1: A wins
```
