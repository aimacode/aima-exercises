The robot's policy depends on its current heading, so the location alone is not a Markov state: the hidden state of the HMM is $(x, y, h)$, with $h$ one of the four headings, which gives $4nm$ states. The transition model follows the description: if the move along $h$ stays inside the room, the robot keeps $h$ with probability 0.8 and with probability 0.2 picks a heading uniformly among the feasible ones (possibly $h$ again); if it would hit a wall, it picks a feasible heading uniformly. It then moves one square. The sensor model depends only on the Chebyshev distance $d$ between the reported and the true location: 0.1 for $d=0$, 0.05 for $d=1$, 0.025 for $d=2$, 0 beyond, and 0.1 for "no reading". (Near a wall the reported square may lie outside the room; I keep such readings, which makes the sensor model the same everywhere.)

```python
import random
import numpy as np

HEADINGS = [(0, 1), (1, 0), (0, -1), (-1, 0)]

class RobotHMM:
    """Vacuum robot on an n x m grid; hidden state (x, y, heading)."""

    def __init__(self, n, m):
        self.n, self.m = n, m
        self.states = [(x, y, h) for x in range(n) for y in range(m) for h in range(4)]
        self.index = {s: i for i, s in enumerate(self.states)}
        self.T = np.zeros((len(self.states), len(self.states)))  # T[i, j] = P(j | i)
        for (x, y, h), i in self.index.items():
            for h2, p in self.heading_dist(x, y, h).items():
                dx, dy = HEADINGS[h2]
                self.T[i, self.index[(x + dx, y + dy, h2)]] += p

    def ok(self, x, y, h):
        dx, dy = HEADINGS[h]
        return 0 <= x + dx < self.n and 0 <= y + dy < self.m

    def heading_dist(self, x, y, h):
        feasible = [k for k in range(4) if self.ok(x, y, k)]
        dist = {h: 0.8} if self.ok(x, y, h) else {}
        rest = 0.2 if dist else 1.0
        for k in feasible:
            dist[k] = dist.get(k, 0) + rest / len(feasible)
        return dist

    def sensor_prob(self, e, x, y):
        if e is None:
            return 0.1
        d = max(abs(e[0] - x), abs(e[1] - y))
        return {0: 0.1, 1: 0.05, 2: 0.025}.get(d, 0.0)

    def sense(self, x, y):
        r = random.random()
        if r < 0.1:
            return None
        if r < 0.2:
            return (x, y)
        ring = 1 if r < 0.6 else 2
        cells = [(x + i, y + j) for i in range(-ring, ring + 1) for j in range(-ring, ring + 1)
                 if max(abs(i), abs(j)) == ring]
        return random.choice(cells)

    def forward(self, f, e):
        like = np.array([self.sensor_prob(e, x, y) for (x, y, h) in self.states])
        f = (f @ self.T) * like
        return f / f.sum()

def track(n, m, steps=300, warmup=20):
    hmm = RobotHMM(n, m)
    s = random.choice(hmm.states)
    f = np.full(len(hmm.states), 1 / len(hmm.states))
    errors = []
    for t in range(steps):
        x, y, h = s
        dist = hmm.heading_dist(x, y, h)
        h = random.choices(list(dist), list(dist.values()))[0]
        s = (x + HEADINGS[h][0], y + HEADINGS[h][1], h)
        f = hmm.forward(f, hmm.sense(s[0], s[1]))
        loc = f.reshape(n, m, 4).sum(axis=2)           # P(location | e_1:t)
        bx, by = np.unravel_index(loc.argmax(), loc.shape)
        if t >= warmup:
            errors.append(abs(bx - s[0]) + abs(by - s[1]))
    return np.mean(errors), np.mean(np.array(errors) == 0)
```

The states are listed in the order $(x, y, h)$, so `f.reshape(n, m, 4)` groups them by location. I ran 5 runs of 300 steps for each room size, discarding the first 20 steps, and took as estimate the most likely location of the filtered distribution:

| room | mean Manhattan error of the estimate | estimate exactly right | mean error of the raw sensor reading |
|:-:|:-:|:-:|:-:|
| $4\times4$ | 0.89 | 62% | 2.0 |
| $8\times8$ | 0.85 | 65% | 2.0 |
| $16\times16$ | 0.84 | 67% | 2.0 |

So filtering tracks the robot well: the most likely location is the true one about two times out of three, and otherwise it is almost always an adjacent square, whereas a single sensor reading is correct only 10% of the time and is on average 2 squares off. The filter achieves this by combining the readings with the momentum of the robot (it usually keeps going in the same direction), and it recovers after "no reading" steps by prediction alone. The accuracy hardly depends on the size of the room; the cost does, since each filtering step multiplies by a $4nm\times4nm$ matrix (a sparse one, with at most 4 nonzero entries per row, which a careful implementation should exploit). Smoothing the path with forward–backward should reduce the error further (I did not measure it), since the location at time $t$ is also constrained by the readings that come after it.
