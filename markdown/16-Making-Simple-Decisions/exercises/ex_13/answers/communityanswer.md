Let $M = \max(X_1,\ldots,X_k)$, which is at most $x$ if and only if every $X_i$ is at most $x$; hence, since the $X_i$ are independent and all have the cumulative distribution $F$,

$$P(M \le x) = P(X_1\le x, \ldots, X_k\le x) = \prod_{i=1}^k P(X_i \le x) = F(x)^k\ .$$

The density of $M$ is the derivative of its cumulative distribution, and $F'(x) = f(x)$ wherever $f$ is continuous; by the chain rule

$$\frac{d}{dx}F(x)^k = kF(x)^{k-1}f(x)\ ,$$

which is the claimed density. (At the points where $f$ is not continuous the derivative may not exist, but a density is only defined up to a set of measure zero, and hence $kf(x)F(x)^{k-1}$ is a density of $M$ everywhere.) As a check, integrating it over the real line gives $\left[F(x)^k\right]_{-\infty}^{+\infty} = 1 - 0 = 1$.
