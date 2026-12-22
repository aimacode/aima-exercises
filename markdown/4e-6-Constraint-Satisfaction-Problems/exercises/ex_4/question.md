

Futoshiki is a Sudoku-like Japanese logic puzzle that is very simple, but can be quite challenging. You are given an $n$ x $n$ grid, and must place the numbers $1, \ldots n$ in the grid such that every row and column has exactly one of each. Additionally, the assignment must satisfy the inequalities placed between some adjacent squares. The inequalities apply only to the two adjacent squares, and do not directly constrain other squares in the row or column.<br>

To the right is an instance of this problem, for size $n=4$. Some of the squares have known values.<br>

<div style="text-align:center"><img src="https://aimacode.github.io/aima-exercises/figures/fa15_final_futoshiki.svg" alt="fa15_final_futoshiki" style="width:68%"></div>

Let's formulate this puzzle as a CSP. We will use $4^2$ variables, one for each cell, with $X_{ij}$ as the variable for the cell in the $i$th row and $j$th column. The only unary constraints will be those assigning the known initial values to their respective squares (e.g. $X_{34} = 3$).<br>

1.  Complete the formulation of the CSP. Describe the domains of the variables, the two unary constraints, and all binary constraints you think are necessary. You can describe the constraints using concise mathematical notation. Do not use general $n$-ary constraints (such as <i>alldiff</i>).<br>

2.  After enforcing unary constraints, consider the binary constraints relating $X_{14}$ and $X_{24}$. Enforce arc consistency on just these constraints and state the resulting domains for the two variables.<br>

3.  Suppose we enforced unary constraints and ran arc consistency on this CSP, pruning the domains of all variables as much as possible. After this, what is the maximum possible domain size for any variable? <i>Hint</i>: consider the least constrained variable(s); you should <i>not</i> have to run every step of arc consistency to answer this.<br>

4.  Suppose we enforced unary constraints and ran arc consistency on the initial CSP in the figure above. What is the maximum possible domain size for a variable adjacent to an inequality?<br>

5.  By inspection of column $2$, we find it is necessary that $X_{32}=1$, despite not having found an assignment to any of the other cells in that column. Would running arc consistency find this requirement? Explain why or why not.
