The belief state is updated by the filtering equation

$$b'(s') = \alpha\, P(e \mid s') \sum_s P(s' \mid s, a)\, b(s) ,$$

with the transition model of the $4\times3$ world (0.8 in the intended direction, 0.1 at each right angle, bumping into walls and into the obstacle at (2,2)), the terminal states taken as absorbing, and the sensor that counts the adjacent walls (the obstacle included) and is wrong with probability 0.1. Only the squares with 1 adjacent wall are (3,1), (3,2), (3,3) and (4,2) (the last one, although terminal, has only the right wall), and for them $P(1 \text{ wall} \mid s') = 0.9$; the other squares have 2 walls and give 0.1.

**b$_1$.** The prediction step with $Left$ from the uniform $b_0$ gives, in units of $1/90$, the values 18 for (1,1) and (1,3), 10 for (1,2), (2,1), (2,3), (3,1) and (3,2), 2 for (3,3), 1 for (4,1) and (4,2), and 0 for (4,3) (e.g., (1,1) receives $0.9 + 0.8 + 0.1$ from (1,1), (2,1) and (1,2), while (3,3) receives only the two upward slips from (3,3) and (3,2)). Multiplying by the sensor model gives, in units of $1/900$, the weights 18, 10, 18, 10, 10, 90, 90, 18, 1, 9, 0, whose sum is 274, and therefore $P(e_1) = 274/900 = 137/450 \approx 0.3044$, and the resulting belief state is

| square | (1,1) | (1,2) | (1,3) | (2,1) | (2,3) | (3,1) | (3,2) | (3,3) | (4,1) | (4,2) | (4,3) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $b_1$ | $9/137$ | $5/137$ | $9/137$ | $5/137$ | $5/137$ | $45/137$ | $45/137$ | $9/137$ | $1/274$ | $9/274$ | 0 |
| $\approx$ | 0.0657 | 0.0365 | 0.0657 | 0.0365 | 0.0365 | 0.3285 | 0.3285 | 0.0657 | 0.0036 | 0.0328 | 0 |

**b$_2$.** Repeating the two steps from $b_1$, the observation has probability $623/1370 \approx 0.4547$, and the belief state becomes

| square | (1,1) | (1,2) | (1,3) | (2,1) | (2,3) | (3,1) | (3,2) | (3,3) | (4,1) | (4,2) | (4,3) |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| $b_2$ | $9/445$ | $29/3115$ | $9/445$ | $37/623$ | $41/3115$ | $423/3115$ | $1863/3115$ | $243/3115$ | $1/12460$ | $117/1780$ | 0 |
| $\approx$ | 0.0202 | 0.0093 | 0.0202 | 0.0594 | 0.0132 | 0.1358 | 0.5981 | 0.0780 | 0.0001 | 0.0657 | 0 |

Two observations of 1 wall thus move most of the belief to the third column, and in particular to (3,2), where $Left$ bumps into the obstacle and the agent stays with probability 0.8. Finally, the mass in (4,2) is the probability that the agent has already slipped from (4,1) into the terminal state (assuming, as a modeling choice, that the sensor still reports after the end of the game; dropping the terminal states from the belief would only change the normalization slightly).
