**a.** When eliminating $V$ we generate a new factor $f_2$ as follows:

$$f_2(T, W, X) = \sum_v P(v) P(X\,|\, v) P(T\,|\, v) f_1(v, W).$$

This leaves us with the factors:

$$P(+y \,|\, W, X), P(Z \,|\, T), f_2(T, W, X).$$

When eliminating $W$ we generate a new factor $f_3$ as follows:

$$f_3(T, X,+y) = \sum_w P(+y \,|\, w, X) f_2(T, w, X).$$

This leaves us with the factors:

$$P(Z \,|\, T), f_3(T, X, +y).$$

When eliminating $T$ we generate a new factor $f_4$ as follows:

$$f_4(X, +y, Z) = \sum_{t} P(Z \,|\, t) f_3(t, X, +y).$$

This leaves us with the factor:

$$f_4(X, +y, Z).$$

When eliminating $X$ we generate a new factor $f_5$ as follows:

$$f_5(+y, Z) = \sum_{x} f_4(x, +y, Z).$$

This leaves us with the factor:

$$f_5(+y, Z)\ .$$

**b.** Simply renormalize $f_5$ to obtain $P(Z \,|\, +y)$. Concretely, $P(z \,|\, +y) = \frac{f_5(+y, z)}{\sum_{z'} f_5(+y, z')}$.

**c.** $f_2(T, W, X)$ is the largest factor generated. It has 3 variables, hence $2^3 = 8$ entries.

**d.** One possible ordering is $T$, $X$, $W$, $U$, $V$.
