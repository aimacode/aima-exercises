The decision-tree algorithm is greedy: it selects the single attribute which gives the most information about the correct classification. If there are two attributes which individually give little information, but jointly give more, the algorithm will not notice this.

As an example problem, consider the following training examples:

| $x_1$ | $x_2$ | $x_3$ | $y$ |
|:-----:|:-----:|:-----:|:---:|
| A     | 0     | 0     | $-$ |
| A     | 1     | 0     | $+$ |
| A     | 0     | 1     | $+$ |
| A     | 1     | 1     | $-$ |
| B     | 0     | 0     | $-$ |
| C     | 1     | 0     | $+$ |
| C     | 0     | 1     | $+$ |
| B     | 1     | 1     | $-$ |

A three node tree observing the value of $x_2$ then the value of $x_3$ suffices to classify all examples correctly. Individually, attributes $x_2$ and $x_3$ divide the examples equally between positive and negative classifications: their gain is exactly zero. Attribute $x_1$ divides the examples into three groups, two of which have only a single classification: its gain is $1/2$ bit. The decision-tree learning algorithm will therefore pick $x_1$ and build a four-node tree, and if $x_1=A$ we need to observe both $x_2$ and $x_3$ to correctly classify the examples.
