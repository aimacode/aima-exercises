The important point here is that although there are often many possible routes by which answers can be calculated in such problems, it is usually better to stick to systematic "standard" routes such as Bayes' Rule plus normalization. Chapter 13 describes general-purpose, systematic algorithms that make heavy use of normalization. We could guess that $P(S|\lnot M) \approx 0.01$, or we could calculate it from the information already given (although the idea here is to assume that $P(S)$ is *not* known):

$$P(S|\lnot M) = \frac{P(\lnot M|S)P(S)}{P(\lnot M)} = \frac{(1-P(M|S))P(S)}{1-P(M)} = \frac{0.9986 \times 0.01}{0.99998} = 0.0099862$$

Normalization proceeds as follows:

$$\begin{array}{lll} P(M|S) \propto P(S|M)P(M) = 0.7/50,000 = 0.000014 \\ P(\lnot M|S) \propto P(S|\lnot M)P(\lnot M) = 0.0099862 \times 0.99998 = 0.009986 \\ P(M|S) = \frac{0.000014}{0.000014 + 0.009986} = 0.0014 \\ P(\lnot M|S) = \frac{0.009986}{0.000014 + 0.009986} = 0.9986 \\ \end{array}$$
