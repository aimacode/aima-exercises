**a.** Icy weather makes a battery more likely to be flat and a starter motor more likely to fail (cold, thick oil, frozen parts), and a working starter motor is one more condition for the car to start. So $IcyWeather$ becomes a new root with children $Battery$ and $StarterMotor$, and $StarterMotor$ becomes a third parent of $Starts$:

```
     IcyWeather
      /       \
  Battery    StarterMotor
   /    \            \
Radio  Ignition  Gas  |
           \      |   /
             Starts
               |
             Moves
```

**b.** One reasonable set of CPTs (true means icy for $IcyWeather$ and "working" for the other variables):

$P(icy)=0.05$, $P(gas)=0.95$,

| $IcyWeather$ | $P(battery)$ | $P(starterMotor)$ |
|:-:|:-:|:-:|
| $t$ | 0.80 | 0.90 |
| $f$ | 0.95 | 0.98 |

| $Battery$ | $P(radio)$ | $P(ignition)$ |
|:-:|:-:|:-:|
| $t$ | 0.95 | 0.97 |
| $f$ | 0 | 0 |

| $Ignition$ | $Gas$ | $StarterMotor$ | $P(starts)$ |
|:-:|:-:|:-:|:-:|
| $t$ | $t$ | $t$ | 0.99 |
| $t$ | $t$ | $f$ | 0.10 |
| $t$ | $f$ | $t$ | 0 |
| $t$ | $f$ | $f$ | 0 |
| $f$ | $t$ | $t$ | 0 |
| $f$ | $t$ | $f$ | 0 |
| $f$ | $f$ | $t$ | 0 |
| $f$ | $f$ | $f$ | 0 |

| $Starts$ | $P(moves)$ |
|:-:|:-:|
| $t$ | 0.90 |
| $f$ | 0 |

(The 0.10 for a dead starter motor accounts for push-starting the car.)

**c.** A full joint distribution over 8 Boolean variables has $2^8=256$ entries, of which $2^8-1=255$ are independent, since they must sum to 1.

**d.** Each row of a Boolean CPT has one independent number, so a node with $k$ parents contributes $2^k$ numbers: $IcyWeather$ 1, $Gas$ 1, $Battery$ 2, $StarterMotor$ 2, $Radio$ 2, $Ignition$ 2, $Moves$ 2, $Starts$ 8, for a total of 20.

**e.** In a noisy-AND each parent $U_j$ is a condition that is normally necessary for the child $Y$. If $U_j$ is false the condition can still be met by some substitute with probability $q_j$ (e.g., push-starting instead of a starter motor), independently for each parent, and even when all the parents are true the child may fail with a leak probability $1-r$. Then

$$P(y \mid u_1,\ldots,u_k) = r \prod_{j:\,U_j = false} q_j,$$

which needs $k+1$ numbers instead of $2^k$. The table for $Starts$ above is a noisy-AND with $q_{Ignition}=q_{Gas}=0$, $q_{StarterMotor}=0.1/0.99$ and $r=0.99$.

The noisy-AND is the noisy-OR on negated variables: by De Morgan's law $\lnot Y$ is caused by any of the "causes" $\lnot U_j$, each of which fails to produce $\lnot Y$ (is inhibited) with probability $q_j$. Indeed, with $r=1$,

$$P(\lnot y \mid u_1,\ldots,u_k) = 1 - \prod_{j:\,\lnot U_j} q_j,$$

which is exactly the noisy-OR formula for $\lnot Y$ with parents $\lnot U_1,\ldots,\lnot U_k$ and inhibition probabilities $q_j$ (and $1-r$ plays the role of the leak node).
