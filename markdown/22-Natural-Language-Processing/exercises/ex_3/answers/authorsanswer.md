Using a corpus of 123,612 words extracted from Wikipedia with unique words removed, we selected $\alpha$ to optimize two different measures:

1.  Least-squares: $\sum_{I=1}^N (\log(\alpha/I) - \log f_I)^2$

2.  Weighted least-squares: $\sum_{I=1}^N (1/I) (\log(\alpha/I) - \log f_I)^2$

The former measure is the obvious fit of a line to the curve in the log-log domain, resulting in $\alpha=0.0162$, illustrated in the first figure below. This line is distorted to handle the numerous large values of $I$ which don't fit the law. The latter measure assigns lower weight to large values of $I$ to correct for this, resulting in $\alpha=0.0600$, illustrated in the second figure. (Here $f_I$ is the relative frequency, and the logarithms are natural.)

<figure id="zipf-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/zipf-least-squares.svg" alt="zipf-figure" style="max-width:100%">
  <figcaption><center><b>Data and least squares fit of $\alpha$.</b></center></figcaption>
</figure>

<figure id="zipf-w-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/zipf-weighted-least-squares.svg" alt="zipf-w-figure" style="max-width:100%">
  <figcaption><center><b>Data and weighted least squares fit of $\alpha$.</b></center></figcaption>
</figure>
