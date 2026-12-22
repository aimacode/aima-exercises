To answer this question, consider all possibilities for the initial samples before and after resampling. This can be done because there are only finitely many states. The result for $N=\infty$ is simply the posterior, calculated using Bayes rule. The figure below shows a program that does this enumeration.

<figure>
  <img src="https://aimacode.github.io/aima-exercises/figures/code1.svg" alt="code1" style="max-width:100%">
  <img src="https://aimacode.github.io/aima-exercises/figures/code2.svg" alt="code2" style="max-width:100%">
  <figcaption><center><b>Code to calculate the answer to this exercise.</b></center></figcaption>
</figure>

**a.** The program (correctly) calculates the following distributions of the new sample over the four states, as a function of the number of samples $N$. Note that for $N=1$, the measurement is ignored entirely! The correct posterior for $N=\infty$ is calculated using Bayes rule.

| $N$ | $P(\text{sample at } x_1)$ | $P(\text{sample at } x_2)$ | $P(\text{sample at } x_3)$ | $P(\text{sample at } x_4)$ |
|---|---|---|---|---|
| 1 | 0.25 | 0.25 | 0.25 | 0.25 |
| 2 | 0.368056 | 0.304167 | 0.163889 | 0.163889 |
| 3 | 0.430182 | 0.314463 | 0.127677 | 0.127677 |
| 4 | 0.466106 | 0.314147 | 0.109874 | 0.109874 |
| 5 | 0.488602 | 0.311471 | 0.0999636 | 0.0999636 |
| 6 | 0.503652 | 0.308591 | 0.0938788 | 0.0938788 |
| 7 | 0.514279 | 0.306032 | 0.0898447 | 0.0898447 |
| 8 | 0.522118 | 0.303872 | 0.0870047 | 0.0870047 |
| 9 | 0.528112 | 0.30207 | 0.0849091 | 0.0849091 |
| 10 | 0.532829 | 0.300562 | 0.0833042 | 0.0833042 |
| $\infty$ | 0.571429 | 0.285714 | 0.0714286 | 0.0714286 |

The result for $N=1$ is trivial, since the re-weighting ignores the measurement probability entirely. Therefore, the probability of generating a sample in any of the locations in $X$ is given by the initial distribution, which is uniform.

For $N=2$, the result is easily checked by considering all $4^2=16$ ways in which the initial samples can be generated:

| number | first sample | second sample | probability of sample set | $P(z \mid \text{first})$ | $P(z \mid \text{second})$ | weight of first | weight of second | resample at $x_1$ | at $x_2$ | at $x_3$ | at $x_4$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | $x_1$ | $x_1$ | $\frac{1}{16}$ | $\frac{4}{5}$ | $\frac{4}{5}$ | $\frac{1}{2}$ | $\frac{1}{2}$ | $\frac{1}{16}$ | 0 | 0 | 0 |
| 2 | $x_1$ | $x_2$ | $\frac{1}{16}$ | $\frac{4}{5}$ | $\frac{2}{5}$ | $\frac{2}{3}$ | $\frac{1}{3}$ | $\frac{1}{24}$ | $\frac{1}{48}$ | 0 | 0 |
| 3 | $x_1$ | $x_3$ | $\frac{1}{16}$ | $\frac{4}{5}$ | $\frac{1}{10}$ | $\frac{8}{9}$ | $\frac{1}{9}$ | $\frac{1}{18}$ | 0 | $\frac{1}{144}$ | 0 |
| 4 | $x_1$ | $x_4$ | $\frac{1}{16}$ | $\frac{4}{5}$ | $\frac{1}{10}$ | $\frac{8}{9}$ | $\frac{1}{9}$ | $\frac{1}{18}$ | 0 | 0 | $\frac{1}{144}$ |
| 5 | $x_2$ | $x_1$ | $\frac{1}{16}$ | $\frac{2}{5}$ | $\frac{4}{5}$ | $\frac{1}{3}$ | $\frac{2}{3}$ | $\frac{1}{24}$ | $\frac{1}{48}$ | 0 | 0 |
| 6 | $x_2$ | $x_2$ | $\frac{1}{16}$ | $\frac{2}{5}$ | $\frac{2}{5}$ | $\frac{1}{2}$ | $\frac{1}{2}$ | 0 | $\frac{1}{16}$ | 0 | 0 |
| 7 | $x_2$ | $x_3$ | $\frac{1}{16}$ | $\frac{2}{5}$ | $\frac{1}{10}$ | $\frac{4}{5}$ | $\frac{1}{5}$ | 0 | $\frac{1}{20}$ | $\frac{1}{80}$ | 0 |
| 8 | $x_2$ | $x_4$ | $\frac{1}{16}$ | $\frac{2}{5}$ | $\frac{1}{10}$ | $\frac{4}{5}$ | $\frac{1}{5}$ | 0 | $\frac{1}{20}$ | 0 | $\frac{1}{80}$ |
| 9 | $x_3$ | $x_1$ | $\frac{1}{16}$ | $\frac{1}{10}$ | $\frac{4}{5}$ | $\frac{1}{9}$ | $\frac{8}{9}$ | $\frac{1}{18}$ | 0 | $\frac{1}{144}$ | 0 |
| 10 | $x_3$ | $x_2$ | $\frac{1}{16}$ | $\frac{1}{10}$ | $\frac{2}{5}$ | $\frac{1}{5}$ | $\frac{4}{5}$ | 0 | $\frac{1}{20}$ | $\frac{1}{80}$ | 0 |
| 11 | $x_3$ | $x_3$ | $\frac{1}{16}$ | $\frac{1}{10}$ | $\frac{1}{10}$ | $\frac{1}{2}$ | $\frac{1}{2}$ | 0 | 0 | $\frac{1}{16}$ | 0 |
| 12 | $x_3$ | $x_4$ | $\frac{1}{16}$ | $\frac{1}{10}$ | $\frac{1}{10}$ | $\frac{1}{2}$ | $\frac{1}{2}$ | 0 | 0 | $\frac{1}{32}$ | $\frac{1}{32}$ |
| 13 | $x_4$ | $x_1$ | $\frac{1}{16}$ | $\frac{1}{10}$ | $\frac{4}{5}$ | $\frac{1}{9}$ | $\frac{8}{9}$ | $\frac{1}{18}$ | 0 | 0 | $\frac{1}{144}$ |
| 14 | $x_4$ | $x_2$ | $\frac{1}{16}$ | $\frac{1}{10}$ | $\frac{2}{5}$ | $\frac{1}{5}$ | $\frac{4}{5}$ | 0 | $\frac{1}{20}$ | 0 | $\frac{1}{80}$ |
| 15 | $x_4$ | $x_3$ | $\frac{1}{16}$ | $\frac{1}{10}$ | $\frac{1}{10}$ | $\frac{1}{2}$ | $\frac{1}{2}$ | 0 | 0 | $\frac{1}{32}$ | $\frac{1}{32}$ |
| 16 | $x_4$ | $x_4$ | $\frac{1}{16}$ | $\frac{1}{10}$ | $\frac{1}{10}$ | $\frac{1}{2}$ | $\frac{1}{2}$ | 0 | 0 | 0 | $\frac{1}{16}$ |
| | | | | | | | sum | $\frac{53}{144}$ | $\frac{73}{240}$ | $\frac{59}{360}$ | $\frac{59}{360}$ |

A quick check should convince you that these numbers are the same as above. Placing them into the definition of the KL divergence with the correct posterior distribution gives us $0.129343$.

For $N=\infty$ we know that the sampler is unbiased. Hence, the probability of generating a sample is the same as the posterior distribution calculated by Bayes filters. Those are given above as well.

**b.** Plugging the posterior for $N=\infty$ into the definition of the KL divergence (with natural logarithms) gives us:

| $N$ | $\mathit{KL}(\hat{p},p)$ |
|---|---|
| 1 | 0.386329 |
| 2 | 0.129343 |
| 3 | 0.056319 |
| 4 | 0.029475 |
| 5 | 0.0175705 |
| 6 | 0.0114957 |
| 7 | 0.00804982 |
| 8 | 0.00593024 |
| 9 | 0.00454205 |
| 10 | 0.00358663 |
| $\infty$ | 0 |

**c.** Here are two possible modifications. First, if the initial robot location is known with absolute certainty, the sampler above will always be unbiased. Second, if the sensor measurement $z$ is equally likely for all states, that is, $P(z\mid x_1)=P(z\mid x_2)=P(z\mid x_3)=P(z\mid x_4)$, it will also be unbiased. An *invalid* answer pertains to the algorithm (instead of the problem formulation). For example, replacing particle filters by the exact discrete Bayes filter remedies the problem but is not a legitimate answer to this question. Neither is the use of infinitely many particles.
