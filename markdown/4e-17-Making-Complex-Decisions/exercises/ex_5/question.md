

Suppose we run value iteration in an MDP with only non-negative rewards (that is, $R(s, a, s') \geq 0$ for any $(s, a, s')$). Let the values on the $k$th iteration be $V_k(s)$ and the optimal values be $V^*(s)$. Initially, the values are $0$ (that is, $V_0(s) = 0$ for any $s$).<br>

1.  Mark <i>all</i> of the options that are <i>guaranteed</i> to be true.<br>

    &emsp;(i) For any $s, a, s'$, $V_1(s) = R(s, a, s')$<br>

    &emsp;(ii) For any $s, a, s'$, $V_1(s) \leq R(s, a, s')$<br>

    &emsp;(iii) For any $s, a, s'$, $V_1(s) \geq R(s, a, s')$<br>

    &emsp;(iv) None of the above are guaranteed to be true.<br>

2.  Mark <i>all</i> of the options that are <i>guaranteed</i> to be true.<br>

    &emsp;(i) For any $k, s$, $V_k(s) = V^*(s)$<br>

    &emsp;(ii) For any $k, s$, $V_k(s) \leq V^*(s)$<br>

    &emsp;(iii) For any $k, s$, $V_k(s) \geq V^*(s)$<br>

    &emsp;(iv) None of the above are guaranteed to be true.
