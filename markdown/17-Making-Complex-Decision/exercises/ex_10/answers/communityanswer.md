The value iteration below uses the transition model of the $4\times3$ world (0.8 in the intended direction, 0.1 at each right angle, bumping into the outer walls leaves the agent in place) and the $R(s)$ convention $U(s) = R(s) + \gamma\max_a\sum_{s'}P(s' \mid s,a)U(s')$. The code below is self-contained, so that every step of the computation can be seen; `GridMDP` and `value_iteration` of aima-python give the same policies and utilities.

```python
ACTIONS = {'^': (0, 1), 'v': (0, -1), '<': (-1, 0), '>': (1, 0)}
TURNS = {'^': '<>', 'v': '<>', '<': '^v', '>': '^v'}

def solve(r, gamma=0.99, eps=1e-8):
    states = [(x, y) for x in range(3) for y in range(3)]           # (0,0) is bottom left
    reward = {s: -1 for s in states}
    reward[(0, 2)], reward[(2, 2)] = r, 10
    terminal = (2, 2)
    def go(s, a):
        t = (s[0] + ACTIONS[a][0], s[1] + ACTIONS[a][1])
        return t if t in reward else s
    def T(s, a):
        return [(0.8, go(s, a))] + [(0.1, go(s, b)) for b in TURNS[a]]
    def q(s, a, U):
        return sum(p * U[t] for p, t in T(s, a))
    U = {s: 0.0 for s in states}
    while True:
        U1 = {s: reward[s] if s == terminal else reward[s] + gamma * max(q(s, a, U) for a in ACTIONS)
              for s in states}
        done = max(abs(U1[s] - U[s]) for s in states) < eps * (1 - gamma) / gamma
        U = U1
        if done:
            break
    pi = {s: '.' if s == terminal else max(ACTIONS, key=lambda a: q(s, a, U)) for s in states}
    return pi, U

for r in [-100, -3, 0, 3]:
    pi, U = solve(r)
    print('r =', r)
    for y in (2, 1, 0):
        print(' '.join(pi[(x, y)] for x in range(3)), '  ', ' '.join(f"{U[(x, y)]:8.2f}" for x in range(3)))
```

The resulting policies and utilities (top row first; the terminal square is marked ".") are

| $r$ | policy | utilities |
|:-:|:-:|:-:|
| $-100$ | `> > .`<br>`v > ^`<br>`> > ^` | $-103.16$, 8.46, 10<br>3.51, 7.11, 8.46<br>4.37, 5.79, 6.97 |
| $-3$ | `> > .`<br>`> > ^`<br>`> > ^` | 4.72, 8.46, 10<br>5.56, 7.11, 8.46<br>4.59, 5.79, 6.97 |
| $0$ | `> > .`<br>`^ ^ ^`<br>`^ ^ ^` | 8.21, 8.48, 10<br>6.90, 7.23, 8.48<br>5.61, 5.98, 7.00 |
| $+3$ | `^ < .`<br>`^ < v`<br>`^ < <` | 251.36, 246.45, 10<br>246.45, 242.14, 230.64<br>241.67, 237.93, 233.38 |

**a.** $r=-100$: the upper left square is a pit to be avoided at almost any cost. The agent heads right and up along the bottom and middle, and in the square just below the pit it moves $Down$, away from it, even though this lengthens the path: moving $Right$ would slip into the pit with probability 0.1. (If it starts in the pit, it leaves to the right.)

**b.** $r=-3$: the upper left square is only somewhat worse than the others, so it is no longer worth a detour to avoid it; the agent simply takes the shortest route, moving $Right$ and then $Up$ along the right column, which keeps it away from that square anyway.

**c.** $r=0$: the upper left square is better than the $-1$ squares, so everywhere outside the top row the agent goes $Up$, and from the left and middle columns it reaches the terminal along the top row, where the upper left square costs nothing: the policy now prefers paths through that square instead of avoiding it.

**d.** $r=+3$: with $\gamma=0.99$, staying for ever in the upper left square is worth about $3/(1-0.99)=300$, far more than the terminal reward of 10. So the agent does not want to finish at all: every policy arrow points towards the upper left square, where it moves $Up$ (into the wall; $Left$ is equally good), which keeps it there with probability 0.9; in the square below the terminal it moves $Down$, so that it can never slip into the terminal state by accident. The utilities are below 300 because the agent occasionally slips out of the corner.
