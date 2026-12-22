Consider a MIN node whose children are terminal nodes. If MIN plays suboptimally, then the value of the node is greater than or equal to the value it would have if MIN played optimally. Hence, the value of the MAX node that is the MIN node's parent can only be increased. This argument can be extended by a simple induction all the way to the root. *If the suboptimal play by MIN is predictable*, then one can do better than a minimax strategy. For example, if MIN always falls for a certain kind of trap and loses, then setting the trap guarantees a win even if there is actually a devastating response for MIN. This is shown in the figure below.

![suboptimal-play-figure](https://aimacode.github.io/aima-exercises/figures/suboptimal-play.svg)

*A simple game tree showing that setting a trap for MIN by playing $a_1$ is a win if MIN falls for it, but may also be disastrous. The minimax move is of course $a_2$, with value $-5$.*
