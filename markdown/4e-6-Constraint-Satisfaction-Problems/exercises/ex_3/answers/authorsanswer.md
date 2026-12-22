**a.** False. Forward checking only checks variables that are connected to the variable being assigned.

**b.** False. A link represents any constraint, including, e.g., equality!

**c.** False. There may be several minimal cutsets of equal size. This is common when the graph has symmetries.

**d.** True. A CSP may have many solutions, and which one is found first depends on the order in which the space of assignments is searched. If there is only one solution, then all algorithms should agree.

**e.** False. There are several examples in the book and elsewhere of constraints with more than two variables, including cryptarithmetic and sudoku problems. (It is possible to reduce any $n$-ary constraint into a set of binary constraints.)

**f.** True.

**g.** False.

**h.** False. Arc consistency eliminates values which cannot be possible, it does not make choices when there are several possibilities, so any order will end up with the same results.
