**a.** The Bayes net is $A\rightarrow B\rightarrow C\rightarrow D$.

**b.** $P(B= b) = \sum_{a= 1}^{100} P(b\,|\, a) P(a) = \frac{1}{100}\sum_{a= b}^{100} P(b\,|\, a) = \frac{1}{100}\sum_{a= b}^{100} \frac{1}{a}$. For the mathematically inclined, this summation has a closed-form solution, giving $\frac{1}{100}(\psi(101) - \psi(b))$ where $\psi$ is the digamma function.

**c.** Using Bayes' rule, $P(a\,|\, b) = \alpha P(b\,|\, a)P(a) = \alpha \frac{1}{100a}$ for $b\leq a\leq 100$ and 0 otherwise.

**d.** Only the first sample has $D= 5$. All other samples are rejected. In that sample, $A\gt 50$, so the estimated probability is 1.

**e.** The weights are 0.1, 0.0, 0.1, 0.2, 0.0. The total weight of samples with $A\gt 50$ is 0.2, out of a total weight for all samples of 0.4, so the estimate is 0.5.
