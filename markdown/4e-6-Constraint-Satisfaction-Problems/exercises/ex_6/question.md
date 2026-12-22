

Suppose we are solving a CSP with local search. The problem has $N$ variables, each of which has a domain with $d$ values (for example, in Sudoku, $N=81$ and $d=9$). We are interested in the successors of any state in the local search: from a given assignment to variables, what other assignments will we consider, from which we will choose the one with the minimal conflicts. Using $O()$ notation, describe the computational complexity in terms of $N$ and $d$ for each of the following approaches to generating successors:<br>

1.  Randomly choose a variable, then consider all assignments to that variable.<br>

2.  For the variable with the most conflicts, consider all assignments to it.<br>

3.  Consider all states that differ by the assignment to exactly one variable.<br>

4.  Consider all states that differ by the assignment to one or two variables. (This can be useful to escape from plateaus).
