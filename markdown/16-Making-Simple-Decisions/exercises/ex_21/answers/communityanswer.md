**1.** The network has the decision node $B$, the chance nodes $M$ and $P$ and the utility node $U$, with arcs
- $B\to M$, since buying the book makes mastery more likely;
- $B\to P$ and $M\to P$, since passing depends on mastery and, the final being open-book, on having the book;
- $B\to U$ (the price of the book) and $P\to U$ (the value of passing).

**2.** First the probability of passing in each case, summing out $M$:
$$P(p|b) = P(p|b,m)P(m|b) + P(p|b,\lnot m)P(\lnot m|b) = 0.9\times 0.9 + 0.5\times 0.1 = 0.86\ ,$$
$$P(p|\lnot b) = P(p|\lnot b,m)P(m|\lnot b) + P(p|\lnot b,\lnot m)P(\lnot m|\lnot b) = 0.8\times 0.7 + 0.3\times 0.3 = 0.65\ .$$
With the additive utility,
$$EU(b) = -100 + 2000\times 0.86 = 1620\ ,\qquad EU(\lnot b) = 2000\times 0.65 = 1300\ .$$

**3.** Sam should buy the book: it raises the probability of passing by 0.21, that is, $0.21\times 2000 = 420$ dollars in expectation, more than its price of 100 dollars.
