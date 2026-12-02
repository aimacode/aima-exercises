In the table the 14 columns are the examples and the rows $I_1,\ldots,I_6$ are the six inputs, written $x_1,\ldots,x_6$ below, with $T$ the target. Read column by column, the data are:

| Example | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | $x_6$ | $T$ |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 |
| 2 | 1 | 0 | 1 | 1 | 0 | 0 | 1 |
| 3 | 1 | 0 | 1 | 0 | 1 | 0 | 1 |
| 4 | 1 | 1 | 0 | 0 | 1 | 1 | 1 |
| 5 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
| 6 | 1 | 0 | 0 | 0 | 1 | 1 | 1 |
| 7 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| 8 | 0 | 1 | 1 | 1 | 0 | 1 | 1 |
| 9 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 10 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| 11 | 0 | 1 | 0 | 1 | 0 | 1 | 0 |
| 12 | 0 | 0 | 0 | 1 | 0 | 1 | 0 |
| 13 | 0 | 1 | 1 | 0 | 1 | 1 | 0 |
| 14 | 0 | 1 | 1 | 1 | 0 | 0 | 0 |

**a.** I use a threshold unit $h_\mathbf{w}(\mathbf{x}) = 1$ if $w_0 + \sum_i w_i x_i > 0$ and $0$ otherwise, all weights initially $0$, learning rate $\alpha = 1$, and the rule $w_i \leftarrow w_i + \alpha\,(y - h_\mathbf{w}(\mathbf{x}))\,x_i$ (with $x_0 = 1$), presenting the examples in the order of the table and repeating until an epoch makes no error. The rule converges after 4 epochs (the fourth one error-free) to

$$w_0 = 0,\ w_1 = 2,\ w_2 = 0,\ w_3 = 1,\ w_4 = -1,\ w_5 = -2,\ w_6 = 1\ ,$$

i.e., $T = 1$ iff $2x_1 + x_3 - x_4 - 2x_5 + x_6 > 0$, which classifies all 14 examples correctly. From zero initial weights the learning rate only scales the weights (each update adds $\pm\alpha\,\mathbf{x}$, and the sign of $\mathbf{w}\cdot\mathbf{x}$ does not change when $\mathbf{w}$ is multiplied by $\alpha$), so that $\alpha = 0.1$ also takes 4 epochs and gives one tenth of these weights, $(0, 0.2, 0, 0.1, -0.1, -0.2, 0.1)$. In floating-point arithmetic, however, the code below takes 10 epochs with $\alpha = 0.1$, because in the fourth epoch rounding leaves $\mathbf{w}\cdot\mathbf{x}$ at about $3 \cdot 10^{-17}$ for an example where it should be 0. Other initial weights or orders give different (but also consistent) weights.

```python
def perceptron(examples, alpha=1.0):
    w = [0.0] * 7
    while True:
        errors = 0
        for x, y in examples:
            x = [1] + x
            h = 1 if sum(wi * xi for wi, xi in zip(w, x)) > 0 else 0
            if h != y:
                errors += 1
                w = [wi + alpha * (y - h) * xi for wi, xi in zip(w, x)]
        if errors == 0:
            return w
```

**b.** With the information-gain criterion (7 positive and 7 negative examples, so $B(1/2) = 1$ at the root):

- root: the gains are $x_1$: 0.408, $x_3$: 0.061, and 0.015 for each of $x_2, x_4, x_5, x_6$; split on $x_1$;
- $x_1 = 1$ (examples 1 to 7, 6+/1−): gains $x_3$: 0.198, $x_5$: 0.128, others 0.076; split on $x_3$. The branch $x_3 = 1$ (1, 2, 3, 5) is all positive; for $x_3 = 0$ (4, 6, 7) $x_6$ has gain 0.918 and separates them;
- $x_1 = 0$ (examples 8 to 14, 1+/6−): $x_3$ and $x_5$ tie at 0.128; taking the first, $x_3$, the branch $x_3 = 0$ (10, 11, 12) is all negative; for $x_3 = 1$ (8, 9, 13, 14) $x_4$ and $x_5$ tie at 0.311, and taking $x_4$, $x_4 = 0$ (9, 13) is negative while $x_4 = 1$ (8, 14) is split by $x_6$.

```
x1 = 1:
    x3 = 1: T = 1
    x3 = 0:
        x6 = 1: T = 1
        x6 = 0: T = 0
x1 = 0:
    x3 = 0: T = 0
    x3 = 1:
        x4 = 0: T = 0
        x4 = 1:
            x6 = 1: T = 1
            x6 = 0: T = 0
```

**c.** Both methods produce a hypothesis consistent with all 14 examples. The data are linearly separable, and the perceptron finds a compact hypothesis (6 weights and a threshold) in a few epochs, in which $x_1$ and $x_5$ weigh most and $x_2$ plays no role. The tree needs 6 tests and 7 leaves to describe the same data, and the subtree under $x_1 = 0$ is built from groups of 2 or 3 examples, so it is mostly fitting individual cases; its shape also depends on how ties are broken. A threshold-like function of several inputs is natural for a perceptron but awkward for a decision tree, which has to approximate it by many axis-parallel tests. With only 14 examples, however, neither result says much about generalization: one would have to compare the two on held-out data (or by cross-validation) to tell which is better.
