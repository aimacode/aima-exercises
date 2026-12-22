1.  See the figure below.

    ![A decision network for the book-buying problem.](https://aimacode.github.io/aima-exercises/figures/book-id.svg)

2.  For each of $B=b$ and $B=\neg b$, we compute $P(p|B)$ and thus $P(\neg p|B)$ by marginalizing out $M$, then use this to compute the expected utility.

    $$\begin{aligned} P(p|b) &= \sum_m P(p|b,m) P(m|b) \\ &= 0.9 \times 0.9 + 0.5 \times 0.1 \\ &= 0.86 \\ P(p|\neg b) &= \sum_m P(p|\neg b,m) P(m|\neg b) \\ &= 0.8 \times 0.7 + 0.3 \times 0.3 \\ &= 0.65 \end{aligned}$$

    The expected utilities are thus:

    $$\begin{aligned} EU[b] &= \sum_p P(p|b) U(p,b) \\ &= 0.86 (2000-100) + 0.14 (-100) \\ &= 1620 \\ EU[\neg b] &= \sum_p P(p|\neg b) U(p,\neg b) \\ &= 0.65 \times 2000 + 0.35 \times 0 \\ &= 1300 \end{aligned}$$

3.  Buy the book, Sam.
