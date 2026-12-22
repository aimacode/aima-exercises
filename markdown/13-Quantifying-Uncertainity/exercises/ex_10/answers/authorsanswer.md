Let $e$ and $o$ be the initial scores, $m$ be the score required to win, and $p$ be the probability that $E$ wins each round. One can easily write down a recursive formula for the probability that $E$ wins from the given initial state:

$$w_E(p,e,o,m) = \left\{\begin{array}{ll} 1 & \mbox{ if } e= m \\ 0 & \mbox{ if } o= m \\ p\cdot w_E(p,e+1,o,m) + (1-p)\cdot w_E(p,e,o+1,m) & \mbox{ otherwise} \end{array}\right.$$

This translates directly into code that can be used to compute the answer,

$$w_E(0.5,4,2,7) = 0.7734375\ .$$

With a bit more work, we can derive a nonrecursive formula:

$$w_E(p,e,o,m) = p^{m-e} \sum_{i= 0}^{m-o-1} { {i + m -e -1} \choose i} (1-p)^i \ .$$

Each term in the sum corresponds to the probability of winning by exactly a particular score; e.g., starting from 4&ndash;2, one can win by 7&ndash;2, 7&ndash;3, 7&ndash;4, 7&ndash;5, or 7&ndash;6. Each final score requires $E$ to win exactly $m-e$ rounds while the opponent wins exactly $i$ rounds, where $i= 0,1,\ldots,m-o-1$; and the combinatorial term counts the number of ways this can happen without $E$ winning first by a larger margin. One can check the nonrecursive formula by showing that it satisfies the recursive formula. (It may be helpful to suggest to students that they start by building the lattice of states implied by the above recursive formula and calculating (bottom-up) the symbolic win probabilities in terms of $p$ rather than 0.5, so that they can see the general shape emerging.)
