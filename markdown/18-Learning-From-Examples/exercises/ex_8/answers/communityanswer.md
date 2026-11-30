The algorithm chooses the attribute with the largest information gain, $Gain(A) = B\left(\frac{p}{p+n}\right) - Remainder(A)$, with $B(q) = -q\log_2 q - (1-q)\log_2(1-q)$.

**Root.** There are 2 positive (x4, x5) and 3 negative examples, so $B(2/5) = 0.971$.

- $A_1$: $A_1=1$ gives {x1, x2, x4, x5} with 2+/2−, $A_1=0$ gives {x3} with 0+/1−. $Remainder = \frac{4}{5}B(1/2) + \frac{1}{5}\cdot 0 = 0.800$, $Gain = 0.171$.
- $A_2$: $A_2=1$ gives {x3, x4, x5} with 2+/1−, $A_2=0$ gives {x1, x2} with 0+/2−. $Remainder = \frac{3}{5}B(2/3) = \frac{3}{5}\cdot 0.918 = 0.551$, $Gain = 0.420$.
- $A_3$: $A_3=1$ gives {x2, x4} with 1+/1−, $A_3=0$ gives {x1, x3, x5} with 1+/2−. $Remainder = \frac{2}{5}\cdot 1 + \frac{3}{5}\cdot 0.918 = 0.951$, $Gain = 0.020$.

$A_2$ is chosen. The branch $A_2=0$ contains only negative examples and becomes the leaf $y=0$.

**Node $A_2=1$**, examples {x3, x4, x5} with 2+/1−, $B(2/3) = 0.918$.

- $A_1$: $A_1=1$ gives {x4, x5}, both positive; $A_1=0$ gives {x3}, negative. $Remainder = 0$, $Gain = 0.918$.
- $A_3$: $A_3=1$ gives {x4}, positive; $A_3=0$ gives {x3, x5}, 1+/1−. $Remainder = \frac{2}{3}\cdot 1 = 0.667$, $Gain = 0.252$.

$A_1$ is chosen, and both of its branches are pure, so the algorithm stops.

**Resulting tree:**

```
A2 = 0: y = 0
A2 = 1:
    A1 = 0: y = 0
    A1 = 1: y = 1
```

That is, $y = A_1 \wedge A_2$; $A_3$ is never used.
