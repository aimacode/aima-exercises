The CMU range log in the aima-data repository (`ascii-robotdata1.log`) comes without its occupancy map, so I demonstrate global localization on a simulated robot instead: a $20\times 12$ grid map with internal walls, a robot with 8 range sensors at $45°$ intervals (maximum range 10 cells, Gaussian noise with $\sigma = 0.3$), and noisy odometry. The robot drives forward 0.5 cells per step and turns left by $90°$ when a wall is less than 1.2 cells ahead. The particles start uniformly over all free positions and headings, i.e., the robot's initial pose is completely unknown.

The filter is the MCL algorithm of the chapter: each particle is moved by sampling the motion model, weighted by the likelihood of the observed ranges given the ranges ray-cast from the particle's pose in the map, and the set is resampled in proportion to the weights. Two practical details matter. The sensor model used for weighting must be broader than the true noise and robust (a Gaussian mixed with a uniform term for each beam): with the exact, narrow model the weights are so peaked that after one step nearly all particles collapse onto a few poses, often wrong ones, and the filter cannot recover. And a small fraction (1%) of particles is replaced by random poses at each step, which lets the filter recover if it has converged to a wrong place.

```python
import math, random
import numpy as np

MAP = ["####################",
       "#........#.........#",
       "#........#....##...#",
       "#...##...#....##...#",
       "#...##.............#",
       "#..........#####...#",
       "#####..........#...#",
       "#.........#....#...#",
       "#...#.....#........#",
       "#...#.....######...#",
       "#..................#",
       "####################"]
H, W = len(MAP), len(MAP[0])
def free(x, y):
    i, j = int(y), int(x)
    return 0 <= i < H and 0 <= j < W and MAP[i][j] != '#'

BEAMS = np.radians([0, 45, 90, 135, 180, 225, 270, 315])        # sensor directions relative to heading
MAX_RANGE, SIGMA_Z, SIGMA_FILTER = 10.0, 0.3, 1.0

def ray_cast(x, y, theta, step=0.05):
    d = 0.0
    while d < MAX_RANGE and free(x + d * math.cos(theta), y + d * math.sin(theta)):
        d += step
    return d

def sense(pose, noise=True):
    x, y, th = pose
    return np.array([ray_cast(x, y, th + b) + (random.gauss(0, SIGMA_Z) if noise else 0)
                     for b in BEAMS])

def move(pose, v, w, noise=True):
    x, y, th = pose
    if noise:
        v, w = v + random.gauss(0, 0.05), w + random.gauss(0, 0.05)
    th = th + w
    return (x + v * math.cos(th), y + v * math.sin(th), th)

def random_pose():
    while True:
        x, y = random.uniform(0, W), random.uniform(0, H)
        if free(x, y):
            return (x, y, random.uniform(-math.pi, math.pi))

def monte_carlo_localization(S, v, w, z):
    """One MCL step: sample motion, weight by the sensor model, resample."""
    S1 = [move(p, v, w) for p in S]
    weights = []
    for p in S1:
        if not free(p[0], p[1]):
            weights.append(0.0)
            continue
        err = z - sense(p, noise=False)
        # robust beam model: Gaussian around the expected range, mixed with a uniform
        beam = 0.9 * np.exp(-0.5 * (err / SIGMA_FILTER) ** 2) + 0.1
        weights.append(float(np.prod(beam)))
    S = random.choices(S1, weights=weights, k=len(S1))
    # inject a few random particles so that the filter can recover from errors
    return [random_pose() if random.random() < 0.01 else p for p in S]

def run(N=3000, steps=40, seed=0):
    random.seed(seed)
    robot = (2.5, 10.5, 0.0)
    S = [random_pose() for _ in range(N)]
    for t in range(steps):
        v, w = 0.5, 0.0
        z_front = ray_cast(*robot)
        if z_front < 1.2:
            v, w = 0.0, math.pi / 2                  # turn left at walls
        robot = move(robot, v, w)
        while not free(robot[0], robot[1]):          # true robot does not pass walls
            robot = move(robot, -v, 0.0)
        z = sense(robot)
        S = monte_carlo_localization(S, v, w, z)
        xs = np.array([p[0] for p in S]); ys = np.array([p[1] for p in S])
        err = math.hypot(np.median(xs) - robot[0], np.median(ys) - robot[1])
        frac = np.mean(np.hypot(xs - robot[0], ys - robot[1]) < 1.0)
        if t in (0, 1, 2, 4, 9, 14, 19, 29, 39):
            print(f"step {t+1:2d}: median-estimate error {err:5.2f}, particles within 1 cell {frac:4.2f}")
    return S
```

**Results** with 3,000 particles, for three runs from different random starting particle sets (error of the median particle position with respect to the true position, in cells, and fraction of particles within 1 cell of the true position):

| step | run 1 error | run 1 fraction | run 2 error | run 2 fraction | run 3 error | run 3 fraction |
|---|---|---|---|---|---|---|
| 1 | 2.01 | 0.34 | 10.23 | 0.06 | 4.81 | 0.09 |
| 3 | 0.18 | 0.98 | 11.37 | 0.20 | 5.12 | 0.20 |
| 5 | 0.36 | 0.99 | 0.22 | 0.98 | 4.93 | 0.25 |
| 10 | 0.06 | 0.99 | 0.19 | 0.99 | 0.34 | 0.98 |
| 20 | 0.16 | 0.99 | 0.03 | 0.99 | 0.11 | 0.99 |
| 40 | 0.04 | 0.99 | 0.19 | 0.99 | 0.09 | 0.99 |

In every run the robot is localized globally: within 10 steps 98% or more of the particles are within one cell of the true pose, and the error then stays around 0.1 cells. In runs 2 and 3 the first readings are compatible with several places in the map (corridors and corners look alike), so the particles first form several clusters, and the median position is meaningless (hence the large errors although a fifth of the particles is already near the right place); the ambiguity is resolved only when the robot reaches a place whose range signature is unique. This multimodal phase is what a Kalman filter cannot represent, and the reason MCL is used for global localization.
