Let the prior probabilities of each attribute value be $P(v_1),\ldots,P(v_n)$. (These probabilities are estimated by the empirical fractions among the examples at the current node.) From the definition of entropy (Section 19.3.3), the intrinsic information content of the attribute is

$$I(P(v_1),\ldots,P(v_n)) = \sum_{i=1}^n - P(v_i)\log_2 P(v_i)$$

Given this formula and the empirical estimates of $P(v_i)$, the modification to the code is straightforward.
