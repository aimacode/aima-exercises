

1.  For the Bayes net in Figure 1, we are given the query $P(Z \,|\, +y)$. All variables are Boolean. Assume we run variable elimination to compute the answer to this query, with the following variable elimination ordering: $U$, $V$, $W$, $T$, $X$.<br>

    After inserting evidence, we have the following factors to start out with:<br>

    $$P(U), P(V), P(W \,|\, U, V), P(X\,|\, V), P(T\,|\, V), P(+y \,|\, W, X), P(Z \,|\, T)\ .$$

    When eliminating $U$ we generate a new factor $f_1$ as follows:<br>

    $$f_1(V, W) = \sum_u P(u) P(W \,|\, u, V)\ .$$

    This leaves us with the factors:<br>

    $$P(V), P(X\,|\, V), P(T\,|\, V), P(+y \,|\, W,X), P(Z\,|\, T), f_1(V, W)\ .$$

    Now complete the remaining steps:<br>

    1.  When eliminating $V$ we generate a new factor $f_2$ as follows:<br>

    2.  This leaves us with the factors:<br>

    3.  When eliminating $W$ we generate a new factor $f_3$ as follows:<br>

    4.  This leaves us with the factors:<br>

    5.  When eliminating $T$ we generate a new factor $f_4$ as follows:<br>

    6.  This leaves us with the factor:<br>

    7.  When eliminating $X$ we generate a new factor $f_5$ as follows:<br>

    8.  This leaves us with the factor:<br>

2.  Briefly explain how $P(Z \,|\, +y)$ can be computed from $f_5$.<br>

3.  Amongst $f_1, f_2, \ldots, f_5$, which is the largest factor generated? How large is this factor?<br>

4.  Find a variable elimination ordering for the same query, i.e., for $P(Z \,|\, y)$, for which the maximum size factor generated along the way is smallest. Hint: the maximum size factor generated in your solution should have only 2 variables, for a size of $2^2=4$ entries.<br>

<figure id="elmu-figure">
  <img src="https://aimacode.github.io/aima-exercises/figures/sp12_midterm2_bayesnet_VE.png" alt="sp12_midterm2_bayesnet_VE" style="width:40%">
  <figcaption><center><b>Figure 1: A Bayesian network for Exercise <a class="exerciseRef" title="" href="#">13.ELMU</a>.</b></center></figcaption>
</figure>
