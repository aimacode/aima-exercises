**a.** Here is one possible representation: A state is a six-tuple of integers listing the number of missionaries, cannibals, and boats on the first side, and then the second side of the river. The goal is a state with 3 missionaries and 3 cannibals on the second side. The cost function is one per action, and the successors of a state are all the states that move 1 or 2 people and 1 boat from one side to another.

**b.** The search space is small, so any optimal algorithm works. For an example, see the file `aima-lisp/search/domains/cannibals.lisp`. It suffices to eliminate moves that circle back to the state just visited. From all but the first and last states, there is only one other choice.

**c.** It is not obvious that almost all moves are either illegal or revert to the previous state. There is a feeling of a large branching factor, and no clear way to proceed.
