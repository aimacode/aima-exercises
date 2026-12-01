Since XOR is not linearly separable, one hidden layer is needed. With hard-threshold units, whose output is 1 if the weighted sum of the inputs (bias included) is $\ge 0$ and 0 otherwise, two hidden units are enough, using $x_1 \oplus x_2 = (x_1 \vee x_2) \wedge \neg (x_1 \wedge x_2)$:

- hidden unit $h_1$ (OR): weights $1, 1$ on $x_1, x_2$ and bias $-0.5$, i.e., $h_1 = [x_1 + x_2 - 0.5 \ge 0]$;
- hidden unit $h_2$ (AND): weights $1, 1$ and bias $-1.5$, i.e., $h_2 = [x_1 + x_2 - 1.5 \ge 0]$;
- output unit: weight $1$ on $h_1$, $-2$ on $h_2$ and bias $-0.5$, i.e., $y = [h_1 - 2h_2 - 0.5 \ge 0]$, which is 1 when $h_1 = 1$ and $h_2 = 0$.

The four cases are

| $x_1$ | $x_2$ | $h_1$ | $h_2$ | $h_1 - 2h_2 - 0.5$ | $y$ |
|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | $-0.5$ | 0 |
| 0 | 1 | 1 | 0 | $0.5$ | 1 |
| 1 | 0 | 1 | 0 | $0.5$ | 1 |
| 1 | 1 | 1 | 1 | $-1.5$ | 0 |

With sigmoid units the same weights, multiplied by a large constant (say, 10), give outputs within a few percent of 0 and 1. Alternatively, a network with 2 inputs, a few sigmoid hidden units and a constant bias input learns XOR by back-propagation from the four examples.
