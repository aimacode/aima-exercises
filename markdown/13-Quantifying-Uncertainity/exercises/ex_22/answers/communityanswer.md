Let $fake$ be "the chosen coin is the fake one", with prior $P(fake) = 1/n$, and $h_k$ "the first $k$ flips are all heads", with $P(h_k \mid fake) = 1$ and $P(h_k \mid \lnot fake) = 2^{-k}$.

**a.** By Bayes' rule,

$$P(fake \mid h_1) = \frac{1 \cdot \frac{1}{n}}{1 \cdot \frac{1}{n} + \frac{1}{2} \cdot \frac{n-1}{n}} = \frac{2}{n+1}.$$

For instance, it is $2/3$ for $n = 2$ and $2/11 \approx 0.18$ for $n = 10$.

**b.** In the same way,

$$P(fake \mid h_k) = \frac{\frac{1}{n}}{\frac{1}{n} + 2^{-k} \frac{n-1}{n}} = \frac{2^k}{2^k + n - 1}.$$

For instance, with $n = 10$ it is about $0.47$ after 3 heads and $0.88$ after 6.

**c.** The procedure never errs on the fake coin, which always shows heads; it errs when it picks a normal coin and all $k$ flips are heads, so that

$$P(error) = P(\lnot fake \land h_k) = \frac{n-1}{n} \cdot 2^{-k}.$$

For instance, with $n = 10$ and $k = 6$ the probability of error is $0.9/64 \approx 0.014$.
