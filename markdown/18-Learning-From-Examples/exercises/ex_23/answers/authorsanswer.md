The ensemble makes an error if more than half the hypotheses are wrong. So, for example when ${ K}= 5$, that would be when 3, 4, or 5 hypotheses are wrong. There is only 1 way for all 5 to be wrong, but there are 5 ways for 4 to be wrong, and $5 \choose 3 = 10$ ways for 3 to be wrong. So the overall error rate for the ensemble is:

$$\sum_{i=\left\lceil K/2\right\rceil}^{ K} { K \choose i} \epsilon^i (1 - \epsilon)^{ K - i}$$

Running a program to compute these values gives us:

```
K =  5, e = 0.1, err = 0.008560
K =  5, e = 0.2, err = 0.057920
K =  5, e = 0.4, err = 0.317440
K = 11, e = 0.1, err = 0.000296
K = 11, e = 0.2, err = 0.011654
K = 11, e = 0.4, err = 0.246502
K = 21, e = 0.1, err = 0.000001
K = 21, e = 0.2, err = 0.000970
K = 21, e = 0.4, err = 0.174378
```

(The values asked for on this page, $K = 10$ and $K = 20$, are even, so a tie is possible; the formula above counts a tie as an error, and if ties are broken by a fair coin the error rates are instead 0.000891, 0.019581, 0.266568 for $K = 10$ and 0.000004, 0.001579, 0.186092 for $K = 20$, with $\epsilon = 0.1$, 0.2, 0.4.)

If the hypotheses are not independent, we are not guaranteed such good results. In fact, the overall error rate might get worse than with a single hypothesis. The total expected number of correct "votes" over $N$ problem instances will be $N K (1 - \epsilon)$, but it might be that these correct votes are arranged ineffectively–the votes can be "gerrymandered." Consider what happens when, on some of the problem instances, every hypothesis is correct, and on the other problem instances, the incorrect prediction wins by one vote. Then the error rate will be greater than $\epsilon$.
